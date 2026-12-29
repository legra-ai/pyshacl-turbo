"""Data that holds its own shapes: what is ours for the shapes never becomes data."""

import json
import subprocess
import sys

import pyoxigraph
import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo.shapes_graph import ShapesGraph
from rdflib import RDFS, Dataset, Graph, URIRef
from rdflib.compare import isomorphic
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
CASES = {
    "subclasses": """ex:S a sh:NodeShape ; sh:targetSubjectsOf rdfs:subClassOf ;
        sh:pattern "^http://e/" . ex:a a ex:C . ex:C rdfs:subClassOf ex:D .""",
    "classes": """ex:S a sh:NodeShape ; sh:targetClass rdfs:Class ; sh:nodeKind sh:Literal .
        ex:K a owl:Class .""",
    "properties": """ex:S a sh:NodeShape ; sh:targetClass rdf:Property ; sh:nodeKind sh:Literal .
        ex:K a owl:DatatypeProperty .""",
    "class": """ex:S a sh:NodeShape ; sh:targetNode ex:K ; sh:class rdfs:Class .
        ex:K a owl:Class .""",
    "implicit class": "ex:S a sh:NodeShape , owl:Class ; sh:nodeKind sh:Literal . ex:a a ex:S .",
}
INFERENCES = ["none", "rdfs", "owlrl", "both"]


def _given(kind, text, folder):
    if kind == "text":
        return text
    if kind == "bytes":
        return text.encode()
    path = folder / "data.ttl"
    path.write_text(text)
    return str(path)


@pytest.mark.parametrize("name", CASES)
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("kind", ["text", "bytes", "file"])
def test_the_answer_is_that_of_pyshacl(kind, inference, name, tmp_path):
    text = PREFIXES + CASES[name]
    expected = pyshacl.validate(text, inference=inference)
    outcome = turbo.validate(_given(kind, text, tmp_path), inference=inference)
    assert outcome[0] is expected[0]
    assert isomorphic(outcome[1], expected[1])


@pytest.mark.parametrize("name", CASES)
@pytest.mark.parametrize("inference", INFERENCES)
def test_the_command_line(inference, name, tmp_path):
    path = _given("file", PREFIXES + CASES[name], tmp_path)
    found = []
    for package in ("pyshacl", "pyshacl_turbo"):
        run = subprocess.run(
            [sys.executable, "-m", package, "-i", inference, "-f", "json-ld", path],
            capture_output=True,
            text=True,
            check=False,
        )
        results = Graph().parse(data=json.dumps(json.loads(run.stdout)), format="json-ld")
        found.append((run.returncode, results))
    assert found[0][0] == found[1][0]
    assert isomorphic(found[0][1], found[1][1])


@pytest.mark.parametrize("js", [False, True])
@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("kind", [Graph, Dataset, NativeGraph, NativeDataset, "pyoxigraph"])
def test_nothing_of_ours_gets_into_the_data(kind, inference, function, js):
    text = PREFIXES + CASES["subclasses"]
    if kind == "pyoxigraph":
        data = pyoxigraph.Store()
        data.load(text.encode(), format=pyoxigraph.RdfFormat.TURTLE)
    else:
        data = kind().parse(data=text, format="turtle")
    before = {str(row) for row in data}
    getattr(turbo, function)(data, inference=inference, advanced=True, js=js)
    assert {str(row) for row in data} == before


@pytest.mark.parametrize("inference", INFERENCES)
def test_expanded_text_has_nothing_of_ours(inference):
    """The result holds what pySHACL's holds, and that is only what the text says or implies."""
    text = PREFIXES + CASES["subclasses"]
    result = turbo.shacl_rules(text, inference=inference, advanced=True)
    rows = {row[:3] for row in result.impl.quads()}
    ours = set(ShapesGraph.system_triples)
    # OWL says these two itself.
    assert (inference == "both") or not ours & rows
    assert (URIRef("http://e/C"), RDFS.subClassOf, URIRef("http://e/D")) in rows


@pytest.mark.parametrize("inference", INFERENCES)
def test_one_graph_given_twice(inference):
    """Then it is the caller who shares it; pySHACL adds its statements to the shapes graph."""
    text = PREFIXES + CASES["subclasses"]
    outcomes = []
    for engine in (pyshacl, turbo):
        graph = Graph().parse(data=text, format="turtle")
        outcomes.append(engine.validate(graph, shacl_graph=graph, inference=inference))
    assert outcomes[0][0] is outcomes[1][0]
    assert isomorphic(outcomes[0][1], outcomes[1][1])
