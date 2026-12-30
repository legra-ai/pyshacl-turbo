"""Extensions registered in Python run through native callbacks, as in pySHACL 0.40.2."""

import importlib
import importlib.util
import re
from pathlib import Path

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import SH

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_JS = ROOT / "vendor/pyshacl/test/test_js"
EX = "http://example.org/"
JAVASCRIPT = importlib.util.find_spec("pyduktape2") is not None
needs_js = pytest.mark.skipif(
    not JAVASCRIPT,
    reason="pyduktape2 publishes wheels only for CPython 3.6-3.13 and its sdist does not build",
)
PREFIXES = """@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix ex: <http://example.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""


def outcome(result):
    conforms, report, _ = result
    rows = []
    for node in report.subjects(None, SH.ValidationResult):
        rows.append(
            tuple(
                sorted(
                    (str(p), str(o))
                    for p, o in report.predicate_objects(node)
                    if p not in (SH.sourceShape,) and not str(o).startswith("N")
                )
            )
        )
    return conforms, sorted(rows)


def validator(engine, data, shapes, register, **options):
    """Run the engine's Validator with registrations made on its ShapesGraph."""
    module = importlib.import_module(f"{engine.__name__}.validator")
    graph_module = importlib.import_module(f"{engine.__name__}.graph_abstraction")
    shacl = Graph().parse(data=PREFIXES + shapes, format="turtle")
    target = Graph().parse(data=PREFIXES + data, format="turtle")
    runner = module.Validator(
        graph_module.DataGraph.from_rdflib(target),
        shacl_graph=shacl,
        options={"advanced": True, **options},
    )
    register(runner.shacl_graph)
    return runner.run()


def both(data, shapes, register, **options):
    seen = [outcome(validator(e, data, shapes, register, **options)) for e in (pyshacl, turbo)]
    assert seen[0] == seen[1]
    return seen[1]


def nothing(_):
    return None


def concat(data_graph, first, second=None):
    assert data_graph is not None
    return Literal(f"{first}-{second}")


FUNCTION_SHAPES = """
ex:S a sh:NodeShape ; sh:targetClass ex:C ;
  sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:joined ;
    sh:object [ ex:concat ( [ sh:path ex:a ] [ sh:path ex:b ] ) ] ] ;
  sh:property [ sh:path ex:joined ; sh:hasValue "x-y" ] .
"""


def test_python_function_in_a_node_expression_matches_reference():
    def register(sg):
        sg.add_shacl_function(EX + "concat", concat, (False, True))

    conforms, rows = both("ex:i a ex:C ; ex:a 'x' ; ex:b 'y' .", FUNCTION_SHAPES, register)
    assert conforms and rows == []
    conforms, rows = both("ex:i a ex:C ; ex:a 'x' .", FUNCTION_SHAPES, register)
    assert not conforms and len(rows) == 1


def test_python_function_errors_propagate():
    def broken(data_graph, *args):
        raise ValueError("function failed")

    for engine in (pyshacl, turbo):
        with pytest.raises(ValueError, match="function failed"):
            validator(
                engine,
                "ex:i a ex:C ; ex:a 'x' ; ex:b 'y' .",
                FUNCTION_SHAPES,
                lambda sg: sg.add_shacl_function(EX + "concat", broken, (False, True)),
            )


def test_unregistered_function_fails_like_reference():
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception, match="was not defined in this SHACL Shapes file"):
            validator(engine, "ex:i a ex:C ; ex:a 'x' .", FUNCTION_SHAPES, nothing)


class Bound:
    def __init__(self, nodes):
        self.nodes = nodes

    def shacl_constraint_class(self):
        return SH.JSTargetType

    def find_targets(self, data_graph):
        return [URIRef(EX + n) for n in self.nodes if (URIRef(EX + n), None, None) in data_graph]


class TargetType:
    def __init__(self):
        self.bound = []

    def bind(self, shape, declaration):
        self.bound.append((shape.node, declaration))
        return Bound(["a", "c"])


TARGET_SHAPES = """
ex:S a sh:NodeShape ; sh:target [ a ex:Picked ] ; sh:property [ sh:path ex:p ; sh:minCount 1 ] .
"""
TARGET_DATA = "ex:a ex:q 1 . ex:b ex:q 1 . ex:c ex:p 1 ."


def test_python_target_type_matches_reference():
    types = []

    def register(sg):
        types.append(TargetType())
        sg.add_shacl_target_type(EX + "Picked", types[-1])

    conforms, rows = both(TARGET_DATA, TARGET_SHAPES, register)
    assert not conforms and len(rows) == 1 and (str(SH.focusNode), EX + "a") in rows[0]
    assert [t.bound[0][0] for t in types] == [URIRef(EX + "S")] * 2


@pytest.mark.parametrize("declared", ["", "ex:Picked rdfs:subClassOf sh:Target ."])
def test_unknown_target_type_fails_like_reference(declared):
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception, match="None of these types match a TargetType"):
            validator(engine, TARGET_DATA, TARGET_SHAPES + declared, nothing)


COMPONENT_SHAPES = """
ex:Even a sh:ConstraintComponent ; sh:parameter [ sh:path ex:even ] .
ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:n ; ex:even true ] .
"""


def even_validator(module):
    class EvenValidator(module.ConstraintComponent):
        shacl_constraint_component = URIRef(EX + "Even")

        def __init__(self, shape):
            super().__init__(shape)

        @classmethod
        def constraint_parameters(cls):
            return [URIRef(EX + "even")]

        @classmethod
        def constraint_name(cls):
            return "EvenConstraintComponent"

        def make_generic_messages(self, datagraph, focus_node, value_node):
            return [Literal("Value is odd")]

        def evaluate(self, executor, data_graph, focus_value_nodes, _evaluation_path):
            reports = []
            for focus, values in focus_value_nodes.items():
                for value in sorted(values):
                    if int(value) % 2:
                        reports.append(self.make_v_result(data_graph, focus, value_node=value))
            return not reports, reports

    return EvenValidator


def test_python_constraint_component_matches_reference():
    seen = []
    for engine in (pyshacl, turbo):
        module = importlib.import_module(
            f"{'pyshacl_turbo_ported' if engine is turbo else 'pyshacl'}"
            ".constraints.constraint_component"
        )
        validator_class = even_validator(module)

        class Even(module.CustomConstraintComponent):
            def make_validator_for_shape(self, shape, validator_class=validator_class):
                return validator_class(shape)

        def register(sg, Even=Even):
            component = Even(
                sg, URIRef(EX + "Even"), next(iter(sg.custom_constraints)).parameters, [], [], []
            )
            sg._custom_constraints = [component]

        seen.append(
            outcome(validator(engine, "ex:i a ex:C ; ex:n 1, 2 .", COMPONENT_SHAPES, register))
        )
    assert seen[0] == seen[1]
    assert not seen[1][0] and len(seen[1][1]) == 1


JS_SHAPES = """
ex:S a sh:NodeShape ; sh:targetNode ex:i ; sh:js [ sh:jsFunctionName "f" ;
  sh:jsLibrary [ sh:jsLibraryURL "file:./missing.js" ] ] ; sh:nodeKind sh:IRI .
"""
JS_TARGET = """
ex:T a sh:NodeShape ; sh:target [ a sh:JSTarget ; sh:jsFunctionName "g" ;
  sh:jsLibrary [ sh:jsLibraryURL "file:./missing.js" ] ] ; sh:nodeKind sh:Literal .
"""


def plain(engine, shapes, **options):
    return engine.validate(
        Graph().parse(data=PREFIXES + "ex:i ex:p 1 .", format="turtle"),
        shacl_graph=Graph().parse(data=PREFIXES + shapes, format="turtle"),
        advanced=True,
        **options,
    )


def test_sh_js_is_ignored_without_javascript():
    seen = [outcome(plain(engine, JS_SHAPES)) for engine in (pyshacl, turbo)]
    assert seen[0] == seen[1] == (True, [])


def test_js_option_without_pyduktape2_warns_and_ignores_javascript(monkeypatch):
    monkeypatch.setattr(importlib.util, "find_spec", lambda name, *a: None)
    with pytest.warns(Warning, match="pyduktape2"):
        assert outcome(plain(turbo, JS_SHAPES, js=True)) == (True, [])


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_js_target_without_javascript_is_an_error():
    with pytest.raises(KeyError, match="type"):
        plain(pyshacl, JS_TARGET)
    with pytest.raises(turbo.ReportableRuntimeError, match="js=True"):
        plain(turbo, JS_TARGET)


def upstream_cases():
    return [pytest.param(p, id=p.stem) for p in sorted(UPSTREAM_JS.glob("test_js_*.py"))]


def _load(path):
    namespace = {}
    source = re.sub(r"^(from pyshacl import|extras\.).*$", "", path.read_text(), flags=re.MULTILINE)
    exec(compile(source, str(path), "exec"), namespace)  # noqa: S102 - vendored upstream source
    return namespace


@needs_js
@pytest.mark.parametrize("path", upstream_cases())
def test_upstream_shacl_js_matches_reference(path, monkeypatch):
    monkeypatch.chdir(UPSTREAM_JS.parent.parent)
    case = _load(path)
    seen = []
    for engine in (pyshacl, turbo):
        if engine is pyshacl:
            monkeypatch.setattr(importlib.import_module("pyshacl.extras"), "dev_mode", True)
        data = Graph().parse(data=case["data_graph"], format="turtle")
        shapes = Graph().parse(data=case["shapes_graph"], format="turtle")
        result = engine.validate(data, shacl_graph=shapes, advanced=True, js=True)
        seen.append(outcome(result))
    assert seen[0] == seen[1]


@needs_js
def test_javascript_function_called_from_sparql_and_errors_propagate(monkeypatch):
    monkeypatch.chdir(UPSTREAM_JS.parent.parent)
    case = _load(UPSTREAM_JS / "test_js_function.py")
    shapes = case["shapes_graph"].replace('"multiply"', '"missingFunction"')
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception):  # noqa: B017 - both engines raise their JS failure
            engine.validate(
                Graph().parse(data=case["data_graph"], format="turtle"),
                shacl_graph=Graph().parse(data=shapes, format="turtle"),
                advanced=True,
                js=True,
            )


def test_no_python_calls_without_extensions(monkeypatch):
    calls = []
    for name in ("data", "function", "targets", "constrains", "validate", "rule"):
        monkeypatch.setattr(
            turbo._extensions.ExtensionHost,
            name,
            lambda *a, _n=name: calls.append(_n),
        )
    data = Graph().parse(data=PREFIXES + "ex:i a ex:C ; ex:n 1 .", format="turtle")
    shapes = Graph().parse(
        data=PREFIXES + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property "
        "[ sh:path ex:n ; sh:datatype xsd:integer ] .",
        format="turtle",
    )
    assert turbo.validate(data, shacl_graph=shapes, advanced=True)[0]
    assert calls == []


def test_js_in_sparql_remote_graph_mode_fails_like_reference():
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception, match="Cannot use SHACL-JS in SPARQL Remote Graph Mode"):
            engine.validate(Graph(), shacl_graph=Graph(), js=True, sparql_mode=True)


RULE_SHAPES = """
ex:S a sh:NodeShape ; sh:targetClass ex:C ;
  sh:rule [ a sh:JSRule ; sh:jsFunctionName "markLabelled" ;
    sh:jsLibrary [ sh:jsLibraryURL "file:./tests/fixtures/js/rules.js"^^xsd:anyURI ] ] ;
  sh:property [ sh:path ex:labelled ; sh:minCount 1 ] .
"""
RULE_DATA = "ex:a a ex:C ; ex:label 'a' . ex:b a ex:C . ex:c a ex:C ; ex:label 'c' ."


@needs_js
def test_javascript_rules_run_per_focus_node_like_reference(monkeypatch):
    monkeypatch.chdir(ROOT)
    monkeypatch.setattr(importlib.import_module("pyshacl.extras"), "dev_mode", True)
    conforms, rows = both(RULE_DATA, RULE_SHAPES, nothing, use_js=True)
    assert not conforms and len(rows) == 1 and (str(SH.focusNode), EX + "b") in rows[0]


def test_javascript_rules_without_javascript_fail_like_reference():
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception, match="must be defined as either a TripleRule"):
            validator(engine, RULE_DATA, RULE_SHAPES, nothing)


class SparqlBound:
    def __init__(self, query):
        self.query = query

    def shacl_constraint_class(self):
        return SH.SPARQLTargetType

    def find_targets(self, data_graph):
        return data_graph.query(self.query)


class SparqlTargetType:
    def __init__(self, query):
        self.query = query

    def bind(self, shape, declaration):
        return SparqlBound(self.query)


@pytest.mark.parametrize(
    "query",
    [
        "SELECT ?this WHERE { ?this <http://example.org/q> ?o }",
        "SELECT ?this WHERE { ?this <http://example.org/none> ?o }",
    ],
)
def test_python_sparql_style_target_type_matches_reference(query):
    both(
        TARGET_DATA,
        TARGET_SHAPES,
        lambda sg: sg.add_shacl_target_type(EX + "Picked", SparqlTargetType(query)),
    )


NATIVE_TARGET_SHAPES = """
ex:Selected a sh:SPARQLTargetType ; rdfs:subClassOf sh:Target ;
  sh:select "SELECT ?this WHERE { ?this <http://example.org/q> ?o }" .
ex:S a sh:NodeShape ;
  sh:target [ sh:select "SELECT ?this WHERE { ?this <http://example.org/p> ?o }" ] ;
  sh:target [ a ex:Selected ] ;
  sh:property [ sh:path ex:p ; sh:minCount 1 ] .
"""


def test_target_type_must_be_a_target_subclass_like_reference():
    shapes = NATIVE_TARGET_SHAPES.replace(" rdfs:subClassOf sh:Target ;", "")
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception, match="None of these types match a TargetType"):
            validator(
                engine, TARGET_DATA, shapes, lambda sg: sg.add_shacl_function(EX + "u", concat, ())
            )


def test_sparql_targets_stay_native_when_a_host_is_present():
    def register(sg):
        sg.add_shacl_function(EX + "unused", concat, ())

    conforms, rows = both(TARGET_DATA, NATIVE_TARGET_SHAPES, register)
    assert not conforms and len(rows) == 2


@pytest.mark.parametrize(
    "declaration", ["ex:concat a sh:SHACLFunction .", "ex:f a sh:SHACLFunction ."]
)
def test_graph_shacl_function_without_implementation_matches_reference(declaration):
    shapes = FUNCTION_SHAPES + declaration
    errors = []
    for engine in (pyshacl, turbo):
        with pytest.raises(Exception) as error:
            validator(engine, "ex:i a ex:C ; ex:a 'x' ; ex:b 'y' .", shapes, nothing)
        errors.append((type(error.value).__name__, str(error.value)))
    assert errors[0] == errors[1]


def test_compiled_shapes_without_a_shapes_graph_build_one_for_extensions():
    shapes = Graph().parse(data=PREFIXES + TARGET_SHAPES, format="turtle")
    with pytest.raises(Exception, match="None of these types match a TargetType"):
        turbo.compile_shapes(shapes, advanced=True).validate(
            Graph().parse(data=PREFIXES + TARGET_DATA, format="turtle")
        )


def test_native_data_graphs_validate_and_expand_through_the_extension_host():
    rdflib_turbo = pytest.importorskip("rdflib_turbo")
    sg = turbo.ShapesGraph(Graph().parse(data=PREFIXES + FUNCTION_SHAPES, format="turtle"))
    sg.add_shacl_function(EX + "concat", concat, (False, True))
    program = turbo.compile_shapes(sg, advanced=True)
    data = rdflib_turbo.Graph().parse(
        data=PREFIXES + "ex:i a ex:C ; ex:a 'x' ; ex:b 'y' .", format="turtle"
    )
    assert program.validate(data)[0]
    expanded = program.shacl_rules(data)
    assert (URIRef(EX + "i"), URIRef(EX + "joined"), Literal("x-y")) in expanded


def test_terms_cross_the_boundary_exactly():
    for node in (URIRef(EX + "a"), Literal("x", lang="en"), Literal(1)):
        assert turbo._extensions.term(turbo._extensions.record(node)) == node
    with pytest.raises(TypeError, match="where an RDF term is required"):
        turbo._extensions.record(1)
    focus = URIRef(EX + "a")
    result = URIRef(EX + "r")
    row = turbo._extensions._result(
        (
            "text",
            result,
            [
                (result, SH.focusNode, focus),
                (result, SH.sourceConstraintComponent, URIRef(EX + "C")),
                (result, SH.resultMessage, Literal("m")),
                (URIRef(EX + "other"), SH.focusNode, focus),
            ],
        )
    )
    assert row == (
        turbo._extensions.record(focus),
        turbo._extensions.record(URIRef(EX + "C")),
        None,
        None,
        None,
        [turbo._extensions.record(Literal("m"))],
        "text",
    )


@needs_js
def test_validator_use_js_option_enables_javascript_like_reference(monkeypatch):
    monkeypatch.chdir(UPSTREAM_JS.parent.parent)
    monkeypatch.setattr(importlib.import_module("pyshacl.extras"), "dev_mode", True)
    case = _load(UPSTREAM_JS / "test_js_target.py")
    conforms, rows = both(case["data_graph"], case["shapes_graph"], nothing, use_js=True)
    assert not conforms and rows


def test_validator_use_js_without_pyduktape2_warns_and_runs_without_javascript(monkeypatch):
    monkeypatch.setattr(importlib.util, "find_spec", lambda name, *a: None)
    with pytest.warns(Warning, match="pyduktape2"):
        conforms, rows = outcome(validator(turbo, "ex:i ex:p 1 .", JS_SHAPES, nothing, use_js=True))
    assert conforms and rows == []
