"""Shapes that cannot be used raise pySHACL's exception, which is also the one of earlier versions."""

import pickle

import pyshacl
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


RULE = "[ a sh:TripleRule ; sh:subject sh:this ; sh:predicate :q ; sh:object %s ; sh:condition %s ]"


@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize(
    ("rule", "expected"),
    [
        (RULE % (":v", ":misspelled"), "RuleLoadError"),
        # A list where an expression belongs calls a function that nobody declares.
        (RULE.partition(" ; sh:condition")[0] % '( "a" 1 )' + " ]", "ReportableRuntimeError"),
    ],
)
def test_a_rule_raises_the_class_of_pyshacl(function, rule, expected):
    options = {"data_graph_format": "turtle", "shacl_graph_format": "turtle", "advanced": True}
    shapes = PREFIXES + SHAPE + f"sh:rule {rule} ."
    for package, module in ((pyshacl, pyshacl.errors), (pyshacl_turbo, errors)):
        with pytest.raises(getattr(module, expected)) as raised:
            getattr(package, function)(DATA, shacl_graph=shapes, **options)
        assert type(raised.value).__name__ == expected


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


@pytest.mark.parametrize("condition", [":Nowhere", "[]", "()"])
def test_a_rule_with_a_condition_that_is_no_shape(condition):
    rule = f"""sh:rule [ a sh:TripleRule ; sh:condition {condition} ;
        sh:subject sh:this ; sh:predicate :q ; sh:object :o ] ."""
    shapes = Graph().parse(data=PREFIXES + SHAPE + rule, format="turtle")
    data = Graph().parse(data=DATA, format="turtle")
    for call in (pyshacl_turbo.validate, pyshacl_turbo.shacl_rules):
        with pytest.raises(errors.RuleLoadError) as raised:
            call(data, shacl_graph=shapes, advanced=True)
        assert raised.value.args == [
            "A SHACL Rule Condition must be an existing well-formed SHACL Shape.",
            "https://www.w3.org/TR/shacl-af/#condition",
        ]


@pytest.mark.parametrize(
    "error",
    [
        errors.MalformedDeclarationError("text"),
        errors.MalformedShapeError("text"),
        errors.MalformedConstraintError("text"),
        errors.MalformedRuleError("text"),
        errors.UnknownRuleTypeError("text"),
        errors.ShapeLoadError("text", "link"),
        errors.ConstraintLoadError("text", "link"),
        errors.RuleLoadError("text", "link"),
        errors.ValidationFailure("text"),
    ],
    ids=lambda error: type(error).__name__,
)
def test_an_error_survives_a_worker_process(error):
    copy = pickle.loads(pickle.dumps(error))
    assert type(copy) is type(error)
    assert (str(copy), list(copy.args)) == (str(error), list(error.args))
