"""`Shape.focus_nodes_sparql()` finds what `Shape.focus_nodes()` finds, for each kind of target."""

import pytest
from pyshacl_turbo import ShapesGraph
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import Graph, URIRef

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
DATA = """ex:a a ex:C ; ex:p ex:b . ex:d a ex:D ; ex:q "UNDEF" . ex:D rdfs:subClassOf ex:C .
ex:e a ex:E ; ex:q ex:f . ex:undefined a "UNDEF" .
ex:i a ex:S ."""
TARGETS = {
    "a class": ("sh:targetClass ex:C", "ad"),
    "two classes": ("sh:targetClass ex:C, ex:E", "ade"),
    "an implicit class": ("a rdfs:Class", "i"),
    "subjects": ("sh:targetSubjectsOf ex:p", "a"),
    "objects": ("sh:targetObjectsOf ex:p", "b"),
    "a node": ("sh:targetNode ex:z", "z"),
    "a class and objects": ("sh:targetClass ex:E ; sh:targetObjectsOf ex:p", "eb"),
    "nothing found": ("sh:targetClass ex:None", ""),
}


@pytest.mark.parametrize("name", TARGETS)
def test_the_query_finds_the_same_focus_nodes(name):
    target, expected = TARGETS[name]
    shapes = Graph().parse(data=f"{PREFIXES}ex:S a sh:NodeShape ; {target} .", format="turtle")
    data = DataGraph.from_rdflib(Graph().parse(data=PREFIXES + DATA, format="turtle"))
    (shape,) = ShapesGraph(shapes).shapes
    nodes = {URIRef("http://e/" + letter) for letter in expected}
    assert set(shape.focus_nodes(data)) == nodes
    assert set(shape.focus_nodes_sparql(data)) == nodes
