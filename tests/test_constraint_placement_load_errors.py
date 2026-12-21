"""Property-only constraints on node shapes load exactly like pySHACL 0.40.2."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.errors import ConstraintLoadError as ReferenceError
from rdflib import Graph
from rdflib_turbo import Graph as NativeGraph

PREFIXES = """
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix ex: <http://ex/> .
"""
DATA = PREFIXES + "ex:a ex:p 1 , ex:o ; ex:r ex:o , 1 ."
NODE_SHAPE = (
    PREFIXES + "ex:A sh:datatype xsd:string . ex:S a sh:NodeShape ; sh:targetNode ex:a ; {} ."
)

PROPERTY_ONLY = (
    "sh:minCount 5",
    "sh:maxCount 0",
    "sh:uniqueLang true",
    "sh:lessThan ex:r",
    "sh:lessThanOrEquals ex:r",
    # Placement fails before pySHACL reads the malformed parameter.
    "sh:minCount ex:notLiteral",
    "sh:lessThan [ sh:inversePath ex:p ]",
)
IGNORED = (
    "sh:qualifiedValueShape ex:A ; sh:qualifiedMinCount 3",
    "sh:qualifiedValueShape ex:A ; sh:qualifiedMaxCount 0",
    "sh:qualifiedValueShape [ sh:datatype xsd:integer ] ; sh:qualifiedMinCount 3",
)


@pytest.mark.parametrize("constraint", PROPERTY_ONLY)
@pytest.mark.parametrize("graph_type", (Graph, NativeGraph))
def test_property_only_constraints_on_node_shapes_raise_reference_errors(constraint, graph_type):
    shapes = NODE_SHAPE.format(constraint)
    with pytest.raises(ReferenceError) as expected:
        pyshacl.validate(Graph().parse(data=DATA), shacl_graph=Graph().parse(data=shapes))
    from pyshacl_turbo.errors import ConstraintLoadError

    with pytest.raises(ConstraintLoadError) as actual:
        turbo.validate(Graph().parse(data=DATA), shacl_graph=graph_type().parse(data=shapes))
    assert type(actual.value) is ConstraintLoadError
    assert actual.value.args == expected.value.args
    assert str(actual.value) == str(expected.value)


@pytest.mark.parametrize("constraint", IGNORED)
@pytest.mark.parametrize("graph_type", (Graph, NativeGraph))
def test_qualified_value_shapes_on_node_shapes_are_ignored_like_reference(constraint, graph_type):
    shapes = NODE_SHAPE.format(constraint)
    expected = pyshacl.validate(Graph().parse(data=DATA), shacl_graph=Graph().parse(data=shapes))
    actual = turbo.validate(Graph().parse(data=DATA), shacl_graph=graph_type().parse(data=shapes))
    assert actual[0] is expected[0] is True
    assert len(actual[1]) == len(expected[1])
