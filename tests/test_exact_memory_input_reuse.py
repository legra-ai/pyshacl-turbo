"""validate() reuses an unchanged exact RDFLib graph's native copy (rdflib-turbo ADR 0091)."""

import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import RDF

SHAPES = """
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
<urn:S> sh:targetClass <urn:C> ;
    sh:property [ sh:path <urn:p> ; sh:datatype xsd:integer ; sh:maxCount 1 ] .
"""


class Subclass(Graph):
    pass


@pytest.mark.needs_original(reason="looks at the cache for shapes in an RDFLib graph")
def test_repeated_validation_observes_every_change_and_release_drops_the_copy():
    shapes = Graph().parse(data=SHAPES, format="turtle")
    graph = Graph()
    graph.add((URIRef("urn:f"), RDF.type, URIRef("urn:C")))
    graph.add((URIRef("urn:f"), URIRef("urn:p"), Literal(1)))
    assert turbo.validate(graph, shacl_graph=shapes)[0]
    assert turbo.validate(graph, shacl_graph=shapes)[0]
    graph.add((URIRef("urn:f"), URIRef("urn:p"), Literal(2)))
    assert not turbo.validate(graph, shacl_graph=shapes)[0]
    graph.remove((URIRef("urn:f"), URIRef("urn:p"), Literal(2)))
    assert turbo.validate(graph, shacl_graph=shapes)[0]
    assert turbo.release(graph) is True
    assert turbo.release(graph) is False
    assert turbo.release(Subclass()) is False
