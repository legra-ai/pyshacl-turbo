"""Validate with shapes that include the DASH vocabulary of pySHACL 0.40.2, by its packaged copy."""

from importlib.resources import files

import pyshacl
import pyshacl_turbo as turbo
import pytest
from rdflib import Graph
from rdflib.namespace import SH

PREFIXES = """@prefix ex: <http://example.org/>.
@prefix sh: <http://www.w3.org/ns/shacl#>.
@prefix dash: <http://datashapes.org/dash#>.
"""
DATA = PREFIXES + 'ex:a ex:p 1, 2; ex:q "two\\nlines". ex:b ex:p 1; ex:q "one line".'
VOCABULARY = files("pyshacl_turbo").joinpath("assets/dash.ttl").read_text(encoding="utf-8")


def focus_nodes(module, shapes):
    vocabulary = Graph().parse(data=VOCABULARY, format="turtle")
    shacl = vocabulary.parse(data=PREFIXES + shapes, format="turtle")
    data = Graph().parse(data=DATA, format="turtle")
    conforms, report, _ = module.validate(data, shacl_graph=shacl)
    nodes = {str(node).rpartition("/")[2] for node in report.objects(None, SH.focusNode)}
    assert conforms is not bool(nodes)
    return nodes


@pytest.mark.parametrize(
    ("shapes", "expected"),
    [
        ("", set()),
        ("ex:S a sh:NodeShape; sh:targetNode ex:a; sh:nodeKind sh:Literal.", {"a"}),
        (
            """ex:S a sh:NodeShape; sh:targetNode ex:a, ex:b;
            sh:property [sh:path ex:q; dash:singleLine true].""",
            {"a"},
        ),
    ],
)
def test_shapes_with_the_dash_vocabulary_validate_as_in_pyshacl(shapes, expected):
    assert focus_nodes(pyshacl, shapes) == expected
    assert focus_nodes(turbo, shapes) == expected


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_a_dash_component_can_query_the_shapes_graph():
    shapes = (
        "ex:S a sh:NodeShape; sh:targetNode ex:a, ex:b;"
        " sh:property [sh:path ex:p; dash:hasValueIn (2 3)]."
    )
    # pySHACL has no support for $shapesGraph.
    with pytest.raises(NotImplementedError, match="shapesGraph"):
        focus_nodes(pyshacl, shapes)
    assert focus_nodes(turbo, shapes) == {"b"}
