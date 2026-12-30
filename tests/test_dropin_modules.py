"""The pySHACL 0.40.2 modules served under ``import pyshacl`` behave like pySHACL's (ADR 0049).

Each check runs the same call through the real pySHACL (``pyshacl``, the alias is
off in these tests) and through ``pyshacl_turbo.compat``, which the alias serves.
"""

import argparse
import importlib
import io
import logging
import sys
import types
import warnings
from io import StringIO

import pyoxigraph as ox
import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo import errors as turbo_errors
from pyshacl_turbo.compat import cli as compat_cli
from pyshacl_turbo.compat import cli_rules as compat_cli_rules
from pyshacl_turbo.compat import entrypoints as compat_entrypoints
from pyshacl_turbo.compat import graph_abstraction as compat_ga
from pyshacl_turbo.compat import run_type as compat_run_type
from pyshacl_turbo.compat import validator as compat_validator
from pyshacl_turbo.compat import validator_conformance as compat_conformance
from pyshacl_turbo.graph_abstraction import DataGraph, RdfLibDataGraph
from rdflib import RDF, RDFS, BNode, Dataset, Graph, Literal, URIRef
from rdflib.compare import isomorphic
from rdflib.query import Result
from test_compatibility import EX, PREFIXES, graph

DATA = "ex:a a ex:C ; ex:label 'x' . ex:C rdfs:subClassOf ex:Super ."
SHAPES = """
ex:S a sh:NodeShape ; sh:targetClass ex:C ;
    sh:property [ sh:path ex:p ; sh:minCount 1 ;
        sh:message "a message long enough to wrap in a table cell" ] .
"""


def compat(name):
    return importlib.import_module("pyshacl_turbo.compat" + name[len("pyshacl") :])


def both(name):
    return importlib.import_module(name), compat(name)


@pytest.mark.parametrize("name", ["pyshacl.consts", "pyshacl.rdfutil.consts"])
def test_constants_have_the_reference_values(name):
    reference, mirror = both(name)
    public = [key for key in vars(reference) if not key.startswith("_")]
    for key in public:
        value = getattr(reference, key)
        if isinstance(value, (str, int, float, tuple, frozenset, set, list)):
            assert getattr(mirror, key) == value, key


def test_type_aliases_and_executor_match_the_reference():
    from pyshacl import pytypes as reference
    from pyshacl_turbo.compat import pytypes

    assert pytypes.GraphLike == reference.GraphLike
    assert pytypes.RDFNode == reference.RDFNode
    assert pytypes.SHACLExecutor is turbo.pytypes.SHACLExecutor
    assert vars(pytypes.SHACLExecutor()) == vars(reference.SHACLExecutor())


def test_rdfutil_helpers_return_the_reference_values():
    reference, mirror = both("pyshacl.rdfutil")
    source = graph("ex:a ex:p ( 1 2 ) ; ex:q [ ex:r 'v'@en ] .")
    node = next(source.objects(EX.a, EX.q))
    assert mirror.stringify_node(source, node) == reference.stringify_node(source, node)
    assert mirror.stringify_graph(source) == reference.stringify_graph(source)
    assert isomorphic(mirror.clone_graph(source), reference.clone_graph(source))
    copy = mirror.clone_graph(source)
    assert mirror.compare_node(source, node, copy, next(copy.objects(EX.a, EX.q))) == 0
    assert mirror.mix_graphs(source, graph("ex:b ex:p 1 .")).__len__() == len(source) + 1


def test_load_from_source_takes_the_reference_identifier_and_import_chain(tmp_path):
    reference, mirror = both("pyshacl.rdfutil.load")
    path = tmp_path / "data.ttl"
    path.write_text(PREFIXES + DATA, encoding="utf-8")
    for module in (reference, mirror):
        loaded = module.load_from_source(
            str(path), identifier="urn:graph", multigraph=True, import_chain=[]
        )
        assert isinstance(loaded, Dataset)
        assert loaded.graph(URIRef("urn:graph")).__len__() == 3
    assert mirror.path_from_uri("file:///tmp/x") == reference.path_from_uri("file:///tmp/x")


def test_baked_in_graphs_resolve_offline():
    from pyshacl_turbo.compat.rdfutil import load

    compat_validator.assign_baked_in()
    for iri in ("http://www.w3.org/ns/shacl", "http://datashapes.org/dash.ttl"):
        found, _, _, _ = load.get_rdf_from_web(iri)
        assert len(found) > 100
    loaded = load.load_from_source("http://datashapes.org/schema")
    assert (URIRef("http://schema.org/Person"), RDF.type, RDFS.Class) in loaded


def test_path_helpers_render_the_reference_sparql():
    reference, mirror = both("pyshacl.helper.path_helper")
    shapes = graph("ex:s sh:path ( ex:a [ sh:inversePath ex:b ] [ sh:zeroOrMorePath ex:c ] ) .")
    path = next(shapes.objects(EX.s, URIRef("http://www.w3.org/ns/shacl#path")))
    ours = mirror.shacl_path_to_sparql_path(turbo.ShapesGraph(shapes), path)
    assert ours == reference.shacl_path_to_sparql_path(pyshacl.ShapesGraph(shapes), path)
    helper = compat("pyshacl.helper")
    assert helper.get_query_helper_cls().__name__ == "SPARQLQueryHelper"


def test_monkey_patches_rdflib_booleans_like_the_reference():
    from pyshacl_turbo.compat import monkey

    try:
        monkey.rdflib_bool_patch()
        assert (
            Literal("1", datatype=URIRef("http://www.w3.org/2001/XMLSchema#boolean")).value is False
        )
    finally:
        monkey.rdflib_bool_unpatch()
    assert Literal("1", datatype=URIRef("http://www.w3.org/2001/XMLSchema#boolean")).value is True
    assert monkey.apply_patches() is True


def test_custom_rdfs_semantics_extend_owlrl():
    reference, mirror = both("pyshacl.inference")
    assert mirror.__all__ == reference.__all__
    import owlrl.RDFSClosure

    assert issubclass(mirror.CustomRDFSSemantics, owlrl.RDFSClosure.RDFS_Semantics)
    assert mirror.CustomRDFSSemantics.one_time_rules(None) is None


def run_pre_inference(target, **options):
    class Run(compat_run_type.PySHACLRunType):
        def run(self):
            return super().run()

    with pytest.raises(NotImplementedError):
        Run().run()
    Run._run_pre_inference(target, "rdfs", **options)
    return target


def test_pre_inference_adds_the_rdfs_closure_to_a_graph():
    target = run_pre_inference(graph(DATA))
    assert (EX.a, RDF.type, EX.Super) in target
    wrapped = run_pre_inference(DataGraph.from_rdflib(graph(DATA)))
    assert (EX.a, RDF.type, EX.Super) in wrapped.impl


@pytest.mark.parametrize("destination", [None, URIRef("urn:inferred")])
def test_pre_inference_writes_a_multigraph_destination(destination):
    for wrap in (False, True):
        dataset = Dataset()
        dataset.graph(URIRef("urn:data")).parse(data=PREFIXES + DATA, format="turtle")
        target = DataGraph.from_rdflib(dataset) if wrap else dataset
        run_pre_inference(target, destination_graph_identifier=destination)
        written = dataset.graph(destination) if destination else dataset.default_graph
        assert (EX.a, RDF.type, EX.Super) in written
        assert target.default_union is True


def test_pre_inference_reports_unknown_options_and_engine_errors(monkeypatch):
    with pytest.raises(turbo.ReportableRuntimeError, match="Don't know how to do 'none'"):
        compat_run_type.PySHACLRunType._run_pre_inference(Graph(), "none")
    with pytest.raises(turbo.ReportableRuntimeError, match="Don't know how to do 'magic'"):
        compat_run_type.PySHACLRunType._run_pre_inference(Graph(), "magic")

    def broken(*args):
        raise ValueError("engine stopped")

    monkeypatch.setattr(turbo, "_prepare_data", broken)
    with pytest.raises(turbo.ReportableRuntimeError, match="Deductive Closure\nengine stopped"):
        compat_run_type.PySHACLRunType._run_pre_inference(Graph(), "rdfs", logger=None)


def test_parameters_read_the_reference_attributes():
    reference, mirror = both("pyshacl.parameter")
    shapes = graph(
        "ex:P sh:path ex:value ; sh:datatype xsd:string ; sh:order 2 ; sh:optional true ."
    )
    theirs = reference.SHACLParameter(pyshacl.ShapesGraph(shapes), EX.P)
    ours = mirror.SHACLParameter(turbo.ShapesGraph(shapes), EX.P)
    for name in ("datatype", "nodekind", "param_order", "optional", "localname"):
        assert getattr(ours, name) == getattr(theirs, name), name


@pytest.mark.needs_original(reason="rdflib-turbo graphs do not support this yet")
def test_data_graph_wraps_an_oxigraph_store_like_the_reference():
    store = ox.Store()
    store.add(
        ox.Quad(ox.NamedNode(str(EX.a)), ox.NamedNode(str(RDF.type)), ox.NamedNode(str(EX.C)))
    )
    wrapped = DataGraph(store)
    assert isinstance(wrapped, compat_ga.OxigraphDataGraph) and wrapped.is_oxigraph
    assert DataGraph.from_oxigraph_store(store).impl is store
    assert (EX.a, RDF.type, EX.C) in wrapped
    assert compat_ga.to_rdf(compat_ga.to_ox(EX.a)) == EX.a
    assert compat_ga.to_rdf(compat_ga.to_ox(Literal("x", lang="en"))) == Literal("x", lang="en")
    shapes = graph(SHAPES)
    expected = pyshacl.validate(pyshacl.graph_abstraction.DataGraph(store), shacl_graph=shapes)
    actual = turbo.validate(wrapped, shacl_graph=shapes)
    assert actual[0] is expected[0] is False
    assert isomorphic(actual[1], expected[1])


def test_from_oxigraph_store_requires_pyoxigraph(monkeypatch):
    monkeypatch.setattr(sys.modules["pyshacl_turbo.graph_abstraction"], "find_spec", lambda _: None)
    with pytest.raises(ValueError, match="pyoxigraph is not installed"):
        DataGraph.from_oxigraph_store(object())


@pytest.mark.needs_original(reason="rdflib-turbo graphs do not support this yet")
def test_data_graph_base_members_match_the_reference():
    wrapped = DataGraph.from_rdflib(graph(DATA))
    assert DataGraph.is_multigraph() is False and wrapped.is_multigraph() is False
    for member in ("default_graph", "namespace_manager"):
        with pytest.raises(NotImplementedError, match="not supported"):
            getattr(DataGraph, member).fget(wrapped)
    for call in (
        lambda: DataGraph.query(wrapped),
        lambda: DataGraph.clone(wrapped),
        lambda: DataGraph.register_custom_function(wrapped, EX.f, len, len),
    ):
        with pytest.raises(NotImplementedError, match="not supported"):
            call()
    assert DataGraph.identifier.fget(wrapped) == wrapped.impl.identifier
    assert DataGraph.default_union.fget(wrapped) is False
    dataset = Dataset()
    multi = DataGraph.from_rdflib(dataset)
    DataGraph.default_union.fset(multi, True)
    assert dataset.default_union is True and multi.default_union is True
    store = ox.Store()
    oxigraph = DataGraph(store)
    DataGraph.default_union.fset(oxigraph, True)
    assert DataGraph.default_union.fget(oxigraph) is True


def test_rdflib_data_graph_methods_take_the_reference_arguments():
    wrapped = RdfLibDataGraph(Graph().store, graph(DATA + " ex:a ex:list ( 1 2 ) ."))
    assert list(wrapped.subjects(RDF.type, [EX.C])) == [EX.a]
    assert list(wrapped.objects(EX.a, RDF.type)) == [EX.C]
    assert list(wrapped.subject_predicates(EX.C)) == [(EX.a, RDF.type)]
    assert list(wrapped.transitive_subjects(RDFS.subClassOf, EX.Super)) == [EX.Super, EX.C]
    head = wrapped.value(EX.a, EX.list)
    assert list(wrapped.items(head)) == [Literal(1), Literal(2)]
    query = "SELECT ?s WHERE { ?s a ?c }"
    assert [row.s for row in wrapped.query(query, initBindings={"c": EX.C})] == [EX.a]


def test_errors_construct_like_the_reference():
    from pyshacl import errors as reference

    for name in ("ValidationWarning", "ConstraintLoadWarning"):
        ours, theirs = getattr(turbo_errors, name)("m", "l"), getattr(reference, name)("m", "l")
        assert (str(ours), ours.args) == (str(theirs), theirs.args)
        assert repr(ours).endswith(repr(theirs).split(":", 1)[1].strip())
    path = [EX.S, EX.T]
    ours = turbo_errors.ShapeRecursionWarning(path)
    theirs = reference.ShapeRecursionWarning(path)
    assert (str(ours), ours.args) == (str(theirs), theirs.args)
    reported = turbo_errors.ShapeRecursionWarning.reported(theirs.message)
    assert str(reported) == str(theirs)


def test_cli_helpers_match_the_reference():
    from pyshacl import cli as reference

    for value in ("", "0", "f", "No", "yes", "1"):
        assert compat_cli.str_is_true(value) == reference.str_is_true(value)
    arguments = ["data.ttl", "-s", "shapes.ttl", "-i", "rdfs", "-f", "table", "--abort"]
    assert vars(compat_cli.parser.parse_args(arguments)) == vars(
        reference.parser.parse_args(arguments)
    )
    from pyshacl import cli_rules as reference_rules

    rules = ["data.ttl", "-s", "shapes.ttl", "-i", "both"]
    assert vars(compat_cli_rules.parser.parse_args(rules)) == vars(
        reference_rules.parser.parse_args(rules)
    )
    with pytest.raises(SystemExit) as stopped:
        compat_cli.parser.parse_args(["-V"])
    assert stopped.value.code == 0


@pytest.mark.parametrize("data", [DATA, DATA + " ex:a ex:p 1 ."])
@pytest.mark.parametrize("output_format", ["human", "table", "turtle"])
def test_write_validation_output_matches_the_reference(data, output_format):
    from pyshacl import cli as reference

    serialize = output_format == "turtle"
    conforms, report, text = pyshacl.validate(
        graph(data),
        shacl_graph=graph(SHAPES),
        serialize_report_graph=output_format if serialize else False,
    )
    outputs = []
    for module in (reference, compat_cli):
        args = argparse.Namespace(format=output_format, output=io.StringIO())
        module.write_validation_output(args, conforms, report, text)
        outputs.append(args.output.getvalue())
    assert outputs[0] == outputs[1]


def test_write_validation_output_writes_a_text_report_graph():
    args = argparse.Namespace(format="turtle", output=io.StringIO())
    compat_cli.write_validation_output(args, True, "<a> <b> <c> .", "")
    assert args.output.getvalue() == "<a> <b> <c> ."


def test_entrypoint_helpers_match_the_reference(capsys):
    from pyshacl import entrypoints as reference

    calls = []

    @compat_entrypoints.with_metashacl_shacl_graph_cache
    def cached():
        calls.append(cached.graph_cache)

    cached()
    cached()
    assert calls[0] is calls[1]
    assert len(calls[0]) > 100 and isinstance(calls[0], Graph)
    for module, name in ((compat_entrypoints, "dropin-ours"), (reference, "dropin-theirs")):
        logger = logging.getLogger(name)
        for _ in range(3):
            logger.addHandler(logging.NullHandler())
        module.make_default_logger(name, debug=True)
        assert logger.level == logging.DEBUG
        module.make_default_logger(name, clear_handlers=False)
        assert logger.level == logging.INFO
    assert len(logging.getLogger("dropin-ours").handlers) == len(
        logging.getLogger("dropin-theirs").handlers
    )


def test_validate_each_takes_the_reference_keywords():
    shapes = graph(SHAPES)
    results = pyshacl.validate_each([graph(DATA)], shacl_graph=shapes, max_validation_depth=None)
    mirrored = compat_entrypoints.validate_each([graph(DATA)], shacl_graph=shapes)
    assert mirrored[0][0] is results[0][0] is False
    assert isomorphic(mirrored[0][1], results[0][1])


def test_recursion_warnings_carry_the_reference_link():
    shapes = graph("ex:S sh:targetNode ex:a ; sh:node ex:S .")
    with warnings.catch_warnings(record=True) as emitted:
        warnings.simplefilter("always")
        turbo.validate(Graph(), shacl_graph=shapes)
    (warning,) = [w for w in emitted if w.category is turbo.ShapeRecursionWarning]
    assert str(warning.message).endswith(
        "For reference, see https://www.w3.org/TR/shacl/#shapes-recursion"
    )


QUERY_GRAPH = graph("ex:a ex:p 1 . ex:b ex:p 2 .")


def expected(rows, variable="o"):
    bindings = ",".join(
        f'{{"{variable}":{{"type":"literal","value":"{value}",'
        '"datatype":"http://www.w3.org/2001/XMLSchema#integer"}}'
        for value in rows
    )
    text = f'{{"head":{{"vars":["{variable}"]}},"results":{{"bindings":[{bindings}]}}}}'
    return Result.parse(StringIO(text), format="json")


@pytest.mark.parametrize(
    ("query", "rows", "variable", "log", "matches"),
    [
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [1, 2], "o", None, True),
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [1, 2], "x", None, False),
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [1, 2], "x", True, False),
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [1], "o", True, False),
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [1], "o", None, False),
        ("SELECT ?o WHERE { ?s <https://example.com/p> ?o } ORDER BY ?o", [2, 1], "o", True, False),
    ],
)
def test_check_query_result_matches_the_reference(query, rows, variable, log, matches):
    from pyshacl import validator_conformance as reference

    logger = logging.getLogger("dropin") if log else None
    ours = compat_conformance.check_query_result(
        QUERY_GRAPH, query, expected(rows, variable), logger
    )
    theirs = reference.check_query_result(QUERY_GRAPH, query, expected(rows, variable), logger)
    assert ours[0] is theirs[0] is matches
    assert (ours[1] is None) is (theirs[1] is None)


@pytest.mark.parametrize("log", [None, True])
def test_check_query_result_reports_bad_queries_and_results(log):
    logger = logging.getLogger("dropin") if log else None
    check = compat_conformance.check_query_result
    with pytest.raises(turbo.ReportableRuntimeError, match="query execution failed"):
        check(QUERY_GRAPH, "SELECT nonsense", expected([1]), logger)
    with pytest.raises(turbo.ReportableRuntimeError, match="Expected result is not"):
        check(QUERY_GRAPH, "SELECT ?o WHERE { ?s ?p ?o }", None, logger)
    with pytest.raises(turbo.ReportableRuntimeError, match="Actual result is not"):
        check(QUERY_GRAPH, "ASK { ?s ?p ?o }", expected([1]), logger)


def test_query_test_cases_and_dash_results_match_the_reference():
    from pyshacl import validator_conformance as reference

    case = graph(
        """
        ex:case a <http://datashapes.org/dash#QueryTestCase> ;
            sh:select "SELECT ?o WHERE { ?s <https://example.com/p> ?o }" ;
            <http://datashapes.org/dash#expectedResult>
              '{"head":{"vars":["o"]},"results":{"bindings":[]}}' .
        """
    )
    assert compat_conformance.evaluate_query_testcase(case, EX.case) == (
        reference.evaluate_query_testcase(case, EX.case)
    )


DASH_NS = "http://datashapes.org/dash#"


def dash_outcomes(expected_body, data=DATA, **options):
    """``check_dash_result`` through pySHACL's and through pyshacl-turbo's Validator."""
    outcomes = []
    for engine, module in ((pyshacl, None), (turbo, compat_conformance)):
        from pyshacl import validator_conformance as reference

        source = graph(data)
        wrapped = (
            pyshacl.graph_abstraction.DataGraph.from_rdflib(source)
            if engine is pyshacl
            else DataGraph.from_rdflib(source)
        )
        validator = engine.Validator(wrapped, shacl_graph=graph(SHAPES), options=dict(options))
        _, report, _ = validator.run()
        expected_graph = graph(expected_body)
        check = (module or reference).check_dash_result
        outcomes.append(check(validator, report, expected_graph))
    return outcomes


@pytest.mark.parametrize(
    "body",
    [
        (
            f"ex:t a <{DASH_NS}GraphValidationTestCase> ; <{DASH_NS}expectedResult> [ "
            "a sh:ValidationReport ; sh:conforms false ; sh:result [ sh:focusNode ex:a ] ] ."
        ),
        (
            f"ex:t a <{DASH_NS}InferencingTestCase> ; <{DASH_NS}expectedResult> "
            "[ rdf:subject ex:a ; rdf:predicate rdf:type ; rdf:object ex:Super ] ."
        ),
        (
            f"ex:t a <{DASH_NS}InferencingTestCase> ; <{DASH_NS}expectedResult> "
            "[ rdf:subject ex:a ; rdf:predicate rdf:type ; rdf:object ex:Other ] ."
        ),
    ],
)
def test_dash_results_match_the_reference(body):
    body = "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> . " + body
    ours, theirs = dash_outcomes(body, inference="rdfs")[::-1]
    assert ours == theirs


def test_dash_inferencing_reads_each_named_graph():
    dataset = Dataset()
    dataset.graph(URIRef("urn:data")).parse(data=PREFIXES + DATA, format="turtle")
    validator = turbo.Validator(
        DataGraph.from_rdflib(dataset), shacl_graph=graph(SHAPES), options={"inference": "rdfs"}
    )
    _, report, _ = validator.run()
    expected_graph = Dataset()
    expected_graph.parse(
        data=PREFIXES
        + "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> . "
        + f"ex:t a <{DASH_NS}InferencingTestCase> ; <{DASH_NS}expectedResult> "
        + "[ rdf:subject ex:a ; rdf:predicate rdf:type ; rdf:object ex:C ] , "
        + "[ rdf:subject ex:a ; rdf:predicate ex:label ; rdf:object 'x' ] .",
        format="turtle",
    )
    assert compat_conformance.check_dash_result(validator, report, expected_graph) is True
    assert expected_graph.default_union is False
    missing = graph(
        "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> . "
        f"ex:t a <{DASH_NS}InferencingTestCase> ; <{DASH_NS}expectedResult> "
        "[ rdf:subject ex:a ; rdf:predicate rdf:type ; rdf:object ex:Nothing ] ."
    )
    assert compat_conformance.check_dash_result(validator, report, missing) is False
    dataset.graph(URIRef("urn:more")).add((EX.b, RDF.type, EX.C))
    assert compat_conformance.check_dash_result(validator, report, missing) is False
    plain = types.SimpleNamespace(target_graph=graph(DATA))
    assert compat_conformance.check_dash_result(plain, report, missing) is False


def test_dash_function_and_query_cases_run_natively():
    validator = turbo.Validator(DataGraph.from_rdflib(graph(DATA)), shacl_graph=graph(SHAPES))
    _, report, _ = validator.run()
    expected_graph = graph(
        f"""
        ex:f a <{DASH_NS}FunctionTestCase> ; <{DASH_NS}expression> "1 + 1" ;
            <{DASH_NS}expectedResult> 2 .
        ex:q a <{DASH_NS}QueryTestCase> ;
            sh:select "SELECT ?o WHERE {{ ?s <https://example.com/nothing> ?o }}" ;
            <{DASH_NS}expectedResult> '{{"head":{{"vars":["o"]}},"results":{{"bindings":[]}}}}' .
        ex:bad a <{DASH_NS}QueryTestCase> ; sh:select "SELECT nonsense" ;
            <{DASH_NS}expectedResult> '{{"head":{{"vars":["o"]}},"results":{{"bindings":[]}}}}' .
        """
    )
    assert compat_conformance.check_dash_result(validator, report, expected_graph) is False
    expected_graph.remove((EX.bad, None, None))
    assert compat_conformance.check_dash_result(validator, report, expected_graph) is True


def test_dash_results_reject_unusable_expected_graphs():
    validator = turbo.Validator(DataGraph.from_rdflib(graph(DATA)), shacl_graph=graph(SHAPES))
    _, report, _ = validator.run()
    check = compat_conformance.check_dash_result
    with pytest.raises(turbo.ReportableRuntimeError, match="does not have a GraphValidation"):
        check(validator, report, Graph())
    with pytest.raises(turbo.ReportableRuntimeError, match="does not have an expectedResult"):
        check(validator, report, graph(f"ex:t a <{DASH_NS}GraphValidationTestCase> ."))
    literal_case = Graph()
    literal_case.add((Literal("x"), RDF.type, URIRef(DASH_NS + "QueryTestCase")))
    with pytest.raises(turbo.ReportableRuntimeError, match="got literal"):
        check(validator, report, literal_case)


def test_report_comparisons_match_the_reference():
    from pyshacl import validator_conformance as reference

    _, report, _ = pyshacl.validate(graph(DATA), shacl_graph=graph(SHAPES))
    expected_report = graph(
        """
        [] a sh:ValidationReport ; sh:conforms false ;
            sh:result [ sh:focusNode ex:a ; sh:resultPath ex:p ; sh:resultMessage "m" ] .
        """
    )
    root = expected_report.value(
        None, RDF.type, URIRef("http://www.w3.org/ns/shacl#ValidationReport")
    )
    log = logging.getLogger("dropin")
    outcomes = set()
    for module in (reference, compat_conformance):
        expected_copy = Graph() + expected_report
        report_copy = Graph() + report
        outcomes.add(module.compare_validation_reports(report_copy, expected_copy, root, log))
    assert len(outcomes) == 1
    triple = BNode()
    expected_graph = Graph()
    expected_graph.add((triple, RDF.subject, EX.a))
    expected_graph.add((triple, RDF.predicate, RDF.type))
    expected_graph.add((triple, RDF.object, EX.C))
    data = graph(DATA)
    assert compat_conformance.compare_inferencing_reports(
        data, expected_graph, [triple]
    ) == reference.compare_inferencing_reports(data, expected_graph, [triple])
    assert compat_conformance.clean_validation_reports(Graph(), EX.a, Graph(), EX.b) is True


@pytest.mark.usefixtures("without_http_components")
def test_the_http_server_module_needs_its_optional_components():
    with pytest.raises(RuntimeError, match="HTTP server components are not installed"):
        importlib.import_module("pyshacl_turbo.compat.sh_http")
