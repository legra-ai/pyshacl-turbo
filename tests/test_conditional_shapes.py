"""Opt-in Core 1.2 conditions and the unchanged pySHACL default."""

import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import RDF, SH

SHAPES = """@prefix sh:<http://www.w3.org/ns/shacl#>.
<urn:S> sh:targetNode <urn:x>;
  sh:condition [sh:property [sh:path <urn:kind>; sh:hasValue 'chosen']];
  sh:property [sh:path <urn:required>; sh:minCount 1; sh:message 'required value']."""


@pytest.mark.parametrize("native_shapes", [False, True])
@pytest.mark.parametrize("native_data", [False, True])
def test_opt_in_conditions_preserve_reports_and_borrowed_graph_execution(
    native_shapes, native_data
):
    shapes = rdflib_turbo.Graph().parse(data=SHAPES, format="turtle") if native_shapes else SHAPES
    data = (rdflib_turbo.Graph if native_data else Graph)()
    focus, kind = URIRef("urn:x"), URIRef("urn:kind")
    data.add((focus, kind, Literal("other")))
    assert not turbo.validate(data, shacl_graph=shapes)[0]
    assert turbo.validate(data, shacl_graph=shapes, conditional_shapes=True)[0]
    program = turbo.compile_shapes(shapes, conditional_shapes=True)
    assert program.validate(data)[0]
    data.set((focus, kind, Literal("chosen")))
    conforms, report, _ = program.validate(data)
    assert not conforms
    results = list(report.subjects(RDF.type, SH.ValidationResult))
    assert len(results) == 1
    assert report.value(results[0], SH.focusNode) == focus
    assert report.value(results[0], SH.resultPath) == URIRef("urn:required")
    assert report.value(results[0], SH.resultMessage) == Literal("required value")
    assert report.value(results[0], SH.sourceConstraintComponent) == SH.MinCountConstraintComponent


@pytest.mark.needs_original(reason="looks at the cache for shapes in an RDFLib graph")
def test_compilation_cache_keeps_conditional_and_default_programs_distinct():
    data = Graph().add((URIRef("urn:x"), URIRef("urn:kind"), Literal("other")))
    shapes = Graph().parse(data=SHAPES, format="turtle")
    default = turbo.compile_shapes(shapes)
    conditional = turbo.compile_shapes(shapes, conditional_shapes=True)
    repeated = turbo.compile_shapes(shapes, conditional_shapes=True)
    assert default._native is not conditional._native
    assert conditional._native is repeated._native
    assert not default.validate(data)[0]
    assert conditional.validate(data)[0]


def test_multi_graph_validation_forwards_conditional_compilation():
    data = Graph().add((URIRef("urn:x"), URIRef("urn:kind"), Literal("other")))
    results = turbo.validate_each([data, data], shacl_graph=SHAPES, conditional_shapes=True)
    assert all(result[0] for result in results.values())


@pytest.mark.parametrize("invalid", [1, "true", None])
def test_conditional_shapes_option_requires_a_boolean(invalid):
    with pytest.raises(TypeError, match="conditional_shapes"):
        turbo.compile_shapes(SHAPES, conditional_shapes=invalid)


@pytest.mark.parametrize("operation", [turbo.validate, turbo.shacl_rules])
@pytest.mark.parametrize("invalid", [False, None])
def test_public_operations_validate_conditional_option_without_truthiness_coercion(
    operation, invalid
):
    if invalid is False:
        operation(Graph(), shacl_graph=SHAPES, conditional_shapes=False)
    else:
        with pytest.raises(TypeError, match="conditional_shapes"):
            operation(Graph(), shacl_graph=SHAPES, conditional_shapes=invalid)


@pytest.mark.parametrize("parent_condition", [False, True])
def test_conditions_govern_rule_conformance_checks_without_suppressing_parent_rules(
    parent_condition,
):
    condition = "sh:condition [sh:nodeKind sh:Literal];" if parent_condition else ""
    rule_condition = "" if parent_condition else "sh:condition <urn:C>;"
    shapes = f"""@prefix sh:<http://www.w3.org/ns/shacl#>.
    <urn:S> sh:targetNode <urn:x>; {condition} sh:rule [a sh:TripleRule;
      {rule_condition} sh:subject sh:this; sh:predicate <urn:added>; sh:object true].
    <urn:C> sh:condition [sh:nodeKind sh:Literal]; sh:class <urn:Never>."""
    expanded = turbo.shacl_rules(Graph(), shacl_graph=shapes, conditional_shapes=True)
    assert (URIRef("urn:x"), URIRef("urn:added"), Literal(True)) in expanded


def test_validator_runner_and_multi_graph_entrypoint_forward_conditions():
    from pyshacl_turbo.graph_abstraction import DataGraph
    from pyshacl_turbo.validator import Validator

    data = Graph().add((URIRef("urn:x"), URIRef("urn:kind"), Literal("other")))
    shapes = Graph().parse(data=SHAPES, format="turtle")
    assert Validator(
        DataGraph.from_rdflib(data), shacl_graph=shapes, options={"conditional_shapes": True}
    ).run()[0]
    results = turbo.validate(
        [data, data],
        shacl_graph=shapes,
        conditional_shapes=True,
        multi_data_graphs_mode="validate_each",
    )
    assert all(result[0] for result in results.values())
