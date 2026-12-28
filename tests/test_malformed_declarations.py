"""Shapes that cannot be used raise pySHACL's exception, which is also the one of earlier versions."""

import pyshacl_turbo
import pytest
from pyshacl_turbo import errors
from pyshacl_turbo.cli import main
from rdflib import Graph

DATA = "@prefix : <http://e/> . :a a :T ; :p 1 ."
PREFIXES = """
@prefix : <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
"""
SHAPE = ":S a sh:NodeShape ; sh:targetClass :T ; "

# The class that pySHACL 0.40.2 raises for each of these.
CASES = [
    (SHAPE + "sh:and 1 .", errors.ShapeLoadError),
    (SHAPE + "sh:or :notalist .", errors.ShapeLoadError),
    (SHAPE + "sh:deactivated :yes .", errors.ShapeLoadError),
    (SHAPE + "sh:deactivated true, false .", errors.ShapeLoadError),
    (SHAPE + "sh:datatype :A, :B .", errors.ConstraintLoadError),
    (SHAPE + "sh:pattern :notaliteral .", errors.ConstraintLoadError),
    (SHAPE + "sh:in ( 1 ), ( 2 ) .", errors.ConstraintLoadError),
    (SHAPE + "sh:sparql :nothing .", errors.ConstraintLoadError),
    (SHAPE + "sh:sparql [ sh:select 1 ] .", errors.ConstraintLoadError),
    (":C a sh:ConstraintComponent . " + SHAPE + "sh:class :T .", errors.ConstraintLoadError),
    (SHAPE + "sh:property 1 .", errors.ReportableRuntimeError),
    (SHAPE + "sh:property :missing .", errors.ReportableRuntimeError),
    (SHAPE + "sh:languageIn ( 1 ) .", errors.ReportableRuntimeError),
    (
        ":S a sh:PropertyShape ; sh:path :p ; sh:targetClass :T ; sh:lessThan 1 .",
        errors.ReportableRuntimeError,
    ),
]


@pytest.mark.parametrize(("shapes", "expected"), CASES)
@pytest.mark.parametrize("native", [False, True])
def test_both_kinds_of_except_catch_it(shapes, expected, native):
    text = PREFIXES + shapes
    source = text if native else Graph().parse(data=text, format="turtle")
    for kind in (expected, errors.ReportableRuntimeError, RuntimeError, ValueError):
        with pytest.raises(kind) as raised:
            pyshacl_turbo.validate(
                Graph().parse(data=DATA, format="turtle"),
                shacl_graph=source,
                shacl_graph_format="turtle",
            )
        assert raised.value.message in str(raised.value)
    if expected is errors.ReportableRuntimeError:
        assert not isinstance(raised.value, (errors.ShapeLoadError, errors.ConstraintLoadError))


def test_the_command_reports_it_with_the_status_of_pyshacl(tmp_path, capsys):
    data, shapes = tmp_path / "data.ttl", tmp_path / "shapes.ttl"
    data.write_text(DATA)
    for text in (SHAPE + "sh:and 1 .", SHAPE + "sh:rule 1 ."):
        shapes.write_text(PREFIXES + text)
        assert main(["-s", str(shapes), "--advanced", str(data)]) == 2
        assert "http" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("rule", "also"),
    [
        ("1", NotImplementedError),
        ("[ a sh:SPARQLRule ]", ValueError),
        ("[ a sh:SPARQLRule ; sh:construct 1 ]", ValueError),
    ],
)
def test_a_rule_that_cannot_be_used(rule, also):
    shapes = Graph().parse(data=PREFIXES + SHAPE + f"sh:rule {rule} .", format="turtle")
    for kind in (errors.RuleLoadError, errors.ReportableRuntimeError, also):
        with pytest.raises(kind):
            pyshacl_turbo.shacl_rules(
                Graph().parse(data=DATA, format="turtle"), shacl_graph=shapes, advanced=True
            )
