"""Descriptions of deeply nested blank nodes read exactly as in pySHACL 0.40.2.

pySHACL expands six nested blank nodes and then prints a placeholder, but it
reuses every description that an earlier result of the run has finished
(``pyshacl.rdfutil.stringify.stringify_blank_node``).
"""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph

PREFIXES = "@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> . "
CUT_OFF = "<http://recursion.too.deep>"
FAILS = "[ sh:nodeKind sh:Literal ]"
CONFORMS = "[ sh:nodeKind sh:IRI ]"
WRAPPERS = {
    "node": "[ sh:node %s ]",
    "and": "[ sh:and ( %s ) ]",
    "or": "[ sh:or ( %s ) ]",
    "xone": "[ sh:xone ( %s ) ]",
    "not-not": "[ sh:not [ sh:not %s ] ]",
    "property": "[ sh:property [ sh:path ex:p ; sh:node %s ] ]",
    "qualified": """[ sh:property [ sh:path ex:p ; sh:qualifiedValueShape %s ;
        sh:qualifiedMinCount 1 ] ]""",
    "annotation": "[ ex:note %s ]",
}


def nested(depth, wrapper, inner):
    for _ in range(depth):
        inner = wrapper % inner
    return inner


def texts(body, data="ex:a ex:p ex:a ."):
    """The report texts of pySHACL and Turbo for ``ex:a``."""
    shapes = f"{PREFIXES}ex:S a sh:NodeShape ; sh:targetNode ex:a ; {body} ."
    return [
        engine.validate(
            Graph().parse(data=PREFIXES + data, format="turtle"),
            shacl_graph=Graph().parse(data=shapes, format="turtle"),
        )[2]
        for engine in (pyshacl, turbo)
    ]


@pytest.mark.parametrize("depth", range(4, 10))
@pytest.mark.parametrize("name", ["node", "and", "or", "xone", "annotation"])
def test_nested_shapes(name, depth):
    expected, actual = texts("sh:node " + nested(depth, WRAPPERS[name], FAILS))
    assert actual == expected


@pytest.mark.parametrize("depth", range(2, 7))
@pytest.mark.parametrize("name", ["not-not", "property", "qualified"])
def test_shapes_with_two_blank_nodes_per_level(name, depth):
    expected, actual = texts("sh:node " + nested(depth, WRAPPERS[name], FAILS))
    assert actual == expected


@pytest.mark.parametrize(("depth", "cut_off"), [(4, False), (5, False), (6, True), (8, True)])
def test_a_conforming_shape_is_cut_off_after_six_blank_nodes(depth, cut_off):
    expected, actual = texts("sh:not " + nested(depth, WRAPPERS["node"], CONFORMS))
    assert actual == expected
    assert (CUT_OFF in actual) is cut_off


@pytest.mark.parametrize("depth", range(4, 10))
def test_nested_data_nodes(depth):
    data = f"ex:a ex:p {nested(depth, '[ ex:p %s ]', 'ex:end')} ."
    inner = "[ sh:property [ sh:path ex:p ; sh:maxCount 0 ] ]"
    shape = nested(3, WRAPPERS["property"], inner)
    expected, actual = texts(f"sh:node {shape}", data)
    assert actual == expected
    expected, actual = texts("sh:property [ sh:path ex:p ; sh:nodeKind sh:IRI ]", data)
    assert actual == expected
    assert (CUT_OFF in actual) is (depth > 6)
