"""A function in Python gets a dataset as one graph, so it can't ask for one of its graphs."""

import warnings

import pyoxigraph
import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import ConjunctiveGraph, Dataset, Graph, Literal, Namespace
from rdflib.graph import DATASET_DEFAULT_GRAPH_ID
from rdflib.plugins.sparql import prepareQuery

EX = Namespace("http://e/")
PREFIXES = "@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> . "
NAMED = PREFIXES + "ex:ng { ex:a a ex:C ; ex:p 5 } ex:ng2 { ex:b ex:p 6 . ex:c ex:p 7 }"
DEFAULT = PREFIXES + "{ ex:a a ex:C ; ex:p 5 . ex:b ex:p 6 . ex:c ex:p 7 }"
SHAPES = (
    PREFIXES + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:expression [ ex:f ( sh:this ) ] ."
)
RULES = (
    PREFIXES
    + """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
  sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] ."""
)


def _store(text):
    store = pyoxigraph.Store()
    store.load(text.encode(), format=pyoxigraph.RdfFormat.TRIG)
    return store


KINDS = {
    "dataset": lambda text: Dataset(default_union=True).parse(data=text, format="trig"),
    "native": lambda text: rdflib_turbo.Dataset(default_union=True).parse(data=text, format="trig"),
    "pyoxigraph": _store,
    "text": lambda text: text,
}
VALUES = "SELECT ?v %s { ?s <http://e/p> ?v }"
IN_GRAPH = "SELECT ?v { GRAPH <http://e/ng> { ?s <http://e/p> ?v } }"
ASKED = {
    "FROM": lambda data: data.query(VALUES % "FROM <http://e/ng>"),
    "from": lambda data: data.query(VALUES % "from <http://e/ng>"),
    "FROM NAMED": lambda data: data.query(VALUES % "FROM NAMED <http://e/ng>"),
    "GRAPH": lambda data: data.query(IN_GRAPH),
    "a variable": lambda data: data.query("SELECT * { GRAPH ?g { ?s ?p ?o } }"),
    "in a filter": lambda data: data.query(f"ASK {{ ?s ?p ?o FILTER EXISTS {IN_GRAPH[10:]} }}"),
    "in a select": lambda data: data.query(f"SELECT * {{ {{ {IN_GRAPH} }} }}"),
    "escaped": lambda data: data.query(IN_GRAPH.replace("GRAPH", r"GR\u0041PH")),
    "prepared": lambda data: data.query(prepareQuery(IN_GRAPH)),
    "not by the store": lambda data: data.query(
        "SELECT * FROM <http://e/ng> { ?s ?p ?o }", use_store_provided=False
    ),
    "with a prefix": lambda data: data.query(
        "SELECT * FROM e:ng { ?s ?p ?o }", initNs={"e": EX}, use_store_provided=False
    ),
    "of the graph": lambda data: data.impl.query(IN_GRAPH),
    "of a clone": lambda data: data.clone().query(IN_GRAPH),
    "graph": lambda data: data.graph(EX.ng),
    "a new graph": lambda data: data.graph(),
    "get_context": lambda data: data.get_context(EX.ng),
    "quads": lambda data: list(data.quads((None, EX.p, None, EX.ng))),
    "graphs": lambda data: list(data.graphs()),
    "contexts": lambda data: list(data.contexts()),
}
WORKS = {
    "query": lambda data: data.query(VALUES % ""),
    "words": lambda data: data.query(
        "SELECT ?v { ?s <http://e/p> ?v FILTER(?s != <http://e/from/graph>) } # FROM"
    ),
    "prepared": lambda data: data.query(prepareQuery(VALUES % "")),
    "values": lambda data: data.query(
        "SELECT ?v { VALUES ?g { 'graph' } ?s <http://e/p> ?v FILTER EXISTS { ?s ?p ?v } }"
    ),
    "objects": lambda data: [(o,) for o in data.objects(None, EX.p)],
    "triples": lambda data: [t[2:] for t in data.triples((None, EX.p, None))],
    "quads": lambda data: [q[2:3] for q in data.quads((None, EX.p, None, None))],
    "three terms": lambda data: [q[2:3] for q in data.quads((None, EX.p, None))],
}


def _validate(data, function, shapes=SHAPES, **options):
    graph = turbo.ShapesGraph(Graph().parse(data=shapes, format="turtle"))
    graph.add_shacl_function("http://e/f", function, (False,))
    run = turbo.shacl_rules if shapes is RULES else turbo.validate
    if isinstance(data, str):
        options["data_graph_format"] = "trig"
    return run(data, shacl_graph=graph, advanced=True, **options)


@pytest.mark.parametrize("asked", ASKED)
@pytest.mark.parametrize("kind", KINDS)
def test_one_graph_of_a_dataset_is_an_error(kind, asked):
    def function(data, node):
        return Literal(bool(ASKED[asked](data)))

    for shapes in (SHAPES, RULES):
        with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
            _validate(KINDS[kind](NAMED), function, shapes)


@pytest.mark.parametrize("works", WORKS)
@pytest.mark.parametrize("text", [NAMED, DEFAULT], ids=["named", "default"])
@pytest.mark.parametrize("kind", KINDS)
def test_all_graphs_together_can_be_read(kind, text, works):
    seen = []

    def function(data, node):
        seen.extend(row[0].value for row in WORKS[works](data))
        return Literal(True)

    assert _validate(KINDS[kind](text), function)[0]
    assert sorted(seen) == [5, 6, 7]


def _of(asked, name):
    """Whether one graph has the value that ex:a has. Each has a request for one graph."""
    found = {
        "FROM": lambda data: data.query(f"SELECT * FROM <{name}> {{ <http://e/a> ?p 5 }}"),
        "graph": lambda data: data.graph(name).triples((EX.a, EX.p, None)),
        "get_context": lambda data: data.get_context(name).triples((EX.a, EX.p, None)),
        "quads": lambda data: data.quads((EX.a, EX.p, None, name)),
    }[asked]
    return lambda data, node: Literal(any(True for _ in found(data)))


OF = ["FROM", "graph", "get_context", "quads"]


@pytest.mark.parametrize("asked", OF)
@pytest.mark.parametrize("kind", KINDS)
def test_a_named_graph_without_statements_is_an_error(kind, asked):
    """The answer of the default graph would let data conform that does not."""
    data = KINDS[kind](DEFAULT)
    with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
        _validate(data, _of(asked, EX.approved))
    if isinstance(data, Dataset):
        data.graph(EX.approved)
        with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
            _validate(data, _of(asked, EX.approved))


@pytest.mark.parametrize("asked", OF)
@pytest.mark.parametrize("kind", KINDS)
def test_the_default_graph_has_an_answer_by_its_own_name(kind, asked):
    function = _of(asked, DATASET_DEFAULT_GRAPH_ID)
    assert _validate(KINDS[kind](DEFAULT), function)[0]
    with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
        _validate(KINDS[kind](NAMED), function)


@pytest.mark.parametrize("asked", ["graphs", "contexts"])
@pytest.mark.parametrize("kind", KINDS)
def test_the_default_graph_is_the_only_one_in_a_list(kind, asked):
    lengths = []

    def function(data, node):
        lengths.extend(map(len, ASKED[asked](data)))
        return Literal(True)

    assert _validate(KINDS[kind](DEFAULT), function)[0]
    assert lengths == [4]


@pytest.mark.parametrize("asked", ["default_graph", "default_context"])
@pytest.mark.parametrize("kind", KINDS)
def test_the_default_graph_itself(kind, asked):
    lengths = []

    def function(data, node):
        lengths.append(len(getattr(data, asked)))
        return Literal(True)

    assert _validate(KINDS[kind](DEFAULT), function)[0]
    assert lengths == [4]
    with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
        _validate(KINDS[kind](NAMED), function)


@pytest.mark.parametrize("asked", ["graph", "a new graph", "get_context", "graphs", "contexts"])
def test_a_graph_without_names_gives_all_its_statements(asked):
    data = Graph().parse(data=DEFAULT.replace("{", "").replace("}", "."), format="turtle")
    assert _validate(data, lambda data, node: Literal(bool(ASKED[asked](data))))[0]


def _conjunctive(text):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        return ConjunctiveGraph().parse(data=text, format="trig")


@pytest.mark.parametrize("asked", OF)
@pytest.mark.parametrize("text", [NAMED, DEFAULT], ids=["named", "default"])
@pytest.mark.parametrize("run", ["validate", "rules", "Validator", "RuleExpandRunner"])
def test_a_conjunctive_graph_is_one_graph_with_each_name(run, text, asked):
    """pySHACL copies it into a graph without names."""
    seen = []

    def function(data, node):
        seen.append(_of(asked, EX.none)(data, node))
        return Literal(True)

    data = _conjunctive(text)
    if run in ("validate", "rules"):
        _validate(data, function, SHAPES if run == "validate" else RULES)
    else:
        runner = turbo.Validator if run == "Validator" else RuleExpandRunner
        shapes = Graph().parse(data=SHAPES if run == "Validator" else RULES, format="turtle")
        started = runner(
            DataGraph.from_rdflib(data), shacl_graph=shapes, options={"advanced": True}
        )
        started.shacl_graph.add_shacl_function("http://e/f", function, (False,))
        started.run()
    assert seen == [Literal(True)]


@pytest.mark.parametrize("asked", OF)
@pytest.mark.parametrize("rules", [False, True])
def test_shapes_that_are_compiled_before_know_the_graphs_of_a_text(rules, asked):
    graph = turbo.ShapesGraph(Graph().parse(data=RULES if rules else SHAPES, format="turtle"))
    seen = []

    def function(data, node):
        seen.append(_of(asked, names.pop())(data, node))
        return seen[-1]

    graph.add_shacl_function("http://e/f", function, (False,))
    shapes = turbo.compile_shapes(graph, advanced=True)
    run = shapes.shacl_rules if rules else shapes.validate
    names = [DATASET_DEFAULT_GRAPH_ID]
    run(DEFAULT, data_graph_format="trig")
    assert seen == [Literal(True)]
    names = [EX.approved]
    with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset in the function"):
        run(DEFAULT, data_graph_format="trig")


@pytest.mark.parametrize("asked", ["graph", "a new graph", "get_context"])
def test_nothing_changes_outside_a_function(asked):
    data = Graph().parse(data=DEFAULT.replace("{", "").replace("}", "."), format="turtle")
    assert len(ASKED[asked](DataGraph.from_rdflib(data))) == len(data)
    named = DataGraph.from_rdflib(KINDS["dataset"](NAMED))
    assert len(ASKED[asked](named)) == (0 if asked == "a new graph" else 2)


@pytest.mark.parametrize("runner", [turbo.Validator, RuleExpandRunner])
def test_ones_own_dataset_can_be_read(runner):
    own, seen = KINDS["dataset"](NAMED), []

    def function(data, node):
        seen.append([row[0].value for row in own.query(IN_GRAPH)])
        seen.append([value.value for value in own.graph(EX.ng).objects(None, EX.p)])
        return Literal(True)

    text = SHAPES if runner is turbo.Validator else RULES
    shapes = Graph().parse(data=text, format="turtle")
    options = {"advanced": True}
    run = runner(DataGraph.from_rdflib(own), shacl_graph=shapes, options=options)
    run.shacl_graph.add_shacl_function("http://e/f", function, (False,))
    run.run()
    assert seen == [[5], [5]]


@pytest.mark.parametrize("data", [_conjunctive(NAMED), KINDS["dataset"](DEFAULT)], ids=type)
def test_a_function_of_the_shapes_that_names_the_only_graph(data):
    shapes = (
        SHAPES
        + """ex:of a sh:SPARQLFunction ; sh:parameter [ sh:path ex:x ] ;
        sh:ask "ASK FROM <urn:x-rdflib:default> { $x ?p ?o }" ."""
    )

    def function(data, node):
        return Literal(bool(list(data.query("SELECT * { ?s a ?t FILTER(<http://e/of>(?s)) }"))))

    assert _validate(data, function, shapes)[0]


def test_a_function_of_the_shapes_that_names_a_graph():
    shapes = (
        SHAPES
        + """ex:of a sh:SPARQLFunction ; sh:parameter [ sh:path ex:x ] ;
        sh:ask "ASK { GRAPH ?g { $x ?p ?o } }" ."""
    )

    def function(data, node):
        return Literal(bool(list(data.query("SELECT * { ?s a ?t FILTER(<http://e/of>(?s)) }"))))

    with pytest.raises(turbo.ReportableRuntimeError, match="one graph of a dataset"):
        _validate(KINDS["dataset"](NAMED), function, shapes)


def test_an_update_that_names_a_graph_is_an_error():
    seen = []

    def function(data, node):
        before = set(data.impl)
        with pytest.raises(Exception, match="an update that names a graph"):
            data.impl.update("INSERT DATA { GRAPH <http://e/ng> { <http://e/a> <http://e/q> 1 } }")
        seen.append(set(data.impl) == before)
        return Literal(True)

    _validate(KINDS["dataset"](NAMED), function)
    assert seen == [True]


@pytest.mark.parametrize("asked", ["not by the store", "with a prefix"])
def test_a_query_that_the_store_does_not_answer_is_an_error_after_inference(asked):
    seen = []

    def function(data, node):
        with pytest.raises(turbo.ReportableRuntimeError, match="your own dataset"):
            ASKED[asked](data)
        rows = data.query(VALUES % "", use_store_provided=False)
        seen.extend(row[0].value for row in rows)
        return Literal(True)

    _validate(KINDS["dataset"](NAMED), function, inference="rdfs")
    assert sorted(seen) == [5, 6, 7]


def test_a_wrong_query_gives_the_error_of_rdflib():
    seen = []

    def function(data, node):
        with pytest.raises(Exception, match="Expected") as caught:
            data.query("SELECT * FROM {")
        seen.append(type(caught.value).__name__)
        return Literal(True)

    _validate(KINDS["dataset"](NAMED), function)
    assert seen == ["ParseException"]
