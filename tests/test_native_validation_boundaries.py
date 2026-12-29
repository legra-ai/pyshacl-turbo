"""Invalid executable SHACL declarations must fail during compilation."""

import logging
from functools import partial
from uuid import uuid4

import pyshacl_turbo as turbo
import pytest
from rdflib import Graph


@pytest.mark.parametrize(
    "declaration",
    [
        "sh:order ex:notNumeric",
        'sh:order "invalid"^^xsd:decimal',
        'sh:class "not an IRI"',
        'sh:datatype "not an IRI"',
        "sh:nodeKind ex:UnsupportedKind",
        "sh:minExclusive ex:notLiteral",
        "sh:maxInclusive ex:notLiteral",
        "sh:maxCount 1, 2",
        "sh:languageIn (ex:notString)",
        "sh:pattern ex:notLiteral",
        'sh:pattern "a"; sh:flags ex:notLiteral',
        'sh:uniqueLang "invalid"',
        'sh:closed "invalid"',
        "sh:closed true; sh:ignoredProperties (1)",
        "sh:sparql [sh:select 1]",
        'sh:sparql [sh:select "ASK {}"]',
        "sh:target [a sh:SPARQLTarget]",
        "sh:target [a sh:SPARQLTarget; sh:select 1]",
        'sh:target [a sh:SPARQLTarget; sh:select "ASK {}"]',
        'sh:target [a sh:SPARQLTarget; sh:select "SELECT ?wrong WHERE {}"]',
        "sh:rule [a sh:SPARQLRule]",
        "sh:rule [a sh:SPARQLRule; sh:construct 1]",
        'sh:rule [a sh:SPARQLRule; sh:construct "SELECT ?this WHERE {}"]',
        "sh:rule [a ex:UnsupportedRule]",
        "sh:expression [sh:filterShape ex:Check]",
        "sh:expression [ex:unknown ()]",
    ],
)
def test_invalid_executable_declarations_fail_before_use(declaration):
    source = f"""@prefix sh: <http://www.w3.org/ns/shacl#>.
    @prefix ex: <https://example.org/>.
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#>.
    ex:S a sh:NodeShape; sh:targetNode ex:s; {declaration}.
    """
    with pytest.raises((ValueError, NotImplementedError)):
        turbo.compile_shapes(Graph().parse(data=source, format="turtle"), advanced=True)


@pytest.mark.parametrize("compiled", [True, False])
@pytest.mark.parametrize("target", ["sh:targetNode ex:s", "sh:targetClass ex:Unused"])
def test_a_missing_property_shape_warns_and_fails_only_for_a_node_that_needs_it(
    target, compiled, caplog
):
    # A name of its own: equal shapes are compiled, and warned about, only once.
    missing = f"MissingPath{uuid4().hex}"
    source = f"""@prefix sh: <http://www.w3.org/ns/shacl#>.
    @prefix ex: <https://example.org/>.
    ex:S a sh:NodeShape; {target}; sh:property ex:{missing}.
    """
    shapes = Graph().parse(data=source, format="turtle")
    validate = partial(turbo.validate, Graph(), shacl_graph=shapes)
    with caplog.at_level(logging.WARNING, logger="rdflib_turbo.shacl"):
        if compiled:
            validate = partial(turbo.compile_shapes(shapes).validate, Graph())
            assert missing in caplog.text
        if "targetNode" in target:
            with pytest.raises(ValueError, match=missing):
                validate()
        else:
            assert validate()[0]
    [warning] = [record.getMessage() for record in caplog.records]
    assert "<https://example.org/S>" in warning
    assert f"<https://example.org/{missing}>" in warning


def test_invalid_length_declarations_raise_the_reference_constraint_error():
    source = """@prefix sh: <http://www.w3.org/ns/shacl#>.
    @prefix ex: <https://example.org/>.
    ex:S a sh:NodeShape; sh:targetNode ex:s; sh:minLength "invalid".
    """
    with pytest.raises(turbo.ConstraintLoadError) as error:
        turbo.compile_shapes(Graph().parse(data=source, format="turtle"), advanced=True)
    assert error.value.args == [
        "sh:minLength value must be a literal value with an integer.",
        "https://www.w3.org/TR/shacl/#MinLengthConstraintComponent",
    ]


@pytest.mark.parametrize(
    "declaration,error_type,message",
    [
        (
            'sh:equals "not an IRI"',
            turbo.ShapeLoadError,
            "Values of a property path cannot be a Literal",
        ),
        (
            "sh:rule [a sh:TripleRule; sh:subject sh:this; sh:predicate ex:p]",
            RuntimeError,
            "^No sh:object$",
        ),
    ],
)
def test_invalid_paths_and_incomplete_rules_keep_their_specific_load_errors(
    declaration, error_type, message
):
    source = f"""@prefix sh: <http://www.w3.org/ns/shacl#>.
    @prefix ex: <https://example.org/>.
    ex:S a sh:NodeShape; sh:targetNode ex:s; {declaration}.
    """
    with pytest.raises(error_type, match=message):
        turbo.compile_shapes(Graph().parse(data=source, format="turtle"), advanced=True)
