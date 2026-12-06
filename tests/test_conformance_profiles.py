"""Conformance selection is enforced before preparation and survives reuse."""

import pytest
from pyshacl_turbo import CompiledShapes, TargetData, compile_shapes, validate
from rdflib import Graph, URIRef

CURRENT = " \tcurrent\n"


def test_compiled_shapes_and_target_snapshot_retain_policy():
    compiled = compile_shapes(Graph(), conformance=CURRENT)
    snapshot = TargetData(Graph(), conformance=CURRENT)
    assert compiled.conformance.requested == CURRENT
    assert snapshot.conformance.requested == CURRENT
    assert compiled.targeting(snapshot, URIRef("urn:focus"), conformance="current") == []
    conforms, report, _ = compiled.validate(Graph(), conformance="current")
    assert conforms
    assert report.conformance.policy_id == compiled.conformance.policy_id


@pytest.mark.parametrize(
    "profile,error",
    [
        ("rdf=1.1", NotImplementedError),
        ("latest", ValueError),
        (None, TypeError),
    ],
)
def test_selection_precedes_user_graph_access(profile, error):
    class PoisonGraph(Graph):
        def triples(self, *args):
            raise AssertionError("graph read before conformance preflight")

        def __iter__(self):
            raise AssertionError("graph iterated before conformance preflight")

    source = PoisonGraph()
    for operation in (CompiledShapes, TargetData, validate):
        with pytest.raises(error):
            operation(source, conformance=profile)
