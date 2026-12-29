"""``shacl_rules`` doesn't look at the constraints of shapes, so one that cannot be used is no error."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo import errors
from rdflib import Dataset, Graph, Literal, URIRef

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = PREFIXES + "ex:a a ex:C ; ex:p 1 . ex:b a ex:C ."
MADE = URIRef("http://e/made")
RULE = """ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
  sh:subject sh:this ; sh:predicate ex:made ; sh:object 1 ; sh:condition ex:Condition ] .
ex:Condition a sh:NodeShape ; sh:property [ sh:path ex:p ; sh:minCount %s ] .
"""
SHAPE = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; %s ."
CONSTRAINTS = [
    "sh:datatype ex:A, ex:B",
    "sh:pattern ex:none",
    "sh:property ex:none",
    "sh:languageIn ( 1 )",
    'sh:severity "high"',
    'sh:equals "x"',
    "sh:sparql [ sh:select 1 ]",
    'sh:sparql [ sh:select "SELECT $this WHERE { ?s ?p ?o MINUS { ?s a ?t } }" ]',
    'sh:sparql [ sh:select "SELECT ?x WHERE { ?x ?p ?o }" ]',
]


def _made(engine, shapes, **options):
    result = engine.shacl_rules(
        Graph().parse(data=DATA, format="turtle"),
        shacl_graph=Graph().parse(data=PREFIXES + shapes, format="turtle"),
        **options,
    )
    return set(result.triples((None, MADE, None)))


@pytest.mark.parametrize("selected", [None, ["ex:R", "ex:Condition"]])
@pytest.mark.parametrize("constraint", CONSTRAINTS)
def test_the_rules_run_as_in_pyshacl(constraint, selected):
    shapes = RULE % 1 + SHAPE % constraint
    made = _made(turbo, shapes, use_shapes=selected)
    assert {triple[:3] for triple in made} == {(URIRef("http://e/a"), MADE, Literal(1))}
    assert {t[:3] for t in _made(pyshacl, shapes, use_shapes=selected)} == {t[:3] for t in made}


@pytest.mark.parametrize("inference", [None, "rdfs"])
@pytest.mark.parametrize("kind", [str, Graph, Dataset])
def test_the_rules_run_for_each_kind_of_shapes_graph(kind, inference):
    shapes = PREFIXES + RULE % 1 + SHAPE % "sh:pattern ex:none"
    if kind is not str:
        shapes = kind().parse(data=shapes, format="turtle")
    options = {"shacl_graph": shapes, "shacl_graph_format": "turtle", "inference": inference}
    results = [
        engine.shacl_rules(Graph().parse(data=DATA, format="turtle"), **options)
        for engine in (pyshacl, turbo)
    ]
    assert [set(result.subjects(MADE, None)) for result in results] == [{URIRef("http://e/a")}] * 2


def test_what_a_condition_uses_must_be_usable():
    with pytest.raises(errors.ConstraintLoadError):
        _made(turbo, RULE % "ex:none")


@pytest.mark.parametrize(
    "wrong", ["sh:or 1", "sh:deactivated ex:yes", "sh:property ex:P . ex:P a sh:PropertyShape"]
)
def test_what_is_no_shape_stops_the_rules_as_in_pyshacl(wrong):
    shapes = RULE % 1 + SHAPE % wrong + SHAPE.replace("ex:S", "ex:T") % "sh:pattern ex:none"
    for engine, module in ((pyshacl, pyshacl.errors), (turbo, errors)):
        with pytest.raises(module.ShapeLoadError):
            _made(engine, shapes)


def test_registered_functions_stay_known():
    shapes = turbo.ShapesGraph(
        Graph().parse(
            data=PREFIXES
            + (RULE % 1).replace("sh:object 1", "sh:object [ ex:f ( sh:this ) ]")
            + SHAPE % "sh:pattern ex:none",
            format="turtle",
        )
    )
    shapes.add_shacl_function("http://e/f", lambda _, node: Literal(str(node)[-1]), (False,))
    result = turbo.shacl_rules(Graph().parse(data=DATA, format="turtle"), shacl_graph=shapes)
    assert set(result.objects(None, MADE)) == {Literal("a")}


def test_validation_still_reports_it():
    with pytest.raises(errors.ConstraintLoadError):
        turbo.validate(DATA, shacl_graph=PREFIXES + SHAPE % CONSTRAINTS[0])
