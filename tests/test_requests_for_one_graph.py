"""What a function in Python gets if it asks for one graph: pySHACL's answer or an error."""

import warnings
from contextlib import suppress

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.shapes_graph import ShapesGraph
from rdflib import BNode, ConjunctiveGraph, Dataset, Graph, Literal, Namespace, URIRef

pytestmark = [
    pytest.mark.needs_original(reason="compares with pySHACL itself"),
    # RDFLib's own warning about ConjunctiveGraph and default_context.
    pytest.mark.filterwarnings("ignore::DeprecationWarning"),
]

EX = Namespace("http://e/")
DEFAULT = URIRef("urn:x-rdflib:default")
SHAPES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
  ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:expression [ ex:f ( sh:this ) ] ."""
RULE = """ex:S sh:rule [ a sh:TripleRule ; sh:order -1 ;
  sh:subject sh:this ; sh:predicate ex:p ; sh:object 9 ] ."""
ONTOLOGY = "<http://e/C> a <http://www.w3.org/2002/07/owl#Class> ."
VALUES = "SELECT ?v %s { ?s <http://e/p> ?v }"
FILLS = ["default", "empty", "filled", "named only"]


def _values(graph):
    return sorted(value.toPython() for value in graph.objects(None, EX.p))


def _rows(result):
    return sorted(row[0].toPython() for row in result)


def _all(graphs):
    # pySHACL lists a graph that is no dataset twice, and RDFLib a default graph without use.
    return sorted({tuple(_values(graph)) for graph in graphs} - {()})


def _updated(data, update):
    data.impl.update(update)
    return _values(data)


# With the name of a graph.
NAMED = {
    "graph": lambda data, name: _values(data.graph(name)),
    "get_context": lambda data, name: _values(data.get_context(name)),
    "quads": lambda data, name: _rows((q[2],) for q in data.quads((None, EX.p, None, name))),
    "FROM": lambda data, name: _rows(data.query(VALUES % f"FROM <{name}>")),
    "FROM NAMED": lambda data, name: _rows(data.query(VALUES % f"FROM NAMED <{name}>")),
    "GRAPH": lambda data, name: _rows(
        data.query(f"SELECT ?v {{ GRAPH <{name}> {{ ?s <http://e/p> ?v }} }}")
    ),
    "WITH": lambda data, name: _updated(
        data, f"WITH <{name}> INSERT {{ <http://e/z> <http://e/p> 8 }} WHERE {{ ?s ?p ?o }}"
    ),
    "CLEAR GRAPH": lambda data, name: _updated(data, f"CLEAR GRAPH <{name}>"),
    "INSERT DATA": lambda data, name: _updated(
        data, f"INSERT DATA {{ GRAPH <{name}> {{ <http://e/z> <http://e/p> 8 }} }}"
    ),
}
# Without one.
OTHER = {
    "a new graph": lambda data: _values(data.graph()),
    "GRAPH ?g": lambda data: _rows(data.query("SELECT ?v { GRAPH ?g { ?s <http://e/p> ?v } }")),
    "graphs": lambda data: _all(data.graphs()),
    "contexts": lambda data: _all(data.contexts()),
    "default_graph": lambda data: _values(data.default_graph),
}
REQUESTS = {
    **{
        (kind, name): lambda data, ask=ask, name=name: ask(data, name)
        for kind, ask in NAMED.items()
        for name in (EX.ng, EX.none, DEFAULT)
    },
    **{(kind, None): ask for kind, ask in OTHER.items()},
}
# What asks for the default graph by its own name, or lists the graphs.
OWN = [(kind, DEFAULT) for kind in ("graph", "get_context", "quads", "FROM")]
OWN += [("default_graph", None)]
LISTS = [("graphs", None), ("contexts", None)]


def _dataset(fill, data=None):
    data = Dataset() if data is None else data
    default = data.default_context if type(data) is ConjunctiveGraph else data
    if fill != "named only":
        default.add((EX.a, EX.p, Literal(5)))
    if fill == "empty" and isinstance(data, Dataset):
        data.graph(EX.ng)
    if fill in ("filled", "named only"):
        data.get_context(EX.ng).add((EX.b, EX.p, Literal(6)))
    return data


def _text(fill):
    default = "" if fill == "named only" else "ex:a ex:p 5 ."
    named = "ex:b ex:p 6 ." if fill in ("filled", "named only") else ""
    graph = "" if fill == "default" else f"ex:ng {{ {named} }}"
    return f"@prefix ex: <http://e/> . {{ {default} }} {graph}"


def _outcome(module, data, request, *, shapes=SHAPES, **options):
    """What a function gets, or the text of its error."""
    seen = []

    def function(graph, node):
        try:
            seen.append(REQUESTS[request](graph))
        except Exception as error:  # noqa: BLE001 - each error is compared
            seen.append(f"{type(error).__name__}: {error}")
        return Literal(True)

    def add(graph):
        graph.add_shacl_function("http://e/f", function, (False,))
        return graph

    if isinstance(data, (str, list)):
        options["data_graph_format"] = "trig"
    graph = Graph().parse(data=shapes, format="turtle")
    with warnings.catch_warnings(), pytest.MonkeyPatch.context() as patch:
        warnings.simplefilter("ignore")
        if module is turbo:
            graph = add(turbo.ShapesGraph(graph))
        else:
            # pySHACL takes no ShapesGraph.
            patch.setattr(
                "pyshacl.validator.ShapesGraph", lambda *a, **k: add(ShapesGraph(*a, **k))
            )
        # What a function reads after inference can be refused for another reason.
        with suppress(NotImplementedError):
            module.validate(data, shacl_graph=graph, advanced=True, **options)
    return seen[0]


def _refused(answer):
    return isinstance(answer, str) and answer.startswith(
        ("ReportableRuntimeError: A function in Python asked", "Exception: You performed a query")
    )


def _check(make, fill, request, answers, **options):
    ours = _outcome(turbo, make(fill), request, **options)
    if answers:
        assert ours == _outcome(pyshacl, make(fill), request, **options)
    else:
        assert _refused(ours), ours


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("union", [False, True])
def test_only_the_default_graph_of_a_dataset_has_an_answer(union, inplace, fill, request_):
    def make(fill):
        return _dataset(fill, Dataset(default_union=union))

    answers = (request_ in OWN and fill in ("default", "empty")) or (
        request_ in LISTS and fill == "default"
    )
    _check(make, fill, request_, answers, inplace=inplace)


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("several", [False, True])
def test_a_document_is_a_dataset(several, fill, request_):
    def make(fill):
        return [_text(fill), _text("default")] if several else _text(fill)

    # RDFLib keeps no graph that is empty in a text.
    alone = fill in ("default", "empty")
    _check(make, fill, request_, alone and request_ in [*OWN, *LISTS])


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_conjunctive_graph_is_one_graph(inference, fill, request_):
    def make(fill):
        return _dataset(fill, ConjunctiveGraph())

    _check(make, fill, request_, True, inference=inference)


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
def test_a_conjunctive_graph_that_is_changed_itself_keeps_its_graphs(fill, request_):
    def make(fill):
        return _dataset(fill, ConjunctiveGraph())

    answers = request_[0] in ("graph", "get_context", "a new graph", "default_graph")
    if request_ in LISTS:
        # This class keeps no empty graph.
        answers = fill in ("default", "empty")
    _check(make, fill, request_, answers, inplace=True)


@pytest.mark.parametrize("request_", [*OWN, *LISTS], ids=str)
@pytest.mark.parametrize("make", [_dataset, _text, lambda fill: [_text(fill)] * 2])
@pytest.mark.parametrize("options", [{"inference": "rdfs"}, {"ont_graph": True}], ids=str)
def test_what_is_in_a_graph_of_its_own_in_pyshacl_is_not_the_default_graph(options, make, request_):
    if "ont_graph" in options:
        options = {"ont_graph": Graph().parse(data=ONTOLOGY, format="turtle")}
    _check(make, "default", request_, False, **options)


@pytest.mark.parametrize("request_", [*OWN, *LISTS], ids=str)
def test_what_a_rule_adds_is_in_the_default_graph(request_):
    seen = _outcome(turbo, _dataset("default"), request_, shapes=SHAPES + RULE)
    assert seen == _outcome(pyshacl, _dataset("default"), request_, shapes=SHAPES + RULE)
    assert "9" in str(seen)


@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("copied", [False, True])
def test_an_update_without_a_graph_reads_all_graphs(copied, inference, fill, monkeypatch):
    def update(data):
        data = data.clone() if copied else data
        data.update(
            "INSERT { <http://e/z> <http://e/p> ?w } WHERE { ?s <http://e/p> ?v BIND(?v + 10 AS ?w) }"
        )
        return _values(data)

    monkeypatch.setitem(REQUESTS, "update", update)
    _check(_dataset, fill, "update", True, inference=inference)


def test_the_name_of_a_graph_in_other_forms():
    """A graph from the list, its name, and the name as text."""
    seen = []

    def function(data, node):
        (listed,) = data.contexts()
        for name in (listed, listed.identifier, str(DEFAULT)):
            seen.append(_values(data.graph(name)))
            seen.append(_rows((q[2],) for q in data.quads((None, EX.p, None, name))))
        seen.append(_values(data.default_context))
        data.default_context = Graph()
        return Literal(True)

    graph = turbo.ShapesGraph(Graph().parse(data=SHAPES, format="turtle"))
    graph.add_shacl_function("http://e/f", function, (False,))
    turbo.validate(_dataset("default"), shacl_graph=graph, advanced=True)
    assert seen == [[5]] * 7


def test_another_graph_can_be_the_default_one():
    def make(_):
        data = Dataset()
        data.default_graph = data.graph(EX.own)
        data.default_graph.add((EX.a, EX.p, Literal(5)))
        return data

    for request in REQUESTS:
        _check(make, None, request, request in [("default_graph", None), *LISTS])


def test_one_graph_of_a_graph_without_names():
    def make(_):
        data = Graph(identifier=BNode())
        data.add((EX.a, EX.p, Literal(5)))
        return data

    for request in REQUESTS:
        _check(make, None, request, True)
