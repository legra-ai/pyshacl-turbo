"""pySHACL's Shape and ShapesGraph extension surface on the turbo classes."""

import importlib
import warnings

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal, URIRef
from test_datagraph_contract import wrapped

EX = "http://example.org/"
SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix ex: <http://example.org/> .
ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property ex:P .
ex:P sh:path ex:p ; sh:minCount 1 .
ex:Untargeted a sh:NodeShape ; sh:property [ sh:path ex:p ; sh:minCount 1 ] .
ex:Off a sh:NodeShape ; sh:targetClass ex:C ; sh:deactivated true ; sh:nodeKind sh:Literal .
"""
DATA = """@prefix ex: <http://example.org/> .
ex:a a ex:C . ex:b a ex:C ; ex:p 1 . ex:c ex:p 2 .
"""


def graphs():
    return Graph().parse(data=SHAPES, format="turtle"), Graph().parse(data=DATA, format="turtle")


def shape(engine, node):
    shapes, data = graphs()
    sg = engine.ShapesGraph(shapes)
    return sg, sg.lookup_shape_from_node(URIRef(EX + node)) if list(sg.shapes) else None, data


def executor(engine, **options):
    module = importlib.import_module(f"{engine.__name__}.pytypes")
    return module.SHACLExecutor(**options)


def outcome(result):
    conforms, results = result
    return conforms, sorted(text for text, _, _ in results)


@pytest.mark.parametrize(
    ("node", "focus", "options"),
    [
        ("S", None, {}),
        ("S", URIRef(EX + "c"), {}),
        ("Untargeted", [URIRef(EX + "a"), URIRef(EX + "b")], {}),
        ("Untargeted", None, {}),
        ("Off", None, {}),
        ("S", None, {"focus_nodes": [URIRef(EX + "b")]}),
        ("S", None, {"focus_nodes": [URIRef(EX + "zz")]}),
    ],
)
def test_shape_validate_matches_reference(node, focus, options):
    outcomes = []
    for engine in (pyshacl, turbo):
        _, target, data = shape(engine, node)
        outcomes.append(outcome(target.validate(executor(engine, **options), data, focus=focus)))
    assert outcomes[0] == outcomes[1]


BLANK_SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix ex: <http://example.org/> .
ex:Owner a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ; sh:minCount 1 ;
  sh:datatype <http://www.w3.org/2001/XMLSchema#integer> ] .
"""
BLANK_DATA = """@prefix ex: <http://example.org/> .
ex:a a ex:C . [] a ex:C ; ex:p "x" . [] a ex:C ; ex:p 1 .
"""


def blank_case(engine):
    shapes = Graph().parse(data=BLANK_SHAPES, format="turtle")
    data = Graph().parse(data=BLANK_DATA, format="turtle")
    sg = engine.ShapesGraph(shapes)
    list(sg.shapes)
    (node,) = shapes.objects(URIRef(EX + "Owner"), URIRef("http://www.w3.org/ns/shacl#property"))
    return sg.lookup_shape_from_node(node), data


def blank_focus(data):
    return sorted(
        (s for s in data.subjects() if not isinstance(s, URIRef)),
        key=lambda s: len(list(data.predicate_objects(s))),
    )


@pytest.mark.parametrize("focus", ["targets", "blank", "literal", "mixed"])
def test_shape_validate_runs_blank_shapes_and_non_iri_focus_natively(focus):
    outcomes = []
    for engine in (pyshacl, turbo):
        target, data = blank_case(engine)
        nodes = {
            "targets": None,
            "blank": blank_focus(data),
            "literal": [Literal(1), Literal("x", lang="en")],
            "mixed": [URIRef(EX + "a"), Literal(2), *blank_focus(data)],
        }[focus]
        conforms, results = target.validate(executor(engine), data, focus=nodes)
        outcomes.append((conforms, sorted((str(t), type(n).__name__) for t, n, _ in results)))
    assert outcomes[0] == outcomes[1]


@pytest.mark.needs_original(reason="rdflib-turbo graphs do not support this yet")
def test_value_nodes_and_sparql_focus_nodes_match_reference():
    seen = []
    for engine in (pyshacl, turbo):
        sg, target, data = shape(engine, "S")
        prop = sg.lookup_shape_from_node(URIRef(EX + "P"))
        focus = [URIRef(EX + "a"), URIRef(EX + "b")]
        seen.append(
            (
                prop.value_nodes(data, focus),
                prop.value_nodes(data, focus, sparql_mode=True),
                target.value_nodes(data, URIRef(EX + "a")),
                target.focus_nodes_sparql(data),
                target.make_focus_nodes_sparql_values({URIRef(EX + "C")}, set(), set(), set()),
                target.advanced_target(),
                target.find_custom_constraints(),
                (target.node, target.sg is sg, target.logger is not None),
            )
        )
    assert seen[0] == seen[1]


def test_shapes_graph_registries_follow_reference_semantics():
    for engine in (pyshacl, turbo):
        sg = engine.ShapesGraph(Graph().parse(data=SHAPES, format="turtle"))
        assert not sg.js_enabled and sg.custom_constraints == set()
        assert not sg.is_filtered_out_shape(URIRef(EX + "S"))

        def function(*args):
            return args

        sg.add_shacl_function(EX + "f", function, ())
        with warnings.catch_warnings(record=True) as recorded:
            warnings.simplefilter("always")
            sg.add_shacl_function(EX + "f", function, ())
            sg.remove_shacl_function(EX + "f", lambda: None)
            sg.add_shacl_target_type(EX + "T", "target type")
            sg.add_shacl_target_type(EX + "T", "again")
        assert [str(item.message) for item in recorded] == [
            f"SHACLFunction {EX}f is already registered.",
            f"Cannot remove a different function than what was registered for {EX}f.",
            f"SHACL TargetType {EX}T is already registered.",
        ]
        assert sg.get_shacl_function(URIRef(EX + "f")) == (function, ())
        assert sg.get_shacl_target_type(EX + "T") == "target type"
        sg.remove_shacl_function(EX + "f", function)
        sg.remove_shacl_function(EX + "missing", function)
        with pytest.raises(KeyError, match="SHACLFunction .* not found"):
            sg.get_shacl_function(EX + "f")
        with pytest.raises(KeyError, match="TargetType .* not found"):
            sg.get_shacl_target_type(EX + "missing")
        sg.enable_js()
        assert sg.js_enabled


def test_custom_constraint_components_are_found_like_reference():
    shapes = (
        SHAPES
        + """
ex:Comp a sh:ConstraintComponent ; sh:parameter [ sh:path ex:needs ] ;
  sh:validator [ a sh:SPARQLAskValidator ; sh:ask "ASK { FILTER(true) }" ] .
ex:S ex:needs true .
"""
    )
    found = []
    for engine in (pyshacl, turbo):
        sg = engine.ShapesGraph(Graph().parse(data=shapes, format="turtle"))
        components = sg.custom_constraints
        target = sg.lookup_shape_from_node(URIRef(EX + "S")) if list(sg.shapes) else None
        found.append(
            (
                sorted(str(c.node) for c in components),
                sorted(str(c.node) for c in target.find_custom_constraints()),
            )
        )
    assert found[0] == found[1] == ([EX + "Comp"], [EX + "Comp"])


@pytest.mark.parametrize("register", ["function", "target_type", "js"])
def test_unused_registered_extensions_validate_like_reference(register):
    seen = []
    for engine in (pyshacl, turbo):
        shapes, data = graphs()
        validator = engine.Validator(wrapped(engine.__name__, data), shacl_graph=shapes)
        sg = validator.shacl_graph
        if register == "function":
            sg.add_shacl_function(EX + "f", print, ())
        elif register == "target_type":
            sg.add_shacl_target_type(EX + "T", object())
        else:
            sg.enable_js()
        try:
            conforms, report, _ = validator.run()
        except ImportError as missing:
            # Without pyduktape2, pySHACL's SHACL-JS modules cannot be imported.
            seen.append(type(missing).__name__)
            continue
        seen.append((conforms, len(report)))
        assert [s.node for s in sg.shapes]
    assert seen[0] == seen[1]
