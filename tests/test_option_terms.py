"""``focus_nodes`` and ``use_shapes`` are read as pySHACL reads them: as text.

A literal or blank node whose text is an IRI counts as that IRI; any other is an error.
Selecting it as it is would match no target, and then the data silently conforms.
``Shape.validate`` does validate literals and blank nodes, in pySHACL too.
"""

import importlib

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo.errors import ShapeLoadError
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import RDF, SH, XSD, BNode, Graph, Literal, URIRef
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


def _shape_result(engine, node, kind, focus, *, shapes=SHAPES, change=None):
    """What a Shape of this engine says about one focus node."""
    graph = engine.ShapesGraph(Graph().parse(data=shapes, format="turtle"))
    list(graph.shapes)
    if change is not None:
        change(graph.graph)
    data = _data(kind)
    wrapper = importlib.import_module(f"{engine.__name__}.graph_abstraction").DataGraph
    executor = engine.Validator(wrapper.from_rdflib(data), shacl_graph=graph.graph).make_executor()
    shape = importlib.import_module(f"{engine.__name__}.shape").Shape(graph, node)
    conforms, results = shape.validate(executor, data, focus=focus)
    return conforms, len(results)


UNKNOWN = [
    URIRef("http://e/Gone"),
    BNode("gone"),
    BNode("http://e/S"),
    Literal("gone"),
    Literal("http://e/S"),
]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("focus", [None, [], Literal("x"), URIRef("http://e/i")], ids=repr)
@pytest.mark.parametrize("node", UNKNOWN, ids=repr)
def test_a_shape_that_does_not_exist_is_an_error(node, focus):
    # pySHACL validates against no constraints, so that everything conforms.
    assert _shape_result(pyshacl, node, "graph", focus) == (True, 0)
    if focus == []:
        assert _shape_result(turbo, node, "graph", focus) == (True, 0)
        return
    with pytest.raises((ShapeLoadError, ValueError), match=r"does not exist|Unknown shape"):
        _shape_result(turbo, node, "graph", focus)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_an_undeclared_shape_does_not_seem_to_conform():
    node = URIRef("http://e/Bare")
    shapes = (
        SHAPES
        + "\n<http://e/Bare> <http://www.w3.org/ns/shacl#nodeKind> <http://www.w3.org/ns/shacl#IRI> ."
    )
    assert _shape_result(pyshacl, node, "graph", Literal("x"), shapes=shapes) == (False, 1)
    with pytest.raises(ShapeLoadError, match="http://e/Bare"):
        _shape_result(turbo, node, "graph", Literal("x"), shapes=shapes)


def test_the_shapes_graph_of_the_moment_decides_which_shapes_exist():
    added, removed = URIRef("http://e/Added"), URIRef("http://e/S")

    def add(graph):
        graph.add((added, RDF.type, SH.NodeShape))
        graph.add((added, SH.nodeKind, SH.IRI))

    for engine in (pyshacl, turbo):
        assert _shape_result(engine, added, "graph", Literal("x"), change=add) == (False, 1)
    with pytest.raises(ShapeLoadError):
        _shape_result(
            turbo, removed, "graph", Literal("x"), change=lambda g: g.remove((removed, None, None))
        )


@pytest.mark.parametrize("focus", [Literal("x"), Literal("x", datatype=XSD.string)], ids=repr)
@pytest.mark.parametrize("value", [Literal("x"), Literal("x", datatype=XSD.string)], ids=repr)
@pytest.mark.parametrize("target", ["sh:targetNode ex:none", "sh:targetObjectsOf ex:p"])
@pytest.mark.parametrize("make", [Graph, NativeGraph, NativeDataset], ids=lambda c: c.__module__)
def test_a_string_with_its_datatype_is_validated_as_pyshacl_does(make, target, value, focus):
    """RDFLib keeps "x" and "x"^^xsd:string apart, but targets don't limit a given focus node."""
    shapes = f"""@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
        ex:S a sh:NodeShape ; {target} ; sh:nodeKind sh:IRI ;
            sh:property [ sh:path [ sh:inversePath ex:p ] ; sh:minCount 1 ] ."""

    def outcome(engine, data):
        data.add((URIRef("http://e/a"), URIRef("http://e/p"), value))
        graph = engine.ShapesGraph(Graph().parse(data=shapes, format="turtle"))
        wrapper = importlib.import_module(f"{engine.__name__}.graph_abstraction").DataGraph
        executor = engine.Validator(wrapper.from_rdflib(data), shacl_graph=graph.graph)
        shape = next(s for s in graph.shapes if s.node == URIRef("http://e/S"))
        conforms, results = shape.validate(executor.make_executor(), data, focus=focus)
        return conforms, len(results)

    assert outcome(turbo, make()) == outcome(pyshacl, Graph())
