"""A query of a function in Python calls the functions of the shapes graph, as in pySHACL."""

import copy
import importlib
import importlib.util
import os
import pickle
import random
import subprocess
import sys
import threading
import warnings
from collections import Counter

import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import RDF, SH, SKOS, BNode, Dataset, Graph, Literal, URIRef, plugin
from rdflib.graph import ReadOnlyGraphAggregate
from rdflib.plugins.sparql import prepareQuery, prepareUpdate
from rdflib.plugins.sparql.operators import (
    _CUSTOM_FUNCTIONS,
    register_custom_function,
    unregister_custom_function,
)
from rdflib.plugins.sparql.processor import SPARQLProcessor, SPARQLUpdateProcessor
from rdflib.plugins.sparql.sparql import SPARQLError
from rdflib.query import Processor, UpdateProcessor
from upstream_support.process_launch import Popen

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


def test_the_table_of_rdflib_stays_as_it_is():
    before, seen = dict(_CUSTOM_FUNCTIONS), []

    def function(data, _):
        seen.append(_value(data))
        assert before == _CUSTOM_FUNCTIONS
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [Literal(True)]


def test_without_advanced_nothing_runs_in_python():
    for engine in (pyshacl, turbo):
        _run(pytest.fail, CALLS["expression"] + ASK, engine=engine, advanced=False)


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


@pytest.mark.needs_original(reason="compares with pySHACL itself")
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
    with pytest.raises(turbo.ReportableRuntimeError) as caught:
        _run(_rows(PLACES[place]), CALLS["expression"] + ASK)
    assert caught.value.__cause__ is error


@pytest.mark.parametrize("error", [ValueError, KeyboardInterrupt, TimeoutError])
def test_nothing_is_left_after_an_error(error):
    def function(data, node):
        assert _rows()(data, node).value
        raise error

    for runner in (turbo.Validator, RuleExpandRunner):
        with pytest.raises(error):
            _run(function, CALLS["rule"] + ASK, runner=runner)
        assert OF not in _CUSTOM_FUNCTIONS


# The function of the program itself, under the same name.
def _own(*_):
    return Literal("own")


def _of_raw(expression, context):
    return Literal(len(expression.expr))


def _in_a_thread(function):
    """Run it in another thread; return its result or error."""
    outcome = []

    def target():
        try:
            outcome.append(function())
        except Exception as error:  # noqa: BLE001 - the test looks at it
            outcome.append(error)

    thread = threading.Thread(target=target)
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
        # Nor has this one, which has no functions at all.
        _run(lambda d, _: seen.append(_value(d)) or Literal(True), CALLS["expression"])
        seen.append(_value(data))
        return Literal(True)

    _run(outer, CALLS["expression"] + ASK)
    assert seen == [Literal(True), Literal(False), Literal(True), Literal(True), Literal(True)]


def test_two_validations_at_the_same_time():
    # pyparsing can fail from then on if the first query of a kind runs in two threads at once.
    _run(lambda data, _: _value(data), CALLS["expression"] + ASK)
    both = threading.Barrier(2, timeout=30)
    seen = {}

    def validate(name, functions):
        def function(data, _):
            both.wait()
            seen[name] = _value(data), _in_a_thread(lambda: _value(data)), _value()
            both.wait()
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
    assert seen == {
        name: (Literal(value), Literal(value), None)
        for name, value in (("ask", True), ("never", False))
    }


OWN_IN_SHAPES = """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:sparql [
    sh:select "SELECT $this WHERE { $this ex:p ?v FILTER(<http://e/of>(?v) = 'own') }" ;
    sh:prefixes ex:O ] . ex:O sh:declare [ sh:prefix "ex" ;
    sh:namespace "http://e/"^^xsd:anyURI ] ."""


@pytest.mark.parametrize("where", ["inside", "thread"])
def test_the_function_of_the_program_in_shapes_beside_another_validation(where):
    """Another validation, that has a function with this name, changes nothing for them."""
    register_custom_function(OF, _own)

    def own():
        data, shapes = (Graph().parse(data=PREFIXES + text, format="turtle") for text in OWN)
        return turbo.validate(data, shacl_graph=shapes, advanced=True)[0]

    OWN = "ex:a ex:p 5 .", OWN_IN_SHAPES
    with warnings.catch_warnings():
        # rdflib-turbo before 0.2.76 does not call it. The result has to be the same then too.
        warnings.simplefilter("ignore")
        alone, seen = own(), []

        def function(data, _):
            seen.extend([_value(data), own() if where == "inside" else _in_a_thread(own)])
            return Literal(True)

        _run(function, CALLS["expression"] + ASK)
    assert seen == [Literal(True), alone]


ALL = "SELECT DISTINCT ?s { ?s <http://e/p> ?o FILTER(<http://e/of>(?s)) }"
DERIVED = {
    "data": lambda data: data,
    "impl": lambda data: data.impl,
    # Copies of the data itself do not work, as in pySHACL. clone() does.
    "copy of impl": lambda data: copy.copy(data.impl),
    "deepcopy of impl": lambda data: copy.deepcopy(data.impl),
    "clone": lambda data: data.clone(),
    "cbd": lambda data: data.cbd(URIRef("http://e/a")),
    "graphs": lambda data: next(iter(data.graphs())),
    "get_context": lambda data: data.get_context("http://e/any"),
    "resource": lambda data: data.resource("http://e/a").graph,
    "same store": lambda data: Graph(data.store, data.impl.identifier),
    "dataset": lambda data: Dataset(data.store, default_union=True),
    "graph of a dataset": lambda data: Dataset(data.store).graph(data.impl.identifier),
    "graphs of a dataset": lambda data: max(Dataset(data.store).graphs(), key=len),
}
A_ONLY = [(URIRef("http://e/a"),)]


@pytest.mark.needs_original(reason="makes a graph over a store of RDFLib")
@pytest.mark.parametrize("options", [{}, {"inference": "rdfs"}], ids=["none", "rdfs"])
@pytest.mark.parametrize("kind", DERIVED)
def test_graphs_that_come_from_the_data(kind, options):
    seen = []

    def function(data, _):
        graph = DERIVED[kind](data)
        prepared = prepareQuery(ALL)
        for query in (ALL, prepared, prepared):
            seen.append(sorted(set(graph.query(query))))
        seen.append(sorted(set(graph.query(ALL, processor="sparql", result="sparql"))))
        return Literal(True)

    # Without a literal, which inference with a function in Python can refuse.
    data = PREFIXES + "ex:a a ex:C ; ex:p ex:b . ex:b ex:p ex:c ."
    # With inference, everything has a type.
    functions = ASK.replace("$x a ?t", "$x a <http://e/C>")
    _run(function, CALLS["expression"] + functions, data=data, **options)
    assert seen == [A_ONLY] * 4


def test_a_graph_of_ones_own_does_not_have_the_functions():
    """This is documented. RDFLib alone does not tell that a query calls an unknown function."""
    seen = []

    def function(data, _):
        own = Graph()
        for triple in data.impl:
            own.add(triple)
        received = data.clone()
        received.add((URIRef("http://e/c"), URIRef("http://e/p"), Literal(1)))
        received.add((URIRef("http://e/c"), RDF.type, URIRef("http://e/C")))
        seen.extend(len(list(graph.query(ALL))) for graph in (own, data.impl + Graph(), received))
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [0, 0, 2]


@pytest.mark.needs_original(reason="looks at the class of an RDFLib graph")
def test_the_graph_looks_as_it_does_without_the_functions():
    kept = []

    def function(data, _):
        kept.append(data)
        return Literal(True)

    for functions in (ASK, ""):
        _run(function, CALLS["expression"] + functions)
    with_functions, without = kept
    assert type(with_functions) is type(without)
    assert type(with_functions.impl) is Graph
    assert type(with_functions.store) is type(Graph().store)
    assert repr(with_functions.impl).replace(with_functions.impl.identifier, "") == repr(
        without.impl
    ).replace(without.impl.identifier, "")
    assert with_functions.impl == Graph(identifier=with_functions.impl.identifier)
    again = pickle.loads(pickle.dumps(with_functions.impl))
    assert set(again) == set(with_functions.impl)
    assert _value(with_functions) == Literal(True)
    # It has left the validation, so its functions are only those of the program.
    assert _value(again) is _value(without) is None


def test_a_result_that_is_read_later():
    kept = []

    def function(data, _):
        kept.extend([data.query(ALL), data])
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    result, data = kept
    assert list(result) == list(data.query(ALL)) == A_ONLY


def test_an_update_that_calls_a_function():
    seen = []
    where = "WHERE { ?s <http://e/p> ?o FILTER(<http://e/of>(?s)) }"
    update = f"INSERT {{ ?s <http://e/new> 1 }} {where}"

    def function(data, _):
        for text in (update, prepareUpdate(update.replace("new", "newer"))):
            data.impl.update(text)
        data.impl.update("INSERT DATA { <http://e/a> <http://e/newest> 1 }")
        seen.extend(sorted(p[len("http://e/") :] for p in data.predicates() if "new" in p))
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == ["new", "newer", "newest"]


@pytest.mark.parametrize(
    ("text", "options"),
    [
        ("PREFIX x: <http://e/> SELECT DISTINCT ?s { ?s x:p ?o FILTER(x:of(?s)) }", {}),
        ("prefix : <http://e/> SELECT DISTINCT ?s { ?s :p ?o FILTER(:of(?s)) }", {}),
        ("PREFIX x: <http://e/o> SELECT DISTINCT ?s { ?s ex:p ?o FILTER(x:f(?s)) }", {}),
        ("PREFIX x: # here\n <http://e/> SELECT DISTINCT ?s { ?s x:p ?o FILTER(x:of(?s)) }", {}),
        ("BASE <http://e/> SELECT DISTINCT ?s { ?s <p> ?o FILTER(<of>(?s)) }", {}),
        ("SELECT DISTINCT ?s { ?s <p> ?o FILTER(<of>(?s)) }", {"base": "http://e/"}),
        ("SELECT DISTINCT ?s { ?s <http://e/p> ?o FILTER(<http://e/\\u006ff>(?s)) }", {}),
        ("SELECT DISTINCT ?s { ?s ex:p ?o FILTER(?o=?o&&ex:of(?s)) }", {}),
        ("SELECT DISTINCT ?s { ?s ex:p ?o FILTER(?o=?o && ex:of\n(?s)) }", {}),
        ("SELECT DISTINCT ?s { ?s y:p ?o FILTER(y:of(?s)) }", {"initNs": {"y": "http://e/"}}),
    ],
    ids=[
        "prefix",
        "empty",
        "in the name",
        "comment",
        "base",
        "option",
        "escape",
        "after a sign",
        "on two lines",
        "initNs",
    ],
)
def test_each_way_to_write_the_name(text, options):
    seen = []

    def function(data, _):
        seen.extend(data.query(text, **options))
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == A_ONLY


def test_a_query_without_a_call_is_left_to_rdflib():
    seen = []

    def function(data, _):
        for text in ("ASK { ?s ?p <http://e/of> }", "ASK { ?s ?p '<http://e/of>(1)' }", "ASK {}"):
            seen.append(data.query(text).askAnswer)
        # What RDFLib refuses stays an error of RDFLib.
        with pytest.raises(AttributeError):
            data.query(5)
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert seen == [False, False, True]


JS = "sh:parameter [ sh:path ex:x ] ; sh:jsFunctionName"
BIG = f"""ex:big a sh:JSFunction ; {JS} "jsBig" ; sh:jsLibrary [ sh:jsLibraryURL "big.js" ] ;
    sh:returnType xsd:boolean ."""
IN_SPARQL = """ex:S a sh:NodeShape ; sh:targetNode ex:a , ex:b ; sh:sparql [
    sh:select "SELECT $this ?value WHERE { $this <http://e/p> ?value FILTER(CALL(?value)) }" ] ."""
THROUGH = f"""ex:of a sh:SPARQLFunction ; {X}
    sh:select "SELECT (<http://e/big>($x) AS ?r) {{ }}" ."""


@pytest.mark.parametrize("engine", [pyshacl, turbo])
@pytest.mark.parametrize("beside", [False, True], ids=["alone", "beside Python"])
@pytest.mark.parametrize("called", ["big", "of"])
def test_shapes_in_sparql_that_call_a_function_in_javascript(called, beside, engine, tmp_path):
    pytest.importorskip("pyduktape2")
    (tmp_path / "big.js").write_text("function jsBig($x) { return Number($x.lex) > 6; }")
    seen = []
    shapes = IN_SPARQL.replace("CALL", f"<http://e/{called}>") + BIG + THROUGH
    shapes = shapes.replace('"big.js"', f'"{(tmp_path / "big.js").as_uri()}"^^xsd:anyURI')
    if beside:
        shapes += CALLS["expression"].replace("ex:S", "ex:T")
    query = "SELECT ?o { ?s <http://e/p> ?o FILTER(<http://e/of>(?o)) }"
    data = PREFIXES + "ex:a ex:p 5 . ex:b ex:p 7 ."
    _, report, _ = _run(_rows(query, seen), shapes, data=data, engine=engine, use_js=True)
    assert set(report.objects(None, SH.value)) == {Literal(7)}
    assert len(list(report.subjects(RDF.type, SH.ValidationResult))) == 1
    assert seen == ([[(Literal(7),)]] if beside else [])


@pytest.mark.parametrize("change", ["Function", "translateQuery", "evalQuery", "store"])
def test_another_form_in_a_new_rdflib_is_an_error(change, monkeypatch):
    """This package depends on how RDFLib translates a query. If this test passes and those above
    fail with an error about the version of RDFLib, adapt ShapeFunctions to the new form."""
    from pyshacl_turbo import _shape_functions

    if change == "store":
        # RDFLib does not ask the store of a graph.
        monkeypatch.setattr("pyshacl_turbo._store_queries._BOTH", ())
    else:
        monkeypatch.setattr(_shape_functions, change, lambda *_, **__: None)
    _shape_functions._check_rdflib.cache_clear()
    try:
        with pytest.raises(turbo.ReportableRuntimeError, match="Use another version of RDFLib"):
            _shape_functions._check_rdflib()
    finally:
        _shape_functions._check_rdflib.cache_clear()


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


TWO = (
    PREFIXES
    + """ex:a ex:p 5 ; ex:q ex:b , 7 ; ex:r 'x' . ex:b ex:p ex:a ; ex:q 'x' . ex:c ex:r 7 .
[] ex:blank 1 ; ex:p 7 ; ex:q ex:a ."""
)
NODES = (
    "<http://e/a>",
    "<http://e/b>",
    "<http://e/c>",
    "<http://e/none>",
    "7",
    '"x"',
    "1/0",
    "?blank",
)
NO_VALUE = "no value"
BLANK = BNode("each parse gives another label")


def _both(functions, calls):
    """What each call gives in a query of a function in Python, and in sh:sparql.

    In the place of the values, it can be the class of the error that ends the validation.
    """
    binds = " ".join(
        f'BIND(COALESCE({call}, "{NO_VALUE}") AS ?v{n})' for n, call in enumerate(calls)
    )
    names = " ".join(f"?v{n}" for n in range(len(calls)))
    # One result for each call, with its number, because a result has one value.
    unions = " UNION ".join(
        f'{{ ?blank <http://e/blank> 1 BIND({call} AS ?found) BIND(COALESCE(?found, "{NO_VALUE}") AS ?value) BIND({n} AS ?n) }}'
        for n, call in enumerate(calls)
    )
    found = []

    def function(data, _):
        query = f"SELECT {names} {{ ?blank <http://e/blank> 1 {binds} }}"
        found.extend(tuple(row) for row in data.query(query))
        return Literal(True)

    python = CALLS["expression"] + functions
    shape = f"""ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:sparql [ sh:message "{{?n}}" ;
        sh:select \"\"\"SELECT $this ?value ?n {{ {unions} }}\"\"\" ] . {functions}"""
    try:
        _run(function, python, data=TWO)
        in_python = list(found[0])
    except Exception as error:  # noqa: BLE001 - both have to stop, whatever the class is
        in_python = type(error).__name__
    try:
        report = _run(function, shape, data=TWO)[1]
        values = {
            int(str(report.value(result, SH.resultMessage))): report.value(result, SH.value)
            for result in report.subjects(RDF.type, SH.ValidationResult)
        }
        in_sparql = [values[n] for n in range(len(calls))]
    except Exception as error:  # noqa: BLE001
        in_sparql = type(error).__name__
    return tuple(
        found if isinstance(found, str) else [BLANK if isinstance(v, BNode) else v for v in found]
        for found in (in_python, in_sparql)
    )


@pytest.mark.parametrize(
    "select",
    [
        "SELECT ?r { OPTIONAL { $x <http://e/none> ?r } }",
        "SELECT ?r { BIND(1/0 AS ?r) }",
        "SELECT (1/0 AS ?r) { }",
    ],
    ids=["OPTIONAL", "1/0 in BIND", "1/0 in SELECT"],
)
def test_a_result_variable_without_a_value(select):
    function = f'ex:of a sh:SPARQLFunction ; {X}sh:select "{select}" .'
    call = "<http://e/of>(<http://e/a>)"
    calls = [call, f"COALESCE({call}, 3)", f"IF(!{call}, 1, 2)", f"{call} || true"]
    none = Literal(NO_VALUE)
    in_python, in_sparql = _both(function, calls)
    assert in_python == in_sparql == [none, Literal(3), none, Literal(True)]

    for query, rows in (
        (f"SELECT ?s ?v {{ ?s <http://e/p> ?o BIND({call} AS ?v) FILTER(!bound(?v)) }}", 3),
        (f"SELECT ?s {{ ?s <http://e/p> ?o FILTER(!{call}) }}", 0),
        (f"SELECT ?s {{ ?s <http://e/p> ?o FILTER({call}) }}", 0),
    ):
        seen = []
        _run(_rows(query, seen), CALLS["expression"] + function, data=TWO)
        assert len(seen[0]) == rows


def test_the_ported_function_keeps_the_error_of_pyshacl():
    from pyshacl.functions.shacl_function import SPARQLFunction as ReferenceFunction
    from pyshacl.shapes_graph import ShapesGraph as ReferenceShapes
    from pyshacl_turbo_ported.functions.shacl_function import SPARQLFunction

    text = f'{PREFIXES}ex:of a sh:SPARQLFunction ; {X}sh:select "SELECT (1/0 AS ?r) {{ }}" .'
    graph = Graph().parse(data=text, format="turtle")
    for function, shapes in (
        (ReferenceFunction, ReferenceShapes),
        (SPARQLFunction, turbo.ShapesGraph),
    ):
        with pytest.raises(KeyError):
            function(OF, shapes(graph)).execute_select(graph, {})


class _Functions:
    """Functions of the shapes with random queries, of which some call each other."""

    def __init__(self, seed):
        self._random = random.Random(seed)

    def _pick(self, *choices):
        return self._random.choice(choices)

    def make(self):
        self._optional = self._random.random() < 0.3
        second = "sh:parameter [ sh:path ex:y ; sh:order 2 ; sh:optional true ] ; "
        text = ""
        for name, inner in ((OTHER, None), (OF, OTHER)):
            head = f"{name.n3()} a sh:SPARQLFunction ; {X}{second if self._optional else ''}"
            kind = self._pick("sh:select", "sh:select", "sh:ask")
            query = self._select(inner) if kind == "sh:select" else self._ask(inner)
            text += f'{head}{kind} """{query}""" .\n'
        arguments = [(node,) for node in NODES]
        if self._optional:
            arguments += [(self._pick(*NODES), self._pick(*NODES)) for _ in range(4)]
        calls = [f"{OF.n3()}({', '.join(each)})" for each in arguments]
        # One of them as the argument of another one.
        calls += [f"{OF.n3()}({call})" for call in calls]
        return text, calls + [f"({call}) = 7" for call in calls[:3]]

    def _ask(self, inner):
        return f"ASK {{ {self._pattern(inner)} }}"

    def _select(self, inner):
        expression = self._expression(inner)
        body = self._pattern(inner)
        end = self._pick("ORDER BY ?r", "ORDER BY DESC(?r)", "ORDER BY ?r LIMIT 1")
        return self._pick(
            f"SELECT ?r {{ {body} }} {end}",
            f"SELECT ?r {{ {body} }} {end}",
            f"SELECT ?r ?v {{ {body} OPTIONAL {{ ?r <http://e/q> ?v }} }} ORDER BY ?r ?v",
            f"SELECT ({expression} AS ?r) {{ }}",
            f"SELECT ?r {{ BIND({expression} AS ?r) }}",
            f"SELECT ?r {{ {body} FILTER({expression}) }} {end}",
            f"SELECT (COUNT(?r) AS ?n) {{ {body} }}",
            f"SELECT (MAX(?r) AS ?n) {{ {body} FILTER(isNUMERIC(?r)) }}",
            "SELECT $x { }",
            "SELECT ?other { }",
        )

    def _pattern(self, inner):
        path = self._pick("<http://e/p>", "<http://e/q>", "<http://e/r>", "<http://e/none>")
        return self._pick(
            f"$x {path} ?r",
            f"$x {path} ?r",
            f"?r {path} $x",
            f"OPTIONAL {{ $x {path} ?r }}",
            f"VALUES ?z {{ 1 }} OPTIONAL {{ $x {path} ?r }}",
            f"$x {path} ?z BIND({self._expression(inner)} AS ?r)",
            f"$x {path} ?r FILTER(!({self._expression(inner)}))",
            f"$x {path} ?r FILTER NOT EXISTS {{ $x <http://e/r> ?z FILTER(bound($x)) }}",
            f"{{ $x {path} ?r }} UNION {{ BIND({self._expression(inner)} AS ?r) }}",
        )

    def _expression(self, inner):
        plain = self._pick(
            "$x",
            "1/0",
            "?free",
            "bound($x)",
            "isIRI($x)",
            "DATATYPE($x)",
            "$x = 7",
            "COALESCE($y, 3)",
        )
        if inner is None:
            return plain
        call = f"{inner.n3()}({self._pick('$x', '$x', '?free', '1/0', '7')})"
        return self._pick(
            call, call, f"COALESCE({call}, {plain})", f"!({call})", f"IF({call}, 1, {plain})", plain
        )


def _compare(seed, count):
    """The functions that give something else in the two places, and what was compared."""
    made, different, seen = _Functions(seed), [], Counter()
    for _ in range(count):
        functions, calls = made.make()
        in_python, in_sparql = _both(functions, calls)
        for value in in_python if isinstance(in_python, list) else [in_python]:
            seen["none" if value == Literal(NO_VALUE) else type(value).__name__] += 1
        if in_python != in_sparql:
            different.append((functions, calls, in_python, in_sparql))
    return different, seen


@pytest.mark.parametrize("seed", range(4))
def test_random_functions_give_the_same_as_in_sh_sparql(seed):
    different, seen = _compare(seed, 12)
    assert not different
    assert min(seen["none"], seen["Literal"], seen["URIRef"]) > 1


# ex:a and ex:c have a value that is bad. ex:b and the others have no next one.
CHAIN = (
    PREFIXES
    + """ex:a ex:p 5 ; ex:q ex:b . ex:b ex:p 7 . ex:c ex:p 9 ; ex:q ex:b .
[] ex:p 11 ; ex:q ex:b ."""
)
BAD = f"""ex:of a sh:SPARQLFunction ; {X}sh:ask "ASK {{ $x <http://e/p> 7 }}" .
ex:other a sh:SPARQLFunction ; {X}sh:select "SELECT ?r {{ $x <http://e/q> ?r }}" ."""
NEXT, DIVIDED = "<http://e/of>(<http://e/other>(?s))", "<http://e/of>(IF(?v = 7, 1/0, ?next))"
ROWS = "?s <http://e/p> ?v"


@pytest.mark.parametrize("read", [list, lambda rows: [row for row in rows]], ids=["list", "for"])
@pytest.mark.parametrize("call", [NEXT, DIVIDED], ids=["no row", "1/0"])
@pytest.mark.parametrize(
    ("query", "found"),
    [
        ("SELECT ?v { ROWS FILTER(CALL) }", {5, 9, 11}),
        ("SELECT ?v { ROWS FILTER(!CALL) }", set()),
        ("SELECT ?v { ROWS BIND(CALL AS ?r) FILTER(bound(?r)) }", {5, 9, 11}),
        ("SELECT ?v { ROWS BIND(CALL AS ?r) }", {5, 7, 9, 11}),
        ("SELECT ?v { ROWS FILTER(COALESCE(CALL, true)) }", {5, 7, 9, 11}),
        ("SELECT ?v { ROWS FILTER(IF(CALL, true, false)) }", {5, 9, 11}),
        ("SELECT ?v { ROWS FILTER(IF(?v = 7, true, CALL)) }", {5, 7, 9, 11}),
        ("SELECT ?v { ROWS FILTER(STR(CALL) = 'true') }", {5, 9, 11}),
        ("SELECT ?v { ROWS FILTER(CALL || ?v = 7) }", {5, 7, 9, 11}),
        ("SELECT ?v { ROWS FILTER EXISTS { ROWS FILTER(CALL) } }", {5, 9, 11}),
        ("SELECT ?v { ROWS FILTER NOT EXISTS { ROWS FILTER(CALL) } }", {7}),
    ],
)
def test_an_argument_without_a_value_counts_for_its_row_only(query, found, call, read):
    rows = ROWS + (" OPTIONAL { ?s <http://e/q> ?next }" if call is DIVIDED else "")
    query = query.replace("ROWS", rows).replace("CALL", call)
    seen = []

    def function(data, _):
        seen.extend(read(data.query(query)))
        return Literal(not seen)

    conforms = _run(function, CALLS["expression"] + BAD, data=CHAIN)[0]
    assert {row[0].value for row in seen} == found
    assert conforms is not bool(found)


@pytest.mark.parametrize("read", [list, lambda rows: [row for row in rows]], ids=["list", "for"])
@pytest.mark.parametrize(
    "given", [None, True, 5, "text", TypeError("t"), OSError("o"), KeyError("k")]
)
@pytest.mark.parametrize("inside", [False, True], ids=["directly", "in IF"])
def test_what_a_function_of_the_program_gives_as_an_argument(given, inside, read):
    def of_the_program(node):
        if node != URIRef("http://e/a"):
            return node
        if isinstance(given, Exception):
            raise given
        return given

    call = "<http://e/mine>(?s)"
    argument = f"IF(?v = 5, {call}, ?s)" if inside else call
    query = f"SELECT ?s {{ ?s <http://e/p> ?v FILTER(<http://e/of>({argument})) }}"
    seen = []

    def function(data, _):
        seen.extend(read(data.query(query)))
        return Literal(True)

    def validate():
        return _run(function, CALLS["expression"] + BAD, data=CHAIN)[0]

    mine = URIRef("http://e/mine")
    register_custom_function(mine, of_the_program)
    try:
        if (
            given is None
            or isinstance(given, TypeError)
            or (inside and isinstance(given, KeyError))
        ):
            # RDFLib takes these for "no value".
            assert validate()
            assert seen == [(URIRef("http://e/b"),)]
        else:
            with pytest.raises(turbo.ReportableRuntimeError, match="An argument of the function"):
                validate()
    finally:
        unregister_custom_function(mine, of_the_program)


def test_an_interruption_goes_through(monkeypatch):
    from pyshacl_turbo_ported.functions.shacl_function import SPARQLFunction

    def interrupted(*_):
        raise KeyboardInterrupt

    monkeypatch.setattr(SPARQLFunction, "execute_ask", interrupted)
    with pytest.raises(KeyboardInterrupt):
        _run(_rows(), CALLS["expression"] + ASK)


@pytest.mark.parametrize(
    "statement",
    [
        "ASK { ?s <http://e/p> ?o FILTER(<http://e/of>(?s) && <http://e/mine>(?s)) }",
        ALL.replace("<http://e/of>(?s)", "<http://e/of>(?s) && <http://e/mine>(?s)"),
        """INSERT { ?s <http://e/new> 1 } WHERE { ?s <http://e/p> ?o
            FILTER(<http://e/of>(?s) && <http://e/mine>(?s)) }""",
    ],
    ids=["ASK", "SELECT", "INSERT"],
)
def test_a_function_that_is_not_implemented_does_not_restart_the_query(statement):
    """RDFLib takes this error from a store for "answer it yourself", without the functions."""
    called = []

    def not_implemented(node):
        called.append(node)
        raise NotImplementedError("mine")

    def function(data, _):
        run = data.impl.update if "INSERT" in statement else data.query
        return Literal(bool(list(run(statement))))

    register_custom_function(OTHER, not_implemented)
    statement = statement.replace("http://e/mine", OTHER)
    with pytest.raises((turbo.ReportableRuntimeError, NotImplementedError), match="mine"):
        _run(function, CALLS["expression"] + ASK)
    assert len(called) == 1


def test_a_name_directly_after_a_minus():
    number = f"""ex:of a sh:SPARQLFunction ; {X}sh:select "SELECT (2 AS ?r) {{ }}" ."""
    seen = []
    query = "SELECT ?v { VALUES ?a { 5 } BIND(?a-ex:of(1) AS ?v) }"
    _run(_rows(query, seen), CALLS["expression"] + number)
    assert seen == [[(Literal(3),)]]


@pytest.mark.parametrize("name", ["é", "a.b", "a-b", "a%20b", "a:b", "1", "e\u0301"])
def test_a_name_with_special_characters(name):
    function = ASK.replace("ex:of", f"<http://e/{name}>")
    seen = []
    query = f"SELECT ?v {{ BIND(ex:{name}(<http://e/a>) AS ?v) }}"
    _run(_rows(query, seen), CALLS["expression"] + function)
    assert seen == [[(Literal(True),)]]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize(
    "form", ["sh:ask 'ASK { ?s ?p ?t }'", "sh:select 'SELECT (true AS ?r) {}'"]
)
def test_a_function_without_parameters(form):
    """SHACL-AF 5 lets a function have none. In pySHACL the query loses its rows."""
    seen = {}
    for engine in (pyshacl, turbo):
        rows = []
        _run(
            _rows("SELECT ?v { BIND(<http://e/of>() AS ?v) }", rows),
            CALLS["expression"] + f"ex:of a sh:SPARQLFunction ; {form} .",
            engine=engine,
        )
        seen[engine] = rows
    assert seen == {pyshacl: [[]], turbo: [[(Literal(True),)]]}
    calls = ["<http://e/of>()"]
    in_python, in_sparql = _both(f"ex:of a sh:SPARQLFunction ; {form} .", calls)
    assert in_python == in_sparql == [Literal(True)]


def test_only_the_functions_that_a_query_names_are_prepared(monkeypatch):
    from pyshacl_turbo._shape_functions import ShapeFunctions

    prepare, prepared = ShapeFunctions._in_sparql, []

    def noted(self, node, shapes_graph):
        prepared.append(node)
        return prepare(self, node, shapes_graph)

    monkeypatch.setattr(ShapeFunctions, "_in_sparql", noted)

    def function(data, _):
        data.query("ASK { ?s ?p ?o }")
        assert prepared == []
        return Literal([_value(data), _value(data)] == [Literal(True)] * 2)

    others = "".join(ASK.replace("ex:of", f"ex:g{n}") for n in range(5))
    assert _run(function, CALLS["expression"] + ASK + others)[0]
    assert prepared == [OF]


WITH_THE_ALIASES = f'''
import rdflib, rdflib_turbo, pyshacl_turbo as turbo
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner

DATA, QUERY = {DATA!r}, {QUERY!r}
SHAPES, RULE = {[PREFIXES + call + FUNCTIONS["calls another"] for call in CALLS.values()]!r}
assert type(rdflib.Graph()) is rdflib_turbo.Graph
seen = []

def function(data, _):
    copied = data.clone()
    copied.impl.update("""INSERT {{ <http://e/n> <http://e/p> 1 }}
        WHERE {{ FILTER(<http://e/of>(<http://e/a>)) }}""")
    rows = [len(list(graph.query(QUERY))) for graph in (data, copied)]
    seen.append([*rows, len(copied) - len(data)])
    return rdflib.Literal(True)

def run(runner, kind, shapes):
    data = kind()
    data.parse(data=DATA, format="turtle")
    made = runner(DataGraph.from_rdflib(data), options={{"advanced": True}},
        shacl_graph=rdflib.Graph().parse(data=shapes, format="turtle"))
    made.shacl_graph.add_shacl_function("{F}", function, (False,))
    return made.run()

for kind in (rdflib.Graph, rdflib.Dataset, rdflib.graph.Graph, rdflib.graph.Dataset):
    assert run(turbo.Validator, kind, SHAPES)[0]
    assert run(turbo.Validator, kind, RULE)[0]
    run(RuleExpandRunner, kind, RULE)
print(seen)
'''


def test_with_the_start_up_aliases():
    # A new installation has them, and rdflib.Graph is a graph of the engine then. This process
    # runs without them: see conftest.py.
    env = {name: value for name, value in os.environ.items() if not name.endswith("TURBO_ALIAS")}
    with Popen(
        [sys.executable, "-c", WITH_THE_ALIASES],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    ) as process:
        out, err = process.communicate(timeout=120)
    assert process.returncode == 0, err
    assert out.strip() == str([[1, 1, 1]] * 12)


FACTS = "<urn:s> <urn:p> 1 , <urn:s> . <http://e/s> <http://e/p> 5 ."


def _with_function(graph, name, function):
    from pyshacl_turbo._shape_functions import ShapeFunctions
    from pyshacl_turbo._store_queries import StoreQueries

    functions = object.__new__(ShapeFunctions)
    functions._makers = {URIRef(name): lambda: function}
    functions._prepared, functions._translated = {}, {}
    return StoreQueries.add(graph, lambda: functions)


def _with_function_of(data, graph):
    """Give another graph the functions that the data of a callback has."""
    from pyshacl_turbo._store_queries import StoreQueries

    return StoreQueries.pass_on(data.impl, graph)


def _data_of(kind):
    """A graph or dataset, of which the functions of the shapes know that nothing calls them."""
    data = Graph() if kind == "graph" else Dataset(default_union=kind == "union")
    data.parse(data=DATA, format="turtle")
    if kind != "graph":
        named = data.graph(URIRef("urn:named")).parse(data=FACTS, format="turtle")
        if kind == "other default":
            data.default_graph = named
    return _with_function(data, "http://e/never", pytest.fail)


def _answers(text, name, prefixes=None, kind=Graph):
    """What our graph and RDFLib itself make of a query, and how often they call the function."""
    answers = []
    for ours in (True, False):
        called = []

        def of(expression, _, called=called):
            called.append(list(expression["expr"]))
            return Literal(True)

        graph = kind().parse(data=FACTS, format="turtle")
        if kind is Dataset:
            graph.graph(URIRef("urn:named")).parse(data=FACTS, format="turtle")
        if ours:
            _with_function(graph, name, of)
        else:
            register_custom_function(URIRef(name), of, raw=True)
        try:
            result = graph.query(text, initNs=prefixes)
            answer = result.type, result.askAnswer, sorted(map(str, result)), len(called)
        except Exception as error:  # noqa: BLE001 - both have to give the same one
            answer = type(error), str(error)
        finally:
            _CUSTOM_FUNCTIONS.pop(URIRef(name), None)
        answers.append(answer)
    return answers


@pytest.mark.needs_original(reason="compares with RDFLib's own query engine")
@pytest.mark.parametrize(
    ("text", "name", "prefixes"),
    [
        ("FILTER(skos:isBad(?o))", f"{SKOS}isBad", {"ex": "http://e/"}),
        ("FILTER(sh:isBad(?o))", f"{SH}isBad", {"ex": "http://e/"}),
        ("FILTER(ex:a:b(?o))", "http://e/a:b", {"ex": "http://e/"}),
        ("FILTER(:f(?o))", "http://e/f", {None: "http://e/"}),
        ("FILTER(ex:a\u1680b(?o))", "http://e/a\u1680b", {"ex": "http://e/"}),
        ("PREFIX #a: <http://u/>\n z: <http://e/> FILTER(z:f(?o))", "http://e/f", {}),
        ("PREFIX\u00e9: <http://e/> FILTER(\u00e9:f(?o))", "http://e/f", {}),
        ("BASE <http://e/>\n# ?xPREFIX a: <u>\n FILTER(<isBad>(?o))", "http://e/isBad", {}),
        ("# ?xPREFIX a: <u>\n FILTER(<http://e\\u002fisBad>(?o))", "http://e/isBad", {}),
    ],
)
def test_a_name_that_is_hard_to_see_in_the_text(text, name, prefixes):
    before, condition = text.split("FILTER")
    text = f"{before} SELECT * {{ ?s ?p ?o FILTER{condition} }}"
    ours, own = _answers(text, name, prefixes)
    assert ours == own
    assert (len(own[2]), own[3]) == (3, 3)


def _a_name(choose, first, inside, last):
    size = choose.randrange(4)
    middle = "".join(choose.choice(inside) for _ in range(size))
    return choose.choice(first) + middle + (choose.choice(last) if size else "")


@pytest.mark.needs_original(reason="compares with RDFLib's own query engine")
@pytest.mark.parametrize("seed", range(4))
def test_a_query_gets_the_answer_of_rdflib_random(seed):
    choose = random.Random(seed)
    base = [*"aZ\u00e9\u017f\u1680\u200c\u3042\ufdf0", "\U00010400", "prefix", "base"]
    letters = [*base, *"_-09\u00b7\u0300\u203f"]
    local = [*letters, ":", "%20", "%e9"]
    first = [letter for letter in local if letter not in "-\u00b7\u0300\u203f"]
    called = 0
    for _ in range(150):
        prefix = choose.choice(["", "skos", "owl", _a_name(choose, base, [*letters, "."], letters)])
        name = choose.choice(["", _a_name(choose, first, [*local, "."], local)])
        space = choose.choice(["http://e/", "http://e/x#", "urn:x:", "http://\u00e9/"])
        gap = choose.choice([" ", "\n", "\t", " # PREFIX q: <urn:q>\n", "#:\n"])
        case = choose.choice(["PREFIX", "prefix", "Prefix"])
        declared, prefixes = choose.choice(
            [
                (f"{case}{gap}{prefix}:{choose.choice(['', gap])}<{space}>", {}),
                ("", {prefix: space}),
            ]
        )
        # Not every query calls the function, or can be read at all.
        call = choose.choice([f"{prefix}:{name}", f"{prefix}:{name}", f"<{space}{name}>", "ex:no"])
        call += choose.choice(["", " ", "\n", " #)\n"]) + choose.choice(
            ["(?o)", "(?o)", "(1)", "("]
        )
        before = choose.choice(["", "?o=", "!", "1+", "?o-", "true&&", "<urn:y>=", "?o<1||"])
        text = declared + choose.choice(
            [
                f"\nSELECT * {{ ?s ?p ?o FILTER({before}{call}) }}",
                f"\nSELECT ({before}{call} AS ?v) {{ ?s ?p ?o }} ORDER BY ?v",
                f"\nASK {{ ?s ?p ?o . OPTIONAL {{ ?s <urn:p> ?q FILTER({before}{call}) }} }}",
                f"\nCONSTRUCT {{ ?s ?p ?v }} {{ ?s ?p ?o BIND({before}{call} AS ?v) }}",
                f"\nSELECT * {{ GRAPH ?g {{ ?s ?p ?o }} FILTER({before}{call}) }}",
            ]
        )
        ours, own = _answers(text, space + name, prefixes, choose.choice([Graph, Dataset]))
        assert ours == own, text
        called += len(own) == 4 and own[3] > 0
    assert called > 30


OF_ALL = "SELECT ?s ?p ?o { ?s ?p ?o }"


@pytest.mark.needs_original(reason="compares with RDFLib's own query engine")
@pytest.mark.parametrize(
    "text",
    [
        *(OF_ALL, "SELECT ?g ?o { GRAPH ?g { ?s ?p ?o } }", "DESCRIBE <urn:s>", "SELECT"),
        "SELECT ?g ?o FROM NAMED <urn:named> { GRAPH ?g { ?s ?p ?o } }",
        "CONSTRUCT { ?s ?p [] } { ?s ?p ?o }",
        "SELECT ?o { ?s <p> ?o }",
    ],
)
@pytest.mark.parametrize("kind", ["graph", "dataset", "union", "other default", "part"])
@pytest.mark.parametrize("options", [{}, {"base": "http://e/"}])
def test_a_query_without_a_call_gets_the_answer_of_rdflib(text, kind, options):
    data = _data_of(kind)
    if kind == "part":
        data = data.graph(URIRef("urn:named"))
    answers = []
    for own in (False, True):
        try:
            result = data.query(text, use_store_provided=not own, **options)
            rows = list(result)
            answers.append((result.type, len(rows)))
            if result.type == "SELECT":
                answers[-1] += (sorted(map(str, rows)),)
        except Exception as error:  # noqa: BLE001 - both have to give the same one
            answers.append((type(error), str(error)))
    assert answers[0] == answers[1]


@pytest.mark.needs_original(reason="compares with RDFLib's own query engine")
@pytest.mark.parametrize(
    "text",
    [
        "INSERT DATA { <urn:n> <p> 1 . GRAPH <urn:named> { <urn:n> <p> 2 } }",
        "DELETE { ?s ?p ?o } INSERT { ?s <urn:q> ?o } WHERE { ?s ?p ?o FILTER(isIRI(?o)) }",
        "WITH <urn:named> DELETE { ?s ?p ?o } WHERE { ?s ?p ?o }",
        "INSERT { GRAPH ?g { ?s <urn:q> 1 } } WHERE { GRAPH ?g { ?s ?p ?o } }",
        *("DELETE WHERE { ?s ?p 5 }", "CLEAR DEFAULT", "DROP ALL", "MOVE"),
        "ADD DEFAULT TO <urn:named>",
    ],
)
@pytest.mark.parametrize("kind", ["graph", "dataset", "union", "other default"])
def test_an_update_without_a_call_does_what_rdflib_does(text, kind):
    left = []
    for own in (False, True):
        data = _data_of(kind)
        try:
            data.update(text, use_store_provided=not own)
            error = None
        except Exception as raised:  # noqa: BLE001 - both have to give the same one
            error = type(raised), str(raised)
        left.append((error, sorted(map(str, data if kind == "graph" else data.quads()))))
    assert left[0] == left[1]


def test_a_text_is_translated_once(monkeypatch):
    from pyshacl_turbo import _shape_functions

    read, parse = [], _shape_functions.parseQuery
    monkeypatch.setattr(_shape_functions, "parseQuery", lambda t: read.append(t) or parse(t))
    monkeypatch.setattr(_shape_functions, "_MOST_TRANSLATED", 2)

    def function(data, _):
        read.clear()
        # The results of one text can be open at the same time.
        first, second = iter(data.query(QUERY)), iter(data.query(QUERY))
        assert next(first) == next(second)
        # The first query of a process also reads one that tries RDFLib out.
        assert read.count(QUERY) == 1
        read[:] = [QUERY]
        for text in (OF_ALL, QUERY, OF_ALL, "ASK {}", QUERY):
            data.query(text)
        assert [text for text in read if text != FUNCTIONS["ask"]].count(OF_ALL) == 1
        before = len(read)
        data.query(QUERY, initNs={"ex": "urn:other"})
        assert len(read) == before + 1
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


NEW_NODES = {
    "subject": "INSERT DATA { [] <urn:q> 1 }",
    "object": "INSERT DATA { <urn:b> <urn:r> [ <urn:v> 1 ] }",
    "list": "INSERT DATA { <urn:b> <urn:l> (1 2) }",
    "label": "INSERT DATA { _:x <urn:z> 1 }",
    "named graph": "INSERT DATA { GRAPH <urn:g> { [] <urn:q> 1 } }",
}
WITH_A_CALL = """ ; INSERT { GRAPH <urn:g> { <urn:called> <urn:n> 1 } }
    WHERE { <http://e/a> a ?t FILTER(<http://e/of>(<http://e/a>)) }"""


@pytest.mark.needs_original(reason="gives the functions to a graph of RDFLib")
@pytest.mark.parametrize("call", [False, True])
@pytest.mark.parametrize("text", NEW_NODES)
def test_an_update_makes_new_blank_nodes_each_time(text, call):
    # RDFLib makes them while it reads the text, so an update cannot be translated once.
    update = NEW_NODES[text] + WITH_A_CALL * call
    # Without a name, RDFLib inserts only into a graph, not into a dataset with a union.
    kind = Dataset if call or text == "named graph" else Graph
    if call and text != "named graph":
        update = update.replace("DATA {", "DATA { GRAPH <urn:g> {", 1).replace("} ;", "} } ;", 1)
    expected = kind()
    for _ in range(3):
        expected.update(update.removesuffix(WITH_A_CALL))

    def function(data, _):
        graph = _with_function_of(data, kind())
        graph.parse(data=DATA, format="turtle")
        before = len(graph)
        for _ in range(3):
            graph.update(update)
        assert len(graph) - before == len(expected) + call
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


@pytest.mark.parametrize(
    "text",
    [
        "CONSTRUCT { [] <urn:c> [ <urn:d> ?o ] ; <urn:l> (1 2) } WHERE { ?s <http://e/p> ?o }",
        "CONSTRUCT WHERE { [] <http://e/p> ?o }",
        "SELECT (BNODE() AS ?b) (BNODE('x') AS ?c) {}",
        "SELECT (UUID() AS ?u) (STRUUID() AS ?v) {}",
    ],
)
def test_a_query_that_is_translated_once_makes_new_terms_each_time(text):
    def terms(result):
        return {
            term for row in result for term in row if isinstance(term, (BNode, URIRef, Literal))
        }

    def function(data, _):
        found, expected = (
            [terms(data.query(text, use_store_provided=own)) for _ in range(3)]
            for own in (True, False)
        )
        assert len(set.union(*found)) == len(set.union(*expected))
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


def test_a_text_is_read_again_with_another_normalization(monkeypatch):
    text = "SELECT (01 AS ?n) {}"

    def function(data, _):
        found = []
        for normalize in (True, False):
            monkeypatch.setattr(rdflib, "NORMALIZE_LITERALS", normalize)
            found.extend(str(row.n) for row in data.query(text))
        assert found == ["1", "01"]
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


FIRST_IN_THREADS = """
import sys, threading
from rdflib import Graph, Literal
import pyshacl_turbo as turbo
from pyshacl_turbo.graph_abstraction import DataGraph

sys.setswitchinterval(1e-6)
shapes, data = sys.argv[1:]
texts = [
    "PREFIX e: <http://e/> SELECT * { ?s e:p ?o FILTER(?o > 1) }",
    "PREFIX e: <http://e/> ASK { ?s e:graph 5 }",
    "PREFIX e: <http://e/> SELECT ?s (COUNT(*) AS ?n) { ?s e:p ?o } GROUP BY ?s ORDER BY ?n",
    "PREFIX e: <http://e/> INSERT DATA { e:a e:new [ e:v 1 ] }",
]
start, failed = threading.Barrier(8), []

def ask(data, text):
    start.wait()
    try:
        data.impl.update(text) if "INSERT" in text else list(data.query(text))
    except Exception as error:
        failed.append(repr(error))

def function(data, _):
    threads = [threading.Thread(target=ask, args=(data, texts[n % 4])) for n in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return Literal(True)

run = turbo.Validator(
    DataGraph.from_rdflib(Graph().parse(data=data, format="turtle")),
    shacl_graph=Graph().parse(data=shapes, format="turtle"),
    options={"advanced": True},
)
run.shacl_graph.add_shacl_function("http://e/f", function, (False,))
run.run()
print(failed)
"""


@pytest.mark.parametrize("function", ["", ASK], ids=["no function in the shapes", "a function"])
def test_the_first_queries_of_a_process_can_be_in_threads(function):
    # In RDFLib alone, its parser can stay broken for the rest of the process.
    command = [
        sys.executable,
        "-c",
        FIRST_IN_THREADS,
        PREFIXES + CALLS["expression"] + function,
        DATA,
    ]
    with Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
        out, err = process.communicate(timeout=120)
    assert process.returncode == 0, err
    assert out.strip() == "[]"


def test_an_engine_of_the_program_answers_what_calls_none(monkeypatch):
    asked = []

    class Own(SPARQLProcessor):
        def query(self, text, *args, **kwargs):
            asked.append(text)
            return super().query(text, *args, **kwargs)

    class OwnUpdate(SPARQLUpdateProcessor):
        def update(self, text, *args, **kwargs):
            asked.append(text)
            return super().update(text, *args, **kwargs)

    get = plugin.get
    own = {Processor: Own, UpdateProcessor: OwnUpdate}
    change = "INSERT DATA { <http://e/a> <http://e/new> 1 }"

    def function(data, _):
        monkeypatch.setattr(plugin, "get", lambda name, kind: own.get(kind) or get(name, kind))
        # RDFLib alone would not find the function in this one.
        assert list(data.query(QUERY))
        # The query of the function itself calls none.
        assert len(asked) == 1
        asked.clear()
        data.query(OF_ALL)
        data.impl.update(change)
        assert asked == [OF_ALL, change]
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


@pytest.mark.parametrize("call", ["query", "update"])
def test_an_unknown_option_gives_the_error_of_rdflib(call):
    def function(data, _):
        with pytest.raises(TypeError, match="unknown"):
            getattr(data.impl, call)("ASK {}", unknown=1)
        return Literal(True)

    assert _run(function, CALLS["expression"] + ASK)[0]


@pytest.mark.parametrize("error", [KeyError("k"), ValueError("v")])
def test_the_error_names_the_argument_that_failed(error):
    def fails(_):
        raise error

    own = URIRef("http://e/own")
    register_custom_function(own, fails)
    query = "SELECT * { ?s ?p ?o FILTER(<http://e/of>(<http://e/own>(?s))) }"
    try:
        with pytest.raises(turbo.ReportableRuntimeError) as caught:
            _run(_rows(query), CALLS["expression"] + ASK)
    finally:
        unregister_custom_function(own)
    assert "An argument of the function <http://e/of> failed" in str(caught.value)


NOT_KEPT = {
    "RDFLib's cbd": lambda data: data.impl.cbd(URIRef("http://e/a")),
    "skolemize": lambda data: data.impl.skolemize(),
    "pickled": lambda data: pickle.loads(pickle.dumps(data.impl)),
    "aggregate": lambda data: ReadOnlyGraphAggregate([data.impl]),
    "sum": lambda data: data.impl + Graph(),
}


@pytest.mark.parametrize("made", NOT_KEPT)
def test_what_the_documentation_lists_has_no_functions(made):
    """If one of these gets them, the list in docs/compatibility.md must change."""
    found = []

    def function(data, _):
        graph = NOT_KEPT[made](data)
        found.append(
            (len(list(graph.query("SELECT * { ?s a ?t }"))), len(list(graph.query(QUERY))))
        )
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert found[0][0] > 0
    assert found[0][1] == 0


def test_a_graph_that_is_kept_keeps_the_functions():
    kept = []

    def function(data, _):
        kept.append(data)
        return Literal(True)

    _run(function, CALLS["expression"] + ASK)
    assert len(list(kept[0].query(QUERY))) == 1


def test_an_unusable_return_type_is_an_error_only_for_a_call():
    wrong = ASK.replace("sh:ask", "sh:returnType xsd:integer ; sh:ask")
    shapes = CALLS["expression"] + wrong
    assert _run(_rows("SELECT * { ?s ?p ?o }"), shapes)
    with pytest.raises(Exception, match="returnType"):
        _run(_rows(QUERY), shapes)


@pytest.mark.parametrize("make", [Graph, Dataset])
def test_a_query_gives_no_deprecation_warning(make):
    data = make().parse(data=DATA, format="turtle")
    shapes = turbo.ShapesGraph(
        Graph().parse(data=PREFIXES + CALLS["expression"] + ASK, format="turtle")
    )
    shapes.add_shacl_function(F, _rows(QUERY), (False,))
    with warnings.catch_warnings(record=True) as found:
        warnings.simplefilter("always")
        turbo.validate(data, shacl_graph=shapes, advanced=True)
    assert not [w for w in found if "pyshacl_turbo" in w.filename and "Dataset" in str(w.message)]
