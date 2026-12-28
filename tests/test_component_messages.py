"""Result messages of SPARQL constraints and constraint components.

They equal pySHACL 0.40.2's, except the two that it loses: the message of a component,
and the message that a query gives (SHACL 1.0, section 5.3.2).
"""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph, Literal
from rdflib.compare import isomorphic
from rdflib.namespace import SH

PREFIXES = """@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> ."""
ASK = "sh:validator [ a sh:SPARQLAskValidator ; sh:ask 'ASK { FILTER ($value = $min) }' ;"
SELECT = """sh:nodeValidator [ a sh:SPARQLSelectValidator ;
    sh:select 'SELECT $this WHERE { $this <http://example.org/v> ?any }' ;"""


# One result each: pySHACL accumulates the messages of a constraint's results.
@pytest.mark.parametrize(
    "shape,validator",
    [
        ("sh:path ex:v ; sh:message 'shape {$value}'@en", f"{ASK} sh:message 'v {{$value}}' ]"),
        ("sh:path ex:v ; sh:message 'shape {$value}'@en", f"{ASK} ]"),
        ("sh:path ex:v", f"{ASK} sh:message '{{?value}} {{$min}}'@en, 'nee {{$this}}'@nl ]"),
        ("sh:path ex:v", f"{ASK} sh:message '{{$path}} {{?path}} {{$other}}' ]"),
        ("a sh:NodeShape", f"{SELECT} sh:message '{{?value}} {{$min}} {{$path}}' ]"),
    ],
    ids=["shape-and-validator", "shape-only", "language", "path", "node-value"],
)
def test_component_messages_match_the_reference(shape, validator):
    shapes = f"""{PREFIXES} ex:S sh:targetNode ex:a ; ex:min 1 ; {shape} .
        ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:min ] ; {validator} ."""

    def run(engine):
        return engine.validate(
            Graph().parse(data=f"{PREFIXES} ex:a ex:v 'x' .", format="turtle"),
            shacl_graph=Graph().parse(data=shapes, format="turtle"),
        )

    expected, actual = run(pyshacl), run(turbo)
    assert actual[0] is expected[0] is False
    assert isomorphic(actual[1], expected[1])


def messages(shape, component=f"{ASK} ]"):
    shapes = f"""{PREFIXES} ex:S sh:targetNode ex:a ; ex:min 1 ; {shape} .
        ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:min ] ; {component} ."""
    conforms, report, text = turbo.validate(
        Graph().parse(data=f"{PREFIXES} ex:a ex:v 'x' .", format="turtle"),
        shacl_graph=Graph().parse(data=shapes, format="turtle"),
    )
    assert not conforms
    found = set(report.objects(None, SH.resultMessage))
    assert all(f"Message: {message}" in text for message in found)
    return found


def test_the_message_of_a_component_is_used_when_the_validator_has_none():
    declared = "sh:message 'component {$value} {?min}'@en ;"
    assert messages("sh:path ex:v", f"{declared} {ASK} ]") == {Literal("component x 1", lang="en")}
    assert messages("sh:path ex:v", f"{declared} {ASK} sh:message 'validator' ]") == {
        Literal("validator")
    }


def test_the_message_of_a_query_replaces_the_declared_one():
    query = 'SELECT $this ("row {$this}" AS ?message) WHERE { }'
    shape = f"a sh:NodeShape ; sh:sparql [ sh:message 'declared' ; sh:select '{query}' ]"
    assert messages(shape, "sh:validator [ a sh:SPARQLAskValidator ; sh:ask 'ASK {}' ]") == {
        Literal("row http://example.org/a")
    }


def test_a_component_without_a_suitable_validator_is_ignored():
    shapes = f"""{PREFIXES} ex:S a sh:NodeShape ; sh:targetNode ex:a ; ex:min 1 .
        ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:min ] ;
            sh:propertyValidator [ a sh:SPARQLSelectValidator ;
                sh:select 'SELECT $this WHERE {{ $this ex:v ?any }}' ] ."""
    data = Graph().parse(data=f"{PREFIXES} ex:a ex:v 'x' .", format="turtle")
    assert turbo.validate(data, shacl_graph=Graph().parse(data=shapes, format="turtle"))[0]
