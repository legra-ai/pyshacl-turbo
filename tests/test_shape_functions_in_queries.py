"""A query of a function in Python calls the functions of the shapes graph, as in pySHACL."""

import contextvars
import importlib
import importlib.util
import threading

import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo._shape_functions import _Entry
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import RDF, SH, Dataset, Graph, Literal, URIRef
from rdflib.plugins.sparql.operators import (
    _CUSTOM_FUNCTIONS,
    register_custom_function,
    unregister_custom_function,
)
from rdflib.plugins.sparql.sparql import SPARQLError

F, OF, OTHER = (URIRef(f"http://e/{name}") for name in ("f", "of", "other"))
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = PREFIXES + "ex:a a ex:C ; ex:p ex:b , 5 . ex:b a ex:D ; ex:q 7 ."
X = "sh:parameter [ sh:path ex:x ; sh:order 1 ] ; "
FUNCTIONS = {
    "ask": f'ex:of a sh:SPARQLFunction ; {X}sh:ask "ASK {{ $x a ?t }}" .',
    "select": f"""ex:of a sh:SPARQLFunction ; {X}
        sh:select "SELECT ?q WHERE {{ $x <http://e/p>/<http://e/q> ?q }}" .""",
    "calls another": f"""ex:of a sh:SPARQLFunction ; {X}
        sh:ask "ASK {{ $x a ?t FILTER(<http://e/other>($x)) }}" .
        ex:other a sh:SPARQLFunction ; {X}sh:ask "ASK {{ $x a ?t }}" .""",
    "prefixes": f"""ex:O sh:declare [ sh:prefix "z" ; sh:namespace "http://e/"^^xsd:anyURI ] .
        ex:of a sh:SPARQLFunction ; sh:prefixes ex:O ; {X}sh:ask "ASK {{ $x z:p ?v }}" .""",
}
ASK = FUNCTIONS["ask"]
NEVER = ASK.replace("$x a ?t", "$x a <http://e/None>")
CALLS = {
    "expression": "ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:expression [ ex:f ( sh:this ) ] .",
    "rule": """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:rule [ a sh:TripleRule ;
        sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] .
        ex:V a sh:NodeShape ; sh:targetNode ex:a ;
          sh:property [ sh:path ex:made ; sh:hasValue true ] .""",
}
QUERY = "SELECT ?o { <http://e/a> a ?o FILTER(<http://e/of>(<http://e/a>)) }"


@pytest.fixture(autouse=True)
def _the_table_is_as_before():
    before = dict(_CUSTOM_FUNCTIONS)
    yield
    left = dict(_CUSTOM_FUNCTIONS)
    _CUSTOM_FUNCTIONS.clear()
    _CUSTOM_FUNCTIONS.update(before)
    assert not _Entry.in_table
    assert set(left) - {OF, OTHER} == set(before)


def _run(function, shapes, data=DATA, engine=turbo, runner=None, together=False, **options):
    """Validate or expand; `function` is ex:f. Without a runner, `Validator` is used."""
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    shapes = PREFIXES + shapes
    graph = Graph().parse(data=data + shapes if together else data, format="turtle")
    run = (runner or engine.Validator)(
        wrapper.from_rdflib(graph),
        shacl_graph=None if together else Graph().parse(data=shapes, format="turtle"),
        options={"advanced": True, **options},
    )
    run.shacl_graph.add_shacl_function(str(F), function, (False,))
    return run.run()


def _rows(query=QUERY, seen=None):
    def function(data, _):
        rows = list(data.query(query))
        if seen is not None:
            seen.append(rows)
        return Literal(bool(rows))

    return function


@pytest.mark.parametrize("together", [False, True])
@pytest.mark.parametrize("options", [{}, {"inplace": True}, {"iterate_rules": True}])
@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize("name", FUNCTIONS)
def test_a_validation_that_queries_with_a_function_of_the_shapes(name, call, options, together):
    shapes = CALLS[call] + FUNCTIONS[name]
    found = {}
    for engine in (pyshacl, turbo):
        seen = []
        conforms = _run(_rows(seen=seen), shapes, engine=engine, together=together, **options)[0]
        found[engine] = conforms, seen[0]
    assert found[turbo] == found[pyshacl]
    assert found[turbo][1] == [(URIRef("http://e/C"),)]
    assert OF not in _CUSTOM_FUNCTIONS


@pytest.mark.parametrize("runner", [RuleExpandRunner, ReferenceRunner])
def test_rules_that_query_with_a_function_of_the_shapes(runner):
    engine = pyshacl if runner is ReferenceRunner else turbo
    result = _run(_rows(), CALLS["rule"] + ASK, engine=engine, runner=runner)
    assert (URIRef("http://e/a"), URIRef("http://e/made"), Literal(True)) in result


@pytest.mark.parametrize("kind", ["text", "dataset", "native", "native dataset"])
def test_each_kind_of_data(kind):
    make = {"dataset": Dataset, "native": rdflib_turbo.Graph}.get(kind, rdflib_turbo.Dataset)
    data = DATA if kind == "text" else make().parse(data=DATA, format="turtle")
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALLS["rule"] + ASK, format="turtle"))
    shapes.add_shacl_function(str(F), _rows(), (False,))
    assert turbo.validate(data, shacl_graph=shapes, advanced=True)[0]
    result = turbo.shacl_rules(data, shacl_graph=shapes, advanced=True)
    assert "made" in (result if isinstance(result, str) else result.serialize(format="nt"))


def test_a_target_in_python_that_queries_with_a_function_of_the_shapes():
    class Bound:
        def shacl_constraint_class(self):
            return SH.SPARQLTargetType

        def find_targets(self, data):
            return data.query(
                "SELECT ?this { ?this a ?t FILTER(<http://e/of>(?this) && isIRI(?this)) }"
            )

    class Target:
        def bind(self, shape, declaration):
            return Bound()

    shapes = """ex:S a sh:NodeShape ; sh:target [ a ex:Targets ] ; sh:nodeKind sh:Literal .
        ex:Targets rdfs:subClassOf sh:Target .""".replace(
        "rdfs:subClassOf", "<http://www.w3.org/2000/01/rdf-schema#subClassOf>"
    )
    graph = turbo.ShapesGraph(Graph().parse(data=PREFIXES + shapes + ASK, format="turtle"))
    graph.add_shacl_target_type("http://e/Targets", Target())
    report = turbo.validate(DATA, shacl_graph=graph, advanced=True)[1]
    assert set(report.objects(None, SH.focusNode)) == {URIRef("http://e/a"), URIRef("http://e/b")}


@pytest.mark.parametrize("engine", [pyshacl, turbo])
def test_a_constraint_component_in_python_that_queries_with_a_function_of_the_shapes(engine):
    package = "pyshacl" if engine is pyshacl else "pyshacl_turbo_ported"
    module = importlib.import_module(f"{package}.constraints.constraint_component")
    seen = []

    class Known(module.ConstraintComponent):
        shacl_constraint_component = URIRef("http://e/Known")

        @classmethod
        def constraint_parameters(cls):
            return [URIRef("http://e/known")]

        @classmethod
        def constraint_name(cls):
            return "KnownConstraintComponent"

        def make_generic_messages(self, data_graph, focus_node, value_node):
            return []

        def evaluate(self, executor, data_graph, focus_value_nodes, _evaluation_path):
            seen.append(list(data_graph.query(QUERY)))
            return True, []

    class Component(module.CustomConstraintComponent):
        def make_validator_for_shape(self, shape):
            return Known(shape)

    shapes = """ex:Known a sh:ConstraintComponent ; sh:parameter [ sh:path ex:known ] ;
          sh:validator [ a sh:JSValidator ; sh:jsFunctionName "known" ] .
        ex:S a sh:NodeShape ; sh:targetNode ex:a ; ex:known true ."""
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    run = engine.Validator(
        wrapper.from_rdflib(Graph().parse(data=DATA, format="turtle")),
        shacl_graph=Graph().parse(data=PREFIXES + shapes + ASK, format="turtle"),
        options={"advanced": True},
    )
    graph = run.shacl_graph
    parameters = next(iter(graph.custom_constraints)).parameters
    graph._custom_constraints = [Component(graph, URIRef("http://e/Known"), parameters, [], [], [])]
    assert run.run()[0]
    assert seen == [[(URIRef("http://e/C"),)]]


@pytest.mark.skipif(not importlib.util.find_spec("pyduktape2"), reason="needs pyduktape2")
@pytest.mark.parametrize("js", [True, False])
def test_a_function_of_the_shapes_in_javascript(js, tmp_path):
    file = tmp_path / "functions.js"
    file.write_text(
        'function made($x) { return TermFactory.namedNode("http://e/made"); }\n'
        "function known($x) { return $data.find($x, null, null).next() != null; }\n"
    )
    library = f'sh:jsLibrary [ sh:jsLibraryURL "{file.as_uri()}"^^xsd:anyURI ] .'
    shapes = CALLS["expression"] + "".join(
        f'ex:{name} a sh:JSFunction ; {X}sh:jsFunctionName "{function}" ; {library} '
        for name, function in (("of", "known"), ("other", "made"))
    )
    conforms = [
        _run(_rows(seen=[]), shapes, engine=engine, use_js=js)[1] for engine in (pyshacl, turbo)
    ]
    counts = [len(list(report.subjects(RDF.type, SH.ValidationResult))) for report in conforms]
    assert counts == ([0, 0] if js else [1, 1])
    seen = []
    query = "SELECT ?r { BIND(<http://e/other>(1) AS ?r) }"
    _run(_rows(query, seen), shapes, use_js=js)
    # pySHACL gives the object that stands for the IRI in JavaScript, not the IRI.
    assert seen == ([[(URIRef("http://e/made"),)]] if js else [[]])


def test_without_advanced_nothing_is_registered():
    names = []

    def function(data, _):
        names.append(OF in _CUSTOM_FUNCTIONS)
        return Literal(True)

    for engine in (pyshacl, turbo):
        _run(function, CALLS["expression"] + ASK, engine=engine, advanced=False)
    _run(function, CALLS["expression"] + ASK)
    assert names == [True]


def test_a_function_sees_what_rules_have_added():
    shapes = """ex:R a sh:NodeShape ; sh:order 1 ; sh:targetNode ex:a ; sh:rule [ a sh:TripleRule ;
          sh:subject sh:this ; sh:predicate ex:new ; sh:object 1 ] .
        ex:S a sh:NodeShape ; sh:order 2 ; sh:targetNode ex:a ; sh:rule [ a sh:TripleRule ;
          sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] ."""
    new = ASK.replace("$x a ?t", "$x <http://e/new> ?t")
    for engine, runner in ((pyshacl, ReferenceRunner), (turbo, RuleExpandRunner)):
        result = _run(_rows(), shapes + new, engine=engine, runner=runner)
        assert (URIRef("http://e/a"), URIRef("http://e/made"), Literal(True)) in result


# What pySHACL 0.40.2 does differently, and Turbo not.
OPTIONAL = ASK.replace(X, X + "sh:parameter [ sh:path ex:y ; sh:order 2 ; sh:optional true ] ; ")


@pytest.mark.parametrize(
    ("function", "query", "pyshacl_rows", "rows"),
    [
        (ASK, "SELECT ?t { <http://e/b> a ?t FILTER(<http://e/of>(<http://e/a>)) }", 0, 1),
        (
            FUNCTIONS["select"],
            "SELECT ?t { ?s a ?t FILTER(COALESCE(<http://e/of>(<http://e/none>), true)) }",
            0,
            2,
        ),
        (
            FUNCTIONS["select"],
            "SELECT ?v { BIND(<http://e/of>(<http://e/none>) AS ?v) FILTER(bound(?v)) }",
            1,
            0,
        ),
        (OPTIONAL, QUERY, 0, 1),
        (OPTIONAL, QUERY.replace("(<http://e/a>)", "(<http://e/a>, 1, 2)"), 0, 0),
        (ASK, QUERY.replace("(<http://e/a>)", "()"), 0, 0),
        (ASK, QUERY.replace("(<http://e/a>)", "(?unbound)"), 0, 0),
        (ASK, QUERY.replace("(<http://e/a>)", "(1/0)"), 0, 0),
    ],
    ids=[
        "a variable of the caller",
        "no row in COALESCE",
        "no row in BIND",
        "optional parameter left out",
        "too many arguments",
        "too few arguments",
        "an argument without a value",
        "an argument with an error",
    ],
)
def test_what_a_function_gets_and_gives(function, query, pyshacl_rows, rows):
    found = []
    for engine in (pyshacl, turbo):
        seen = []
        _run(_rows(query, seen), CALLS["expression"] + function, engine=engine)
        found.append(len(seen[0]))
    assert found == [pyshacl_rows, rows]


PLACES = {
    "FILTER": "SELECT * { ?s ?p ?o FILTER(<http://e/of>(?s)) }",
    "BIND": "SELECT * { ?s ?p ?o BIND(<http://e/of>(?s) AS ?v) }",
    "COALESCE": "SELECT * { ?s ?p ?o FILTER(COALESCE(<http://e/of>(?s), true)) }",
    "EXISTS": "SELECT * { ?s ?p ?o FILTER EXISTS { ?s ?p ?o FILTER(<http://e/of>(?s)) } }",
    "NOT EXISTS": "SELECT * { ?s ?p ?o FILTER NOT EXISTS { ?s ?p ?o FILTER(<http://e/of>(?s)) } }",
    "STR": "SELECT * { ?s ?p ?o BIND(STR(<http://e/of>(?s)) AS ?v) }",
    "OR": "SELECT * { ?s ?p ?o FILTER(<http://e/of>(?s) || true) }",
}


@pytest.mark.parametrize("error", [KeyError("k"), SPARQLError("s"), TypeError("t"), OSError("o")])
@pytest.mark.parametrize("place", PLACES)
def test_an_error_inside_of_a_function_is_not_lost(place, error, monkeypatch):
    from pyshacl_turbo_ported.functions.shacl_function import SPARQLFunction

    def fails(*_):
        raise error

    monkeypatch.setattr(SPARQLFunction, "execute_ask", fails)
    lost = not isinstance(error, OSError)
    expected = turbo.ReportableRuntimeError if lost else type(error)
    with pytest.raises(expected) as caught:
        _run(_rows(PLACES[place]), CALLS["expression"] + ASK)
    assert (caught.value.__cause__ if lost else caught.value) is error


@pytest.mark.parametrize("error", [ValueError, KeyboardInterrupt, TimeoutError])
def test_nothing_is_left_after_an_error(error):
    def function(data, node):
        assert _rows()(data, node).value
        raise error

    for runner in (turbo.Validator, RuleExpandRunner):
        with pytest.raises(error):
            _run(function, CALLS["rule"] + ASK, runner=runner)
        assert OF not in _CUSTOM_FUNCTIONS


def test_nothing_is_left_after_an_interruption_at_the_start(monkeypatch):
    add, added = _Entry.add, []

    def interrupted(name, functions):
        if added:
            raise KeyboardInterrupt
        added.append(name)
        add(name, functions)

    monkeypatch.setattr(_Entry, "add", interrupted)
    with pytest.raises(KeyboardInterrupt):
        _run(_rows(), CALLS["expression"] + FUNCTIONS["calls another"])
    assert added and not {OF, OTHER} & set(_CUSTOM_FUNCTIONS)
    monkeypatch.undo()
    assert _run(_rows(), CALLS["expression"] + ASK)[0]


# The function of the program itself, under the same name.
def _own(*_):
    return Literal("own")


def _of_raw(expression, context):
    return Literal(len(expression.expr))


def _in_a_thread(function, context=None):
    """Run it in another thread; return its result or error."""
    outcome = []

    def target():
        try:
            outcome.append(function())
        except Exception as error:  # noqa: BLE001 - the test looks at it
            outcome.append(error)

    thread = threading.Thread(target=target if context is None else lambda: context.run(target))
    thread.start()
    thread.join(30)
    return outcome[0]


def _value(graph=None):
    query = "SELECT ?v { BIND(<http://e/of>(<http://e/a>) AS ?v) }"
    return next(iter((Graph() if graph is None else graph).query(query)), [None])[0]


@pytest.mark.parametrize("raw", [False, True])
def test_the_program_keeps_its_own_function(raw):
    register_custom_function(OF, _of_raw if raw else _own, raw=raw)
    entry = _CUSTOM_FUNCTIONS[OF]
    own = Literal(1) if raw else Literal("own")
    seen = []

    def function(data, _):
        seen.extend([_value(data), _in_a_thread(_value)])
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [Literal(True), own]
    assert _CUSTOM_FUNCTIONS[OF] == entry
    assert _value() == own


def test_the_wrong_number_of_arguments_for_the_function_of_the_program():
    register_custom_function(OF, lambda: Literal("own"))
    seen = []

    def function(data, _):
        seen.append(_in_a_thread(_value))
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [_value()] == [None]


@pytest.mark.parametrize("another", [False, True])
@pytest.mark.parametrize("before", [False, True])
@pytest.mark.parametrize("change", ["register", "remove"])
def test_a_change_of_the_program_during_the_run_stays(change, before, another):
    if before:
        register_custom_function(OF, _own)

    def newer(*_):
        return Literal("newer")

    def function(data, _):
        if change == "register":
            register_custom_function(OF, newer, override=True)
        else:
            unregister_custom_function(OF)
        if another:
            # This validation starts and ends after the change.
            _run(_rows(), CALLS["expression"] + ASK)
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert _CUSTOM_FUNCTIONS.get(OF) == ((newer, False) if change == "register" else None)


def test_a_validation_inside_of_a_function():
    seen = []

    def outer(data, _):
        seen.append(_value(data))
        _run(lambda d, _: seen.append(_value(d)) or Literal(True), CALLS["expression"] + NEVER)
        # This one has no such function, so the one of the outer validation counts.
        other = NEVER.replace("ex:of", "ex:other")
        _run(lambda d, _: seen.append(_value(d)) or Literal(True), CALLS["expression"] + other)
        seen.append(_value(data))
        return Literal(True)

    _run(outer, CALLS["expression"] + ASK)
    assert seen == [Literal(True), Literal(False), Literal(True), Literal(True)]


def test_two_validations_at_the_same_time():
    # pyparsing can fail from then on if the first query of a kind runs in two threads at once.
    _run(lambda data, _: _value(data), CALLS["expression"] + ASK)
    both = threading.Barrier(2, timeout=30)
    seen = {}

    def validate(name, functions):
        def function(data, _):
            both.wait()
            own = _value(data)
            both.wait()
            threads = [
                _in_a_thread(lambda: _value(data)),
                _in_a_thread(lambda: _value(data), contextvars.copy_context()),
            ]
            both.wait()
            seen[name] = own, *threads
            return Literal(True)

        return lambda: _run(function, CALLS["expression"] + functions)

    threads = [
        threading.Thread(target=validate(name, functions))
        for name, functions in (("ask", ASK), ("never", NEVER))
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(60)
    for name, value in (("ask", True), ("never", False)):
        own, without_context, with_context = seen[name]
        assert own == with_context == Literal(value)
        assert isinstance(without_context, turbo.ReportableRuntimeError)
        assert "several validations" in str(without_context)


@pytest.mark.parametrize("place", PLACES)
def test_the_error_of_a_thread_is_not_lost(place):
    seen = []

    def inner(data, _):
        seen.append(_in_a_thread(lambda: list(data.query(PLACES[place]))))
        return Literal(True)

    def outer(data, _):
        _run(inner, CALLS["expression"] + NEVER)
        return Literal(True)

    _run(outer, CALLS["expression"] + ASK)
    assert isinstance(seen[0], turbo.ReportableRuntimeError)


def test_a_thread_of_the_only_validation():
    seen = []

    def function(data, _):
        seen.append(_in_a_thread(lambda: _value(data)))
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [Literal(True)]


@pytest.mark.parametrize("inference", [None, "rdfs"])
@pytest.mark.parametrize("kind", ["text", "graph", "dataset", "native", "ontology"])
def test_a_query_with_the_prefixes_of_the_data(kind, inference):
    """The prefixes of the caller, as pySHACL passes them on."""
    text = "@prefix mine: <http://f/> . ex:a a ex:C ; ex:p ex:b ; mine:p ex:b ."
    found = []

    def function(data, _):
        found.append(data.query("ASK { ?s ex:p ?o ; mine:p ?o }").askAnswer)
        return Literal(found[-1])

    options = {"inference": inference, "advanced": True}
    if kind == "ontology":
        # Only the ontology has the prefix ex.
        text = text.replace("ex:a a ex:C ; ex:p", "<http://e/a> a <http://e/C> ; <http://e/p>")
        text = text.replace("ex:b", "<http://e/b>")
        options["ont_graph"] = Graph().parse(data=PREFIXES + "ex:o a ex:O .", format="turtle")
    else:
        text = PREFIXES + text
    make = {"graph": Graph, "ontology": Graph, "dataset": Dataset, "native": rdflib_turbo.Graph}
    data = text if kind == "text" else make[kind]().parse(data=text, format="turtle")
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALLS["expression"], format="turtle"))
    shapes.add_shacl_function(str(F), function, (False,))
    assert turbo.validate(data, shacl_graph=shapes, **options)[0] is True
    assert found == [True]


def test_a_rule_that_queries_with_the_prefixes_of_the_data():
    query = "SELECT * { ?s ex:p ?o FILTER(ex:of(?s)) }"
    result = _run(_rows(query), CALLS["rule"] + ASK, runner=RuleExpandRunner)
    assert (URIRef("http://e/a"), URIRef("http://e/made"), Literal(True)) in result
