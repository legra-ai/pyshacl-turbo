"""Statements about literals that inference adds do not stay in the caller's own data."""

import pytest
import rdflib_turbo
from pyshacl_turbo._inferred import LiteralSubjects
from rdflib import RDF, RDFS, XSD, BNode, Literal, URIRef
from rdflib_turbo import DirectionalLiteral

LITERALS = [
    Literal(""),
    Literal('a "quote", a \\ and\na line \u00e9 \U0001f600 }},{'),
    Literal("5", datatype=XSD.integer),
    Literal("05", datatype=XSD.integer, normalize=False),
    Literal("chat", lang="fr"),
    DirectionalLiteral("chat", "fr", "ltr"),
    Literal("x", datatype=URIRef("http://e/own")),
]
NAMES = [None, URIRef("http://e/g"), BNode("g")]
KEPT = (URIRef("http://e/a"), RDFS.label, Literal("5", datatype=XSD.integer))


def _graphs(kind):
    """The data, and its graphs."""
    if kind == "graph":
        graph = rdflib_turbo.Graph()
        return graph, [graph]
    if kind == "named":
        graph = rdflib_turbo.Graph(identifier=URIRef("http://e/g"))
        return graph, [graph]
    data = rdflib_turbo.Dataset(default_union=kind == "union")
    return data, [data.default_graph if name is None else data.graph(name) for name in NAMES]


@pytest.mark.parametrize("before", [False, True])
@pytest.mark.parametrize("kind", ["graph", "named", "dataset", "union"])
def test_only_new_statements_about_literals_are_taken_out(kind, before):
    data, graphs = _graphs(kind)
    old = [(literal, RDF.type, RDFS.Literal) for literal in LITERALS] if before else []
    for graph in graphs[:2]:
        for triple in [KEPT, *old]:
            graph.add(triple)
    expected = [set(graph) for graph in graphs]

    about_literals = LiteralSubjects(data)
    for graph in graphs:
        for literal in LITERALS:
            graph.add((literal, RDF.type, RDFS.Resource))
            graph.add((literal, RDFS.seeAlso, literal))
    about_literals.take_out(data)

    assert [set(graph) for graph in graphs] == expected
