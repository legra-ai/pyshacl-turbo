"""Inference with shapes that name JavaScript or Python that nothing calls: pySHACL's answer."""

import importlib.util

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner
from pyshacl_turbo._running import running_part
from rdflib import RDF, SH, Graph, Literal, URIRef
from rdflib.compare import isomorphic
from rdflib_turbo import Graph as NativeGraph

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = (
    PREFIXES
    + """ex:a a ex:Low ; ex:p "x" ; rdfs:label "a" .
ex:Low rdfs:subClassOf ex:C . ex:p rdfs:range ex:Val ."""
)
# Only what inference says about a literal makes "x" a target.
VALUE = "ex:V a sh:NodeShape ; sh:targetClass ex:Val ; sh:nodeKind sh:IRI .\n"
SHAPE = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; "
CALL = "sh:expression [ ex:f ( sh:this ) ] "
SCRIPT = """ex:f a sh:JSFunction ; sh:parameter [ sh:path ex:v ] ; sh:returnType xsd:boolean ;
  sh:jsFunctionName "no" ; sh:jsLibrary [ sh:jsLibraryURL "file:///none.js"^^xsd:anyURI ] .\n"""
CONSTRAINT = 'sh:js [ a sh:JSConstraint ; sh:jsFunctionName "no" ] '
RULE = """ex:R a sh:NodeShape ; sh:targetClass ex:Val ; sh:rule [ a sh:TripleRule ;
  sh:subject ex:g ; sh:predicate ex:made ; sh:object ex:x ] .\n"""
TARGET = """ex:T rdfs:subClassOf sh:Target .
  ex:U a sh:NodeShape ; sh:target [ a ex:T ] ; sh:nodeKind sh:IRI .\n"""
COMPONENT = "ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] .\n"
NOTHING = {
    "deactivated constraint": (
        SHAPE + CONSTRAINT.replace("] ", "; sh:deactivated true ] ") + ".",
        {"js": True},
    ),
    "deactivated rule": (
        SHAPE + 'sh:rule [ a sh:JSRule ; sh:deactivated true ; sh:jsFunctionName "no" ] .',
        {"js": True},
    ),
    "comment": (SCRIPT + 'ex:V rdfs:comment "Uses <http://e/f>, ex:f(?value)." .', {"js": True}),
    "message": (SCRIPT + 'ex:V sh:message "See http://e/f" .', {"js": True}),
    "link": (SCRIPT + "ex:V rdfs:seeAlso ex:f .", {"js": True}),
    "javascript, deactivated shape": (
        SCRIPT + SHAPE + "sh:deactivated true ; " + CALL + ".",
        {"js": True},
    ),
    "python, deactivated shape": (SHAPE + "sh:deactivated true ; " + CALL + ".", {"python": True}),
    "python, deactivated inner shape": (
        SHAPE + "sh:node [ sh:deactivated true ; " + CALL + "] .",
        {"python": True},
    ),
    "javascript, other shape": (
        SCRIPT + SHAPE + CALL + ".",
        {"js": True, "use_shapes": ["http://e/V"]},
    ),
    "python, other shape": (SHAPE + CALL + ".", {"python": True, "use_shapes": ["http://e/V"]}),
}
RULES = {
    "undeclared target type": (TARGET, {}),
    "constraint in javascript": (SHAPE + CONSTRAINT + ".", {"js": True}),
    "function in javascript": (SCRIPT + SHAPE + CALL + ".", {"js": True}),
    "function in python": (SHAPE + CALL + ".", {"python": True}),
    "component without validator": (COMPONENT + SHAPE + "ex:k 1 .", {}),
    "the shape of the rule": ("ex:R " + CALL + ".", {"python": True}),
    "selected": (SHAPE + CALL + ".", {"python": True, "use_shapes": ["http://e/R"]}),
}
CALLED = {
    "condition": ("ex:I a sh:NodeShape ; %s .", "sh:condition ex:I ;"),
    "untyped condition": ("", "sh:condition [ %s ] ;"),
    "nested": ("ex:I a sh:NodeShape ; sh:not [ sh:node ex:N ] . ex:N a sh:NodeShape ; %s .",) * 2,
}


def _kind(kind):
    if kind == "text":
        return DATA
    return {"graph": Graph, "native": NativeGraph}[kind]().parse(data=DATA, format="turtle")


def _false(data, *_):
    return Literal(False)


def _shapes(engine, text, python):
    shapes = engine.ShapesGraph(Graph().parse(data=PREFIXES + text, format="turtle"))
    if python:
        shapes.add_shacl_function("http://e/f", _false, (False,))
    return shapes


def _reference(runner, text, *, js=False, python=False, use_shapes=None):
    options = {"inference": "rdfs", "advanced": True, "use_js": js}
    if use_shapes:
        options["use_shapes"] = [URIRef(shape) for shape in use_shapes]
    data = ReferenceDataGraph.from_rdflib(Graph().parse(data=DATA, format="turtle"))
    validator = runner(data, shacl_graph=_shapes(pyshacl, text, python).graph, options=options)
    if python:
        validator.shacl_graph.add_shacl_function("http://e/f", _false, (False,))
    return validator.run()


def _made(result):
    result = getattr(result, "impl", result)
    if not isinstance(result, Graph):
        result = Graph().parse(data=str(result), format="turtle")
    rows = result.quads() if result.context_aware else result
    return {row[2] for row in rows if row[1] == URIRef("http://e/made")}


@pytest.fixture(autouse=True)
def _no_functions_left():
    from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS

    yield
    _CUSTOM_FUNCTIONS.pop(URIRef("http://e/f"), None)


def _needs(options):
    if options.get("js") and importlib.util.find_spec("pyduktape2") is None:
        pytest.skip("needs pyduktape2")


@pytest.mark.parametrize("name", NOTHING)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_validation_that_calls_nothing(kind, name):
    text, options = NOTHING[name]
    _needs(options)
    options = dict(options)
    # pySHACL runs a deactivated constraint, so it gets the shapes without it.
    expected = _reference(
        pyshacl.Validator, VALUE + (text if name != "deactivated constraint" else ""), **options
    )
    shapes = _shapes(turbo, VALUE + text, options.pop("python", False))
    outcome = turbo.validate(
        _kind(kind), shacl_graph=shapes, inference="rdfs", advanced=True, **options
    )
    assert outcome[0] is expected[0] is False
    assert isomorphic(outcome[1], expected[1])


@pytest.mark.parametrize("name", RULES)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_rules_that_call_nothing(kind, name):
    text, options = RULES[name]
    _needs(options)
    options = dict(options)
    expected = _made(_reference(RuleExpandRunner, RULE + text, **options))
    shapes = _shapes(turbo, RULE + text, options.pop("python", False))
    result = turbo.shacl_rules(
        _kind(kind), shacl_graph=shapes, inference="rdfs", advanced=True, **options
    )
    assert _made(result) == expected == {URIRef("http://e/x")}


@pytest.mark.parametrize("name", CALLED)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_a_condition_that_calls_a_function_stays_an_error(kind, name):
    shape, condition = CALLED[name]
    if name == "nested":
        condition = "sh:condition ex:I ;"
    rule = RULE.replace("sh:subject", condition.replace("%s", CALL) + " sh:subject")
    text = rule + shape.replace("%s", CALL)
    with pytest.raises(NotImplementedError, match="registered in Python"):
        turbo.shacl_rules(
            _kind(kind), shacl_graph=_shapes(turbo, text, True), inference="rdfs", advanced=True
        )


def test_a_function_that_a_shape_reaches_counts():
    """Whatever refers to the shape that calls it, and however deep."""
    ways = [
        "sh:node ex:N",
        "sh:property [ sh:path ex:p ; sh:node ex:N ]",
        "sh:or ( [ sh:nodeKind sh:IRI ] ex:N )",
        "sh:property [ sh:path ex:p ; sh:qualifiedValueShape ex:N ; sh:qualifiedMinCount 1 ]",
        "sh:expression [ sh:filterShape ex:N ; sh:nodes sh:this ]",
    ]
    for way in ways:
        text = SHAPE + way + " . ex:N a sh:NodeShape ; " + CALL + "."
        graph = Graph().parse(data=PREFIXES + text, format="turtle")
        part = running_part(graph, ["http://e/S"])
        assert (None, URIRef("http://e/f"), None) in part, way
        # Only S has a target, but another call could select N.
        assert (None, URIRef("http://e/f"), None) in running_part(graph), way
        assert (None, URIRef("http://e/f"), None) not in running_part(graph, ["http://e/X"]), way


def test_the_part_keeps_declarations_and_the_rules_of_a_deactivated_shape():
    text = """ex:K a sh:ConstraintComponent ; sh:deactivated true ; sh:parameter [ sh:path ex:k ] .
      ex:S a sh:NodeShape ; sh:deactivated true ; sh:targetNode ex:a ; sh:closed true ;
        sh:rule [ a sh:TripleRule ; sh:subject ex:g ] , [ a sh:JSRule ; sh:deactivated true ] ,
          [ a sh:JSRule , sh:TripleRule ; sh:deactivated true ] .
      [] a sh:NodeShape ; sh:targetNode ex:b ; sh:message "text" ; sh:closed true ."""
    graph = Graph().parse(data=PREFIXES + text, format="turtle")
    part = running_part(graph)
    assert len(list(part.objects(None, SH.parameter))) == 1
    assert len(list(part.objects(None, SH.rule))) == 2
    assert [str(node) for node in part.objects(None, SH.targetNode)]
    assert len(list(part.subjects(SH.closed, None))) == 1
    assert not list(part.objects(None, SH.message))
    assert (URIRef("http://e/S"), RDF.type, SH.NodeShape) in running_part(
        graph, ["http://e/S"], rules=True
    )
