"""Conformance selection is enforced before preparation and survives reuse."""

import pytest
from pyshacl_turbo import (
    CompiledShapes,
    RuleExpandRunner,
    ShapesGraph,
    TargetData,
    Validator,
    compile_shapes,
    inspect_conformance,
    meta_validate,
    prepare_target_data,
    resolve_conformance,
    shacl_rules,
    validate,
    validate_each,
)
from pyshacl_turbo.cli import main
from pyshacl_turbo.graph_abstraction import DataGraph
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
    for operation in (
        CompiledShapes,
        TargetData,
        ShapesGraph,
        validate,
        shacl_rules,
        meta_validate,
    ):
        with pytest.raises(error):
            operation(source, conformance=profile)


def test_native_registry_exports_and_snapshot_reuse():
    assert resolve_conformance(CURRENT).requested == CURRENT
    assert not inspect_conformance("rdf=1.1").available
    snapshot = prepare_target_data(Graph(), conformance=CURRENT)
    assert prepare_target_data(snapshot, conformance="current") is snapshot
    for artifact in (compile_shapes(Graph(), conformance=CURRENT), snapshot, ShapesGraph(Graph())):
        with pytest.raises(AttributeError):
            artifact.conformance = resolve_conformance()
    with pytest.raises(NotImplementedError):
        prepare_target_data(snapshot, conformance="rdf=1.1")


@pytest.mark.needs_original(reason="looks at the cache for shapes in an RDFLib graph")
def test_semantically_equal_compile_requests_share_program_without_losing_diagnostics():
    shapes = Graph().parse(
        data="""
        @prefix sh: <http://www.w3.org/ns/shacl#> .
        <urn:shape> a sh:NodeShape ; sh:targetNode <urn:focus> ; sh:class <urn:Required> .
    """,
        format="turtle",
    )
    first = compile_shapes(shapes, conformance=CURRENT)
    second = compile_shapes(shapes, conformance="current")
    assert first._native is second._native
    assert first.conformance.requested == CURRENT
    assert second.conformance.requested == "current"
    snapshot = prepare_target_data(Graph(), conformance=CURRENT)
    for _ in range(2):
        assert first.targeting(snapshot, URIRef("urn:focus")) == [URIRef("urn:shape")]
    sg = ShapesGraph(shapes, conformance=CURRENT)
    assert sg.targeting(Graph(), URIRef("urn:focus")) == [URIRef("urn:shape")]
    assert sg.targeting(snapshot, URIRef("urn:focus"), conformance="current") == [
        URIRef("urn:shape")
    ]
    with pytest.raises(NotImplementedError):
        sg.targeting(snapshot, URIRef("urn:focus"), conformance="rdf=1.1")
    shape = next(iter(sg.shapes))
    for _ in range(2):
        assert shape.focus_nodes(snapshot, conformance="current") == {URIRef("urn:focus")}


@pytest.mark.parametrize(
    "profile,error",
    [
        ("rdf=1.1", NotImplementedError),
        ("latest", ValueError),
        (None, TypeError),
    ],
)
def test_compiled_operations_preflight_before_data(profile, error):
    compiled = compile_shapes(Graph(), conformance=CURRENT)
    for operation in (compiled.validate, compiled.shacl_rules):
        with pytest.raises(error):
            operation(object(), conformance=profile)
    with pytest.raises(error):
        compiled.targeting(object(), object(), conformance=profile)
    with pytest.raises(error):
        validate_each([], conformance=profile)


@pytest.mark.parametrize("runner", [Validator, RuleExpandRunner])
def test_runner_selection_is_retained_and_checked_before_preparation(runner):
    data = DataGraph.from_rdflib_graph(Graph())
    instance = runner(data, shacl_graph=Graph(), options={"conformance": CURRENT})
    assert instance.conformance.requested == CURRENT
    assert instance.shacl_graph.conformance.requested == CURRENT
    instance.run()
    explicit = runner(data, shacl_graph=Graph(), conformance=CURRENT)
    assert explicit.options["conformance"] == CURRENT
    explicit.run()
    with pytest.raises(ValueError):
        runner(data, shacl_graph=object(), options={"conformance": "latest"})
    with pytest.raises(NotImplementedError):
        runner(data, shacl_graph=Graph(), conformance="rdf=1.1")


@pytest.mark.needs_original(reason="looks at the class of an RDFLib graph")
def test_multi_input_and_rule_results_retain_operation_policy():
    reports = validate_each([Graph(), Graph()], shacl_graph=Graph(), conformance=CURRENT)
    assert all(report.conformance.requested == CURRENT for _, report, _ in reports.values())
    expanded = shacl_rules(Graph(), shacl_graph=Graph(), conformance=CURRENT)
    assert expanded.conformance.requested == CURRENT


@pytest.mark.parametrize("operation", [validate, shacl_rules, compile_shapes, TargetData])
@pytest.mark.parametrize(
    "profile,error",
    [
        ("rdf=1.1", NotImplementedError),
        ("latest", ValueError),
        (None, TypeError),
    ],
)
def test_caught_selection_failure_aborts_native_transaction(operation, profile, error):
    from rdflib_turbo import Graph as NativeGraph
    from rdflib_turbo import Store

    store = Store(conformance=CURRENT)
    with pytest.raises(RuntimeError, match="closed"), store.transaction() as transaction:
        graph = NativeGraph(store=transaction)
        transaction.update('INSERT DATA { <urn:s> <urn:p> "value" }')
        with pytest.raises(error):
            operation(graph, conformance=profile)
        len(transaction)
    assert len(store) == 0


@pytest.mark.parametrize("profile,status", [("latest", 2), ("rdf=1.1", 3)])
@pytest.mark.parametrize("rules", [False, True])
def test_cli_selection_precedes_file_io(profile, status, rules, capsys):
    args = ["missing-input.ttl", "--conformance", profile]
    if rules:
        args.append("--rules")
    assert main(args) == status
    assert "file not found" not in capsys.readouterr().err


def test_cli_current_profile(tmp_path):
    source = tmp_path / "empty.ttl"
    source.write_text("")
    assert main([str(source), "--conformance", "current"]) == 0


def test_artifact_identity_guard_rejects_a_different_declared_policy():
    from pyshacl_turbo._profiles import select

    # A declared target is not activated by comparing its metadata.
    declared = inspect_conformance("rdf=1.1")
    assert not declared.available
    with pytest.raises(ValueError, match="compiled artifact policy"):
        select("current", retained=declared)


def test_invalid_selection_preserves_committed_native_owners():
    from rdflib_turbo import Graph as NativeGraph
    from rdflib_turbo import Store

    with Store() as store:
        graph = NativeGraph(store=store)
        shapes = ShapesGraph(graph)
        before = len(store)
        for source in (store, graph):
            with pytest.raises(ValueError):
                validate(source, conformance="latest")
            assert len(store) == before
        with pytest.raises(ValueError):
            validate(Graph(), shacl_graph=shapes, conformance="latest")
        assert len(store) == before


def test_warm_snapshot_lookups_do_not_resolve_or_recheck_immutable_policies(monkeypatch):
    from pyshacl_turbo import _profiles

    shapes = Graph().parse(
        data="""
        @prefix sh: <http://www.w3.org/ns/shacl#> .
        <urn:shape> a sh:NodeShape ; sh:targetNode <urn:focus> .
    """,
        format="turtle",
    )
    compiled = compile_shapes(shapes)
    snapshot = prepare_target_data(Graph())
    shape = next(iter(ShapesGraph(shapes).shapes))
    focus = URIRef("urn:focus")
    assert compiled.targeting(snapshot, focus) == [URIRef("urn:shape")]
    assert shape.focus_nodes(snapshot) == {focus}

    def forbidden(*args):
        raise AssertionError("immutable cached artifacts reparsed their policy")

    class Guard:
        def __init__(self, native):
            self.native = native

        require_conformance = staticmethod(forbidden)

        def __getattr__(self, name):
            return getattr(self.native, name)

    with monkeypatch.context() as patch:
        patch.setattr(_profiles, "resolve_conformance", forbidden)
        for artifact in (compiled, snapshot, shape.sg._compile()):
            patch.setattr(artifact, "_native", Guard(artifact._native))
        assert compiled.targeting(snapshot, focus) == [URIRef("urn:shape")]
        assert shape.focus_nodes(snapshot) == {focus}
    with pytest.raises(NotImplementedError):
        compiled.targeting(snapshot, focus, conformance="rdf=1.1")
