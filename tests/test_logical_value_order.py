"""Repeated logical parameters are reported in pySHACL's RDFLib insertion order."""

from itertools import permutations

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Dataset, Graph, Literal, URIRef
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, SH
from rdflib.term import BNode

EX = "http://ex/"
SHAPE = URIRef(EX + "S")
FOCUS = URIRef(EX + "a")
NAMES = ("b", "c", "a")
ORDERS = tuple(permutations(NAMES))
PARAMETERS = (SH["not"], SH["and"], SH["or"], SH.xone)


def programmatic(parameter, order, graph_type=Graph):
    """Shapes added triple by triple, so insertion order is the only order."""
    graph = graph_type()
    kind = SH.IRI if parameter == SH["not"] else SH.Literal
    for name in NAMES:
        graph.add((URIRef(EX + name), SH.nodeKind, kind))
    graph.add((SHAPE, RDF.type, SH.NodeShape))
    graph.add((SHAPE, SH.targetNode, FOCUS))
    for name in order:
        value = URIRef(EX + name)
        if parameter != SH["not"]:
            value = Collection(graph, BNode(), [value, value]).uri
        graph.add((SHAPE, parameter, value))
    return graph


def document(parameter, order):
    values = " , ".join(
        f"<{EX}{name}>" if parameter == SH["not"] else f"( <{EX}{name}> <{EX}{name}> )"
        for name in order
    )
    kind = SH.IRI if parameter == SH["not"] else SH.Literal
    members = " ".join(f"<{EX}{name}> <{SH.nodeKind}> <{kind}> ." for name in NAMES)
    return (
        f"{members} <{SHAPE}> a <{SH.NodeShape}> ; <{SH.targetNode}> <{FOCUS}> ;"
        f" <{parameter}> {values} ."
    )


def messages(engine, shapes, **options):
    data = Graph()
    data.add((FOCUS, URIRef(EX + "p"), Literal(1)))
    conforms, _, text = engine.validate(data, shacl_graph=shapes, **options)
    assert conforms is False
    return sorted(line for line in text.splitlines() if "Message:" in line)


@pytest.mark.parametrize("parameter", PARAMETERS)
@pytest.mark.parametrize("graph_type", (Graph, Dataset))
def test_programmatic_order_matches_reference_even_after_a_cached_compile(parameter, graph_type):
    seen = set()
    for order in ORDERS:
        expected = messages(pyshacl, programmatic(parameter, order, graph_type))
        assert messages(turbo, programmatic(parameter, order, graph_type)) == expected
        seen.add(tuple(expected))
    assert len(seen) == len(ORDERS)


@pytest.mark.parametrize("parameter", PARAMETERS)
def test_document_order_matches_reference(parameter):
    for order in ORDERS:
        text = document(parameter, order)
        expected = messages(pyshacl, text, shacl_graph_format="turtle")
        assert messages(turbo, text, shacl_graph_format="turtle") == expected


def test_shapes_with_owl_imports_keep_the_reference_order(tmp_path):
    imported = tmp_path / "imported.ttl"
    imported.write_text("<http://ex/other> a <http://ex/Other> .")
    for order in ORDERS:
        text = document(SH["or"], order) + (
            f" <http://ex/> a <{OWL.Ontology}> ; <{OWL.imports}> <{imported.as_uri()}> ."
        )
        options = {"shacl_graph_format": "turtle", "do_owl_imports": True}
        assert messages(turbo, text, **options) == messages(pyshacl, text, **options)
