"""A report is read back as the same graph from every format."""

import copy
import io
import pickle
import subprocess
import sys

import pytest
import rdflib
from pyshacl_turbo import validate
from rdflib import RDF, SH, BNode, Literal, URIRef
from rdflib.compare import isomorphic

PREFIXES = """
@prefix : <http://e/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
# Two results describe the same shape, which has lists below other blank nodes.
SHAPES = (
    PREFIXES
    + """
:S a sh:NodeShape ; sh:targetClass :T ; sh:property
    [ sh:path ( :p :q ) ; sh:in ( :a :b ( :c :d ) "1"^^xsd:boolean ) ; sh:minCount 1 ] , _:x ;
  sh:or ( _:x [ sh:path :p ; sh:minCount 5 ] ) .
_:x sh:path [ sh:alternativePath ( :p ( :q :r ) ) ] ; sh:maxCount 0 .
"""
)
DATA = PREFIXES + ':i a :T ; :p _:n . _:n :q ( :x :y :z ) , "1"^^xsd:boolean . :j a :T ; :p _:n .'
PARSERS = {"longturtle": "turtle", "pretty-xml": "xml"}
FORMATS = ("turtle", "longturtle", "n3", "nt", "xml", "pretty-xml", "json-ld")


def report(**options):
    """A new report, whose blank nodes have other names each time."""
    _, graph, _ = validate(
        rdflib.Graph().parse(data=DATA), shacl_graph=rdflib.Graph().parse(data=SHAPES), **options
    )
    return graph


def read(text, syntax):
    # Keep the text of the literals, as the report does.
    rdflib.NORMALIZE_LITERALS = False
    try:
        return rdflib.Graph().parse(data=text, format=PARSERS.get(syntax, syntax))
    finally:
        rdflib.NORMALIZE_LITERALS = True


@pytest.mark.parametrize("syntax", FORMATS)
def test_a_report_reads_back(syntax):
    for _ in range(25):
        graph = report()
        assert len(read(graph.serialize(format=syntax), syntax)) == len(graph)


@pytest.mark.parametrize("syntax", ("turtle", "longturtle", "n3"))
def test_a_serialized_report_reads_back(syntax):
    expected = len(report())
    for _ in range(25):
        text = report(serialize_report_graph=syntax)
        assert isinstance(text, bytes)
        assert len(read(text, syntax)) == expected


def test_the_command_line_writes_a_report_that_reads_back(tmp_path):
    (tmp_path / "data.ttl").write_text(DATA)
    (tmp_path / "shapes.ttl").write_text(SHAPES)
    expected = len(report())
    for _ in range(8):
        command = [sys.executable, "-m", "pyshacl_turbo", "-s", "shapes.ttl", "-f", "turtle"]
        result = subprocess.run(
            [*command, "data.ttl"], cwd=tmp_path, capture_output=True, check=False
        )
        assert len(read(result.stdout, "turtle")) == expected, result.stderr


def test_a_report_is_an_rdflib_graph():
    graph = report()
    assert isinstance(graph, rdflib.Graph)
    other = rdflib.Graph()
    triple = (URIRef("urn:s"), URIRef("urn:p"), Literal("o"))
    other.add(triple)
    assert len(graph + other) == len(other + graph) == len(graph) + 1
    assert set(graph - other) == set(graph)
    assert len(graph * other) == 0
    assert len(graph ^ other) == len(graph) + 1
    other += graph
    assert len(other) == len(graph) + 1
    root = graph.value(None, RDF.type, SH.ValidationReport)
    assert graph.value(root, SH.conforms) == Literal(False)
    assert isomorphic(graph, rdflib.Graph() + graph)


@pytest.mark.needs_original(reason="looks at the class of an RDFLib graph")
def test_copies_and_pickles_keep_the_statements():
    graph = report()
    shallow, deep = copy.copy(graph), copy.deepcopy(graph)
    loaded = pickle.loads(pickle.dumps(graph))
    assert set(shallow) == set(deep) == set(loaded) == set(graph)
    assert type(shallow) is type(deep) is type(graph)
    assert type(loaded) is rdflib.Graph
    deep.add((BNode(), RDF.type, SH.ValidationReport))
    assert len(deep) == len(graph) + 1
    assert set(dict(shallow.namespaces())) == set(dict(graph.namespaces()))


def test_every_destination_and_encoding(tmp_path):
    graph = report()
    text = graph.serialize()
    assert graph.serialize(encoding="utf-8").decode() == text
    # Like RDFLib, Turtle is UTF-8 whatever encoding is asked for.
    assert "ValidationReport" in graph.serialize(encoding="utf-16").decode()
    stream = io.BytesIO()
    assert graph.serialize(stream) is graph
    assert stream.getvalue().decode() == text
    for destination in (tmp_path / "report.ttl", str(tmp_path / "text.ttl")):
        assert graph.serialize(destination, format="turtle") is graph
        assert len(read((tmp_path / destination).read_text(), "turtle")) == len(graph)
    assert "@base <http://e/>" in graph.serialize(base="http://e/")
    with pytest.raises(rdflib.plugin.PluginException):
        graph.serialize(format="unknown")
