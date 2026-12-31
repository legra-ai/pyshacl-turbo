"""`check_dash_result=True` together with inference or an ontology, for each kind of data."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import Graph

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix dash: <http://datashapes.org/dash#> . @prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
DATA = "ex:a ex:p ex:b . ex:c a ex:C ."
SCHEMA = "ex:p rdfs:domain ex:C ."
SHAPES = """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property ex:P .
ex:P sh:path ex:p ; sh:minCount 1 .
"""
RULE = """ex:R a sh:NodeShape ; sh:targetClass ex:C ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:b ] .
"""
REPORT = """ex:T a dash:GraphValidationTestCase ; dash:expectedResult [
    a sh:ValidationReport ; sh:conforms false ; sh:result [ a sh:ValidationResult ;
      sh:focusNode %s ; sh:resultPath ex:p ; sh:resultSeverity sh:Violation ;
      sh:sourceConstraintComponent sh:MinCountConstraintComponent ; sh:sourceShape ex:P ] ] .
"""
INFERRED = """ex:T a dash:InferencingTestCase ;
    dash:expectedResult [ rdf:subject ex:a ; rdf:predicate %s ; rdf:object %s ] .
"""
EXPECTED = {
    "the report": REPORT % "ex:c",
    "another report": REPORT % "ex:a",
    "an inferred fact": INFERRED % ("rdf:type", "ex:C"),
    "what a rule adds": INFERRED % ("ex:made", "ex:b"),
    "no fact": INFERRED % ("rdf:type", "ex:D"),
}


def _dataset(text):
    data = rdflib_turbo.Dataset(default_union=True)
    data.graph(rdflib.URIRef("http://e/ng")).parse(data=text, format="turtle")
    return data


def _store(text):
    store = rdflib_turbo.Store()
    store.parse(data=text, format="turtle")
    return store


KINDS = {
    "graph": lambda text: Graph().parse(data=text, format="turtle"),
    "native graph": lambda text: rdflib_turbo.Graph().parse(data=text, format="turtle"),
    "native dataset": _dataset,
    "native store": _store,
    "text": lambda text: text,
}


def _content(data):
    if isinstance(data, rdflib_turbo.Store):
        data = rdflib_turbo.Dataset(store=data)
    return (
        data
        if isinstance(data, str)
        else {row[:3] for row in data.quads()}
        if (data.context_aware)
        else set(data)
    )


@pytest.mark.parametrize("wrapped", [False, True])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("options", [{}, {"inference": "rdfs"}, {"ont_graph": SCHEMA}], ids=str)
@pytest.mark.parametrize("expected", EXPECTED)
@pytest.mark.parametrize("kind", KINDS)
def test_the_verdict_is_that_of_pyshacl(kind, expected, options, inplace, wrapped):
    text = PREFIXES + DATA + ("" if "ont_graph" in options else SCHEMA)
    if "ont_graph" in options:
        options = {**options, "ont_graph": PREFIXES + SCHEMA, "ont_graph_format": "turtle"}
    if wrapped and kind in ("text", "native store"):
        pytest.skip("only a graph has a wrapper")
    found = []
    for engine, make, wrapper in (
        (pyshacl, KINDS["text" if kind == "text" else "graph"], ReferenceDataGraph),
        (turbo, KINDS[kind], DataGraph),
    ):
        data = make(text)
        before = _content(data)
        shapes = Graph().parse(data=PREFIXES + SHAPES + RULE + EXPECTED[expected], format="turtle")
        verdict, report, _ = engine.validate(
            wrapper.from_rdflib(data) if wrapped else data,
            data_graph_format="turtle",
            shacl_graph=shapes,
            check_dash_result=True,
            advanced=True,
            inplace=inplace,
            **options,
        )
        assert (_content(data) != before) == (inplace and kind != "text")
        found.append((verdict, len(list(report.subjects(rdflib.SH.focusNode)))))
    assert found[0] == found[1]


WRONG = {
    "no test case": ("", "no DASH test cases"),
    "no result": ("ex:T a dash:GraphValidationTestCase .", "requires dash:expectedResult"),
    "no verdict": (
        "ex:T a dash:GraphValidationTestCase ; dash:expectedResult [ a sh:ValidationReport ] .",
        "must declare sh:conforms",
    ),
    "no fact": ("ex:T a dash:InferencingTestCase .", "requires dash:expectedResult"),
    "half a fact": (
        "ex:T a dash:InferencingTestCase ; dash:expectedResult [ rdf:subject ex:a ] .",
        "complete reified triples",
    ),
    "no expression": ("ex:T a dash:FunctionTestCase .", "requires dash:expression"),
}


@pytest.mark.parametrize("options", [{}, {"inference": "rdfs"}, {"ont_graph": SCHEMA}], ids=str)
@pytest.mark.parametrize("wrong", WRONG)
@pytest.mark.parametrize("kind", [kind for kind in KINDS if kind != "text"])
def test_an_error_leaves_the_data_unchanged(kind, wrong, options):
    text, message = WRONG[wrong]
    data = KINDS[kind](PREFIXES + DATA + SCHEMA)
    before = _content(data)
    if "ont_graph" in options:
        options = {"ont_graph": PREFIXES + "ex:p rdfs:range ex:D .", "ont_graph_format": "turtle"}
    with pytest.raises(RuntimeError, match=message):
        turbo.validate(
            data,
            shacl_graph=PREFIXES + SHAPES + RULE + text,
            shacl_graph_format="turtle",
            check_dash_result=True,
            advanced=True,
            inplace=True,
            **options,
        )
    assert _content(data) == before
