"""``focus_nodes`` and ``use_shapes`` are read as pySHACL reads them: as text.

A literal or blank node whose text is an IRI counts as that IRI; any other is an error.
Selecting it as it is would match no target, and then the data silently conforms.
``Shape.validate`` does validate literals and blank nodes, in pySHACL too.
"""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import SH, BNode, Graph, Literal, URIRef
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
"""
DATA = PREFIXES + 'ex:i ex:p "x", _:b .'
SHAPES = (
    PREFIXES
    + """ex:S a sh:NodeShape ; sh:targetNode ex:i, "x", "http://e/i" ;
sh:nodeKind sh:BlankNode ; sh:rule [ a sh:TripleRule ; sh:subject ex:found ;
sh:predicate ex:value ; sh:object sh:this ] ."""
)
KINDS = ["text", "graph", "native-graph", "native-dataset"]
NODES = [
    Literal("http://e/i"),
    Literal("HTTP://e/i"),
    BNode("http://e/i"),
    URIRef("http://e/i"),
    "ex:i",
    URIRef("http://e/absent"),
    Literal("x"),
    Literal("ex:i"),
    Literal(1),
    BNode("b"),
]


def _data(kind):
    if kind == "text":
        return DATA
    graph = {"graph": Graph, "native-graph": NativeGraph, "native-dataset": NativeDataset}[kind]()
    graph.parse(data=DATA, format="turtle")
    return graph


def _outcome(call):
    try:
        return call()
    except TypeError as error:
        return str(error)


def _validate(engine, data, **options):
    conforms, report, _ = engine.validate(data, shacl_graph=SHAPES, **options)
    return conforms, sorted(map(str, report.objects(None, SH.focusNode)))


def _rules(engine, data, **options):
    result = engine.shacl_rules(data, shacl_graph=SHAPES, **options)
    return sorted(str(o) for o in result.objects(URIRef("http://e/found"), None))


@pytest.mark.parametrize("operation", [_validate, _rules])
@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("shapes", [None, ["http://e/S"]])
@pytest.mark.parametrize("node", NODES, ids=repr)
@pytest.mark.parametrize("kind", KINDS)
def test_focus_nodes_are_read_as_pyshacl_reads_them(kind, node, shapes, inference, operation):
    options = {"focus_nodes": [node], "use_shapes": shapes, "inference": inference}
    expected = _outcome(lambda: operation(pyshacl, DATA, **options))
    assert _outcome(lambda: operation(turbo, _data(kind), **options)) == expected


@pytest.mark.parametrize(
    "shape", [Literal("http://e/S"), BNode("http://e/S"), BNode("S")], ids=repr
)
@pytest.mark.parametrize("kind", KINDS)
def test_shapes_are_read_as_pyshacl_reads_them(kind, shape):
    expected = _outcome(lambda: _validate(pyshacl, DATA, use_shapes=[shape]))
    assert _outcome(lambda: _validate(turbo, _data(kind), use_shapes=[shape])) == expected


@pytest.mark.parametrize("node", [Literal("x"), Literal("http://e/i"), BNode("b")], ids=repr)
@pytest.mark.parametrize("kind", ["graph", "native-graph", "native-dataset"])
def test_a_shape_validates_literals_and_blank_nodes(kind, node):
    shapes = turbo.ShapesGraph(Graph().parse(data=SHAPES, format="turtle"))
    shape = next(iter(shapes.shapes))
    executor = turbo.Validator(DataGraph.from_rdflib(_data(kind)), shacl_graph=shapes.graph)
    conforms, results = shape.validate(executor.make_executor(), _data(kind), focus=node)
    assert conforms is isinstance(node, BNode)
    focus = [o[1] for _, _, triples in results for _, p, o in triples if p == SH.focusNode]
    assert focus == ([] if conforms else [node])
