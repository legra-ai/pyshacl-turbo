"""Result messages of SPARQL constraint components equal pySHACL 0.40.2's."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph
from rdflib.compare import isomorphic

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
