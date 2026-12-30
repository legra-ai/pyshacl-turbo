"""Code that catches an error of pySHACL catches the same fault here.

Each fault is given to both. What pySHACL raises, this raises as the class of the same name; what
pySHACL returns as the result of ``validate``, this returns.
"""

import os
import subprocess
import sys

import pyshacl
import pyshacl_turbo as turbo
import pytest

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
"""
DATA = PREFIXES + 'ex:a a ex:C ; ex:p "x", 5, ex:b ; ex:q 3 .'
SHAPE = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; %s ."
RULE = "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:m ; sh:object ex:v %s ]"
QUERY = 'sh:sparql [ sh:select "%s" ]'
WRONG = {
    # Constraints
    "pattern": "sh:pattern ex:none",
    "two datatypes": "sh:datatype ex:A, ex:B",
    "minLength": 'sh:minLength "x"',
    "languageIn": "sh:languageIn ( 1 )",
    "in without a list": "sh:in 1",
    "no query": "sh:sparql [ sh:select 1 ]",
    "unparsable query": QUERY % "SELECT $this WHERE {",
    "MINUS": QUERY % "SELECT $this WHERE { $this a ?t MINUS { $this ex:z 1 } }",
    # Shapes
    "or without a list": "sh:or 1",
    "or without shapes": "sh:or ( )",
    "two deactivated": "sh:deactivated true, false",
    "no path": "sh:property [ a sh:PropertyShape ; sh:minCount 1 ]",
    "text as path": 'sh:property [ sh:path "x" ]',
    "undescribed property shape": "sh:property ex:Mis",
    # Rules
    "undescribed condition": RULE % "; sh:condition ex:Mis",
    "text as condition": RULE % '; sh:condition "x"',
    "rule without a type": "sh:rule [ sh:subject sh:this ]",
    "rule without subject": "sh:rule [ a sh:TripleRule ; sh:predicate ex:m ; sh:object 1 ]",
    "rule without predicate": "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:object 1 ]",
    "rule without object": "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:m ]",
    "rule without query": "sh:rule [ a sh:SPARQLRule ]",
    "order of a rule": RULE % '; sh:order "x"',
}


def _outcome(engine, function, shapes):
    options = {"data_graph_format": "turtle", "shacl_graph_format": "turtle", "advanced": True}
    try:
        result = getattr(engine, function)(DATA, shacl_graph=PREFIXES + shapes, **options)
    except Exception as error:  # noqa: BLE001 - the class is what is compared
        return "raises", error
    if function == "validate" and isinstance(result[1], Exception):
        return "returns", result[1]
    return "answers", None


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize("name", WRONG)
def test_the_error_is_of_the_class_that_pyshacl_uses(name, function):
    how, expected = _outcome(pyshacl, function, SHAPE % WRONG[name])
    actual_how, actual = _outcome(turbo, function, SHAPE % WRONG[name])
    # docs/compatibility.md lists these two.
    if name == "or without shapes":
        assert (how, actual_how) == ("raises", "answers")
        return
    if (name, function) == ("unparsable query", "validate"):
        assert (how, actual_how) == ("raises", "returns")
        assert isinstance(actual, turbo.errors.ValidationFailure)
        return
    assert actual_how == how
    if expected is None:
        return
    if type(expected) is RuntimeError:
        assert isinstance(actual, RuntimeError)
        return
    # An accident in pySHACL, such as an AttributeError, is a ReportableRuntimeError here.
    known = [
        kind.__name__ for kind in type(expected).__mro__ if hasattr(pyshacl.errors, kind.__name__)
    ]
    assert isinstance(actual, getattr(turbo.errors, (known or ["ReportableRuntimeError"])[0]))


def test_code_that_catches_errors_of_pyshacl_works_with_the_alias():
    program = f"""
import pyshacl
from pyshacl.errors import RuleLoadError, ShapeLoadError, ConstraintLoadError
import pyshacl_turbo
assert pyshacl.validate is pyshacl_turbo.validate
options = dict(data_graph_format="turtle", shacl_graph_format="turtle", advanced=True)
for kind, shapes in (
    (RuleLoadError, {SHAPE % WRONG["undescribed condition"]!r}),
    (ShapeLoadError, {SHAPE % WRONG["or without a list"]!r}),
    (ConstraintLoadError, {SHAPE % WRONG["pattern"]!r}),
):
    try:
        pyshacl.validate({DATA!r}, shacl_graph={PREFIXES!r} + shapes, **options)
    except kind:
        continue
    raise SystemExit(f"no {{kind.__name__}}")
"""
    aliases = ("PYSHACL_TURBO_ALIAS", "RDFLIB_TURBO_ALIAS", "OWLRL_TURBO_ALIAS")
    environment = {**os.environ, **dict.fromkeys(aliases, "1")}
    result = subprocess.run(
        [sys.executable, "-c", program],
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
