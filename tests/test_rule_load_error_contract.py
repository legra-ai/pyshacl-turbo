"""Malformed TripleRules preserve the reference runtime exception contract."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph

PREFIX = "@prefix sh: <http://www.w3.org/ns/shacl#>. @prefix ex: <urn:rule-error:>. "


@pytest.mark.parametrize("role", ("subject", "predicate", "object"))
@pytest.mark.parametrize("count", (0, 2))
@pytest.mark.parametrize("boundary", ("validate", "compile"))
def test_triple_rule_cardinality_preserves_plain_runtime_error(role, count, boundary):
    terms = {"subject": "sh:this", "predicate": "ex:p", "object": "ex:o"}
    body = "; ".join(f"sh:{name} {value}" for name, value in terms.items() if name != role)
    if count:
        body += f"; sh:{role} {terms[role]}, ex:other"
    text = PREFIX + f"ex:S sh:targetNode ex:s; sh:rule [a sh:TripleRule; {body}]."
    with pytest.raises(RuntimeError) as expected:
        pyshacl.validate(
            Graph(), shacl_graph=Graph().parse(data=text, format="turtle"), advanced=True
        )
    with pytest.raises(RuntimeError) as actual:
        shapes = Graph().parse(data=text, format="turtle")
        if boundary == "compile":
            turbo.compile_shapes(shapes, advanced=True)
        else:
            turbo.validate(Graph(), shacl_graph=shapes, advanced=True)
    assert type(actual.value) is type(expected.value) is RuntimeError
    assert actual.value.args == expected.value.args
    assert str(actual.value) == str(expected.value)
