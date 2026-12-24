"""``use_shapes`` limits a shapes graph exactly as pySHACL 0.40.2 does.

pySHACL loads the selected shapes and their blank-node shapes, and skips every
reference to another named shape (``ShapesGraph.is_filtered_out_shape``).
"""

import re

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.errors import ShapeLoadError as ReferenceShapeLoadError
from rdflib import SH, Graph, Literal, URIRef
from rdflib.compare import isomorphic

PREFIXES = """@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = "ex:a a ex:P ; ex:v 'x' ; ex:w 'y' ; ex:n 1, 2, 5, 's' ."
NAMED = """
ex:Q a sh:PropertyShape ; sh:path ex:v ; sh:datatype xsd:integer .
ex:N a sh:NodeShape ; sh:property [ sh:path ex:v ; sh:datatype xsd:integer ] .
ex:Literal a sh:NodeShape ; sh:nodeKind sh:Literal .
ex:Iri a sh:NodeShape ; sh:nodeKind sh:IRI .
ex:Integer a sh:NodeShape ; sh:datatype xsd:integer .
"""
BODIES = {
    "property": "sh:property ex:Q",
    "property-mixed": "sh:property ex:Q, [ sh:path ex:w ; sh:maxCount 0 ]",
    "property-blank": "sh:property [ sh:path ex:v ; sh:datatype xsd:integer ; sh:property ex:Q ]",
    "node": "sh:node ex:N, ex:Literal",
    "node-blank": "sh:node [ sh:property ex:Q ], [ sh:nodeKind sh:Literal ]",
    "not": "sh:not ex:Iri, [ sh:nodeKind sh:IRI ]",
    "and": "sh:and ( ex:N ex:Literal )",
    "and-mixed": "sh:and ( ex:Iri [ sh:nodeKind sh:Literal ] )",
    "or": "sh:or ( ex:N ex:Literal )",
    "or-mixed": "sh:or ( ex:Iri [ sh:nodeKind sh:Literal ] )",
    "xone": "sh:xone ( ex:Iri ex:N )",
    "xone-mixed": "sh:xone ( ex:Iri [ sh:nodeKind sh:IRI ] )",
    "qualified": """sh:property [ sh:path ex:n ; sh:qualifiedValueShape ex:Integer ;
        sh:qualifiedMinCount 9 ]""",
    "qualified-blank": """sh:property [ sh:path ex:n ; sh:qualifiedMaxCount 1 ;
        sh:qualifiedValueShape [ sh:datatype xsd:integer ] ]""",
    "closed": """sh:closed true ; sh:ignoredProperties ( rdf:type ex:n ) ;
        sh:property ex:Q, [ sh:path ex:w ]""",
    "undefined": "sh:property ex:Undefined ; sh:node ex:Undefined",
}
SELECTIONS = {
    "alone": ["S"],
    "some": ["S", "Q", "Iri"],
    "all": ["S", "Q", "N", "Literal", "Iri", "Integer"],
    "repeated": ["Q", "S", "S"],
}


def shapes(body):
    return Graph().parse(
        data=f"{PREFIXES}ex:S a sh:NodeShape ; sh:targetClass ex:P ; {body} .{NAMED}",
        format="turtle",
    )


def data():
    return Graph().parse(data=PREFIXES + DATA, format="turtle")


def ordered(text):
    """Sort the shapes a message lists: pySHACL lists them in arbitrary order."""
    return re.sub(
        r"in \((.*)\)\. See", lambda m: f"in {sorted(m[1].strip(',').split(', '))}. See", text
    )


def assert_same(actual, expected):
    reports = []
    for conforms, report, text in (actual, expected):
        for result, message in list(report.subject_objects(SH.resultMessage)):
            report.remove((result, SH.resultMessage, message))
            report.add((result, SH.resultMessage, Literal(ordered(message))))
        # Results of one shape's unordered constraint values have no fixed order.
        reports.append((conforms, sorted(ordered(text).splitlines()), report))
    assert reports[0][:2] == reports[1][:2]
    assert isomorphic(reports[0][2], reports[1][2])


@pytest.mark.parametrize("selection", SELECTIONS.values(), ids=SELECTIONS)
@pytest.mark.parametrize("body", BODIES.values(), ids=BODIES)
def test_selected_shapes_give_the_reference_report(body, selection):
    if "Undefined" in body and "N" in selection:
        pytest.skip("every named shape is selected, so nothing undefined is skipped")
    options = {"use_shapes": [f"http://example.org/{name}" for name in selection]}
    expected = pyshacl.validate(data(), shacl_graph=shapes(body), **options)
    assert_same(turbo.validate(data(), shacl_graph=shapes(body), **options), expected)
    if "Undefined" not in body:
        program = turbo.compile_shapes(shapes(body))
        for _ in range(2):
            assert_same(program.validate(data(), **options), expected)


def test_only_the_reference_limitation_keeps_unselected_references_out():
    body = BODIES["property"]
    program = turbo.compile_shapes(shapes(body))
    assert program.validate(data(), use_shapes=["http://example.org/S"])[0] is True
    assert program.validate(data())[0] is False


def test_an_undefined_selected_shape_fails_to_load():
    options = {"use_shapes": ["http://example.org/Undefined"]}
    with pytest.raises(ReferenceShapeLoadError) as expected:
        pyshacl.validate(data(), shacl_graph=shapes(BODIES["not"]), **options)
    for validate in (
        lambda: turbo.validate(data(), shacl_graph=shapes(BODIES["not"]), **options),
        lambda: turbo.compile_shapes(shapes(BODIES["not"])).validate(data(), **options),
    ):
        with pytest.raises(turbo.ShapeLoadError) as actual:
            validate()
        assert str(actual.value) == str(expected.value)


def test_unselected_shapes_are_not_read():
    body = "sh:nodeKind sh:Literal . ex:Broken a sh:PropertyShape ; sh:datatype xsd:integer"
    options = {"use_shapes": ["http://example.org/S"]}
    expected = pyshacl.validate(data(), shacl_graph=shapes(body), **options)
    assert_same(turbo.validate(data(), shacl_graph=shapes(body), **options), expected)
    with pytest.raises(turbo.ShapeLoadError):
        turbo.validate(data(), shacl_graph=shapes(body))


def test_rules_run_only_for_the_selected_shapes():
    text = """sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:by ; sh:object ex:S ] .
ex:R a sh:NodeShape ; sh:targetClass ex:P ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:by ; sh:object ex:R ]"""
    options = {"use_shapes": ["http://example.org/R"]}
    expected = pyshacl.shacl_rules(data(), shacl_graph=shapes(text), **options)
    added = {o for o in expected.objects(None, URIRef("http://example.org/by"))}
    assert added == {URIRef("http://example.org/R")}
    program = turbo.compile_shapes(shapes(text), advanced=True)
    for actual in (
        turbo.shacl_rules(data(), shacl_graph=shapes(text), **options),
        program.shacl_rules(data(), **options),
    ):
        assert set(actual.objects(None, URIRef("http://example.org/by"))) == added
