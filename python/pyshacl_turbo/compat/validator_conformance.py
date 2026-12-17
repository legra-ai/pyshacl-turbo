"""``pyshacl.validator_conformance``: SHT and DASH expected-result checks.

The SHT comparison unfolds both report descriptions into trees, so a blank
node shared by several results (one shape's ``sh:path``) equals separate
copies in the expected graph, as in pySHACL. It is stricter than pySHACL's
focus/value/path keys: every retained field and multiplicity must match.
"""

import logging
from collections import Counter
from io import StringIO

from rdflib import BNode, Namespace, URIRef
from rdflib.graph import Dataset, Graph
from rdflib.namespace import RDF, RDFS, SH
from rdflib.query import Result
from rdflib.term import Node

from pyshacl_turbo import _native
from pyshacl_turbo._native import ValidationFailure
from pyshacl_turbo.compat._report_comparison import (
    clean_validation_reports,
    compare_inferencing_reports,
    compare_validation_reports,
)
from pyshacl_turbo.conformance import (
    DASH,
    check_function_cases,
    extract_query_and_expected_result,
)
from pyshacl_turbo.errors import ReportableRuntimeError
from pyshacl_turbo.rdf import input_graph

SHT = Namespace("http://www.w3.org/ns/shacl-test#")


class ReportTree:
    """A report description unfolded through blank nodes into a comparable value."""

    def __init__(self, graph: Graph, *, messages: bool, details: bool) -> None:
        self.graph = graph
        self.messages = messages
        self.details = details

    def _kept(self, predicate: Node, value: Node) -> bool:
        if predicate == RDF.type and value == RDFS.Resource:
            return False
        if predicate == SH.resultMessage:
            return self.messages
        return predicate != SH.detail or self.details

    def unfold(self, node: Node, path: frozenset[Node] = frozenset()) -> object:
        if not isinstance(node, BNode):
            return node
        if node in path:
            raise ReportableRuntimeError("Cannot compare a cyclic blank-node report description")
        inner = path | {node}
        edges = Counter(
            (predicate, self.unfold(value, inner))
            for _, predicate, value in self.graph.triples((node, None, None))
            if self._kept(predicate, value)
        )
        return frozenset(edges.items())


def compare_sht_report(report: Graph, expected: Graph, expected_root: URIRef | BNode) -> bool:
    """True when the report's unfolded description equals the expected result's."""
    actual_root = report.value(None, RDF.type, SH.ValidationReport, any=False)
    if actual_root is None or report.value(actual_root, SH.conforms) is None:
        raise ReportableRuntimeError("The validation report must declare sh:conforms")
    results = list(expected.objects(expected_root, SH.result))
    messages = any(expected.value(node, SH.resultMessage) is not None for node in results)
    details = any(expected.value(node, SH.detail) is not None for node in results)
    actual = ReportTree(report, messages=messages, details=details).unfold(actual_root)
    wanted = ReportTree(expected, messages=messages, details=details).unfold(expected_root)
    return actual == wanted


def _select(query_graph, query_str):
    snapshot = input_graph(query_graph)
    return Result.parse(
        StringIO(_native.query(snapshot.source, snapshot.format, query_str)), format="json"
    )


def check_query_result(query_graph, query_str, expected_result, log=None):
    """Run a SELECT query natively and compare it with ``expected_result``, as pySHACL does.

    Returns ``(matches, message)``; the message describes the first difference.
    """
    try:
        actual_result = _select(query_graph, query_str)
    except (ValueError, RuntimeError) as error:
        if log:
            log.error(f"SPARQL query execution failed: {error}")
        raise ReportableRuntimeError(
            f"QueryTestCase SPARQL query execution failed: {error}"
        ) from error
    if not (isinstance(expected_result, Result) and expected_result.type == "SELECT"):
        if log:
            log.error("Expected result is not a rdflib.query.Result of type SELECT.")
        raise ReportableRuntimeError("Expected result is not a rdflib.query.Result of type SELECT.")
    if actual_result.type != "SELECT":
        if log:
            log.error("Actual result is not a rdflib.query.Result of type SELECT.")
        raise ReportableRuntimeError("Actual result is not a rdflib.query.Result of type SELECT.")
    actual_vars = set(actual_result.vars or ())
    expected_vars = set(expected_result.vars or ())
    if actual_vars != expected_vars:
        message = (
            "SPARQL result variable lists differ: expected "
            + f"{', '.join(var.n3() for var in expected_vars)}, "
            + f"got {', '.join(var.n3() for var in actual_vars)}."
        )
        if log:
            log.error(message)
        return False, message
    if len(actual_result) != len(expected_result) and log:
        # pySHACL returns here only when it has a logger; otherwise the rows differ below.
        message = (
            f"SPARQL result length mismatch: expected {len(expected_result)}, "
            f"got {len(actual_result)}."
        )
        log.error(message)
        return False, message
    expected_rows = [row.asdict() for row in expected_result]
    actual_rows = [row.asdict() for row in actual_result]
    if expected_rows != actual_rows:
        message = (
            "SPARQL SELECT result rows differ.\n"
            f"Expected rows: {expected_rows}\nActual rows: {actual_rows}"
        )
        if log:
            log.error(message)
        return False, message
    return True, None


def evaluate_query_testcase(query_graph, test_case, log=None):
    """Check one DASH QueryTestCase in ``query_graph``; returns ``(matches, message)``."""
    query_str, expected_result = extract_query_and_expected_result(test_case, query_graph, log)
    return check_query_result(query_graph, query_str, expected_result, log=log)


def check_dash_result(validator, report_graph, expected_result_graph, log=None):
    """Check a DASH test graph's expected results against ``validator``'s run, as pySHACL does.

    Validation reports compare by focus node, value and path; inferencing cases read
    ``validator.target_graph``; query cases run natively. Function cases evaluate the
    SHACL function natively instead of through pySHACL's Python function objects.
    """
    log = log or logging.getLogger(__name__)
    was_default_union = None
    if isinstance(expected_result_graph, Dataset):
        was_default_union = expected_result_graph.default_union
        expected_result_graph.default_union = True
    results = [
        _graph_validation_result(report_graph, expected_result_graph, log),
        _inferencing_result(validator, expected_result_graph),
        _function_result(expected_result_graph),
        _query_result(expected_result_graph, log),
    ]
    if was_default_union is not None:
        expected_result_graph.default_union = was_default_union
    if all(result is None for result in results):
        raise ReportableRuntimeError(
            "Cannot check the expected result, the given expected result graph does not have a "
            "GraphValidationTestCase, InferencingTestCase, FunctionTestCase, or QueryTestCase."
        )
    return all(result is None or result for result in results)


def _expected_results(graph, case, kind):
    results = set(graph.objects(case, DASH.expectedResult))
    if not results:
        raise ReportableRuntimeError(
            f"Cannot check the expected result, the given {kind} does not have an expectedResult."
        )
    return results


def _graph_validation_result(report_graph, expected_graph, log):
    cases = set(expected_graph.subjects(RDF.type, DASH.GraphValidationTestCase))
    if not cases:
        return None
    expected = next(
        iter(_expected_results(expected_graph, next(iter(cases)), "GraphValidationTestCase"))
    )
    return compare_validation_reports(report_graph, expected_graph, expected, log)


def _inferencing_result(validator, expected_graph):
    cases = set(expected_graph.subjects(RDF.type, DASH.InferencingTestCase))
    if not cases:
        return None
    data_graph = validator.target_graph
    was_union = None
    named_graphs = [data_graph]
    if isinstance(data_graph, Dataset):
        named_graphs = list(data_graph.graphs()) or [data_graph]
        was_union = data_graph.default_union
        data_graph.default_union = True
    result = True
    for case in cases:
        expected = _expected_results(expected_graph, case, "InferencingTestCase")
        found = any(compare_inferencing_reports(g, expected_graph, expected) for g in named_graphs)
        if not found and len(named_graphs) > 1:
            found = compare_inferencing_reports(data_graph, expected_graph, expected)
        result = result and found
    if was_union is not None:
        data_graph.default_union = was_union
    return result


def _function_result(expected_graph):
    checks = check_function_cases(expected_graph)
    return all(checks) if checks else None


def _query_result(expected_graph, log):
    cases = set(expected_graph.subjects(RDF.type, DASH.QueryTestCase))
    if not cases:
        return None
    result = True
    for case in cases:
        if not isinstance(case, (URIRef, BNode)):
            raise ReportableRuntimeError(
                f"Graph Query Test Case must be a URI or BNode, got literal: {case}"
            )
        try:
            matches, _ = evaluate_query_testcase(expected_graph, case, log)
        except (ValueError, RuntimeError, KeyError, TypeError) as error:
            log.error(f"QueryTestCase failed: {error}")
            matches = False
        result = result and matches
    return result


def check_sht_result(
    report_graph: Graph | ValidationFailure,
    sht_graph: Graph,
    sht_result_node: URIRef | BNode,
    log: logging.Logger | None = None,
) -> bool:
    """Check one W3C SHACL test-suite outcome, accepting an expected sht:Failure."""
    log = log or logging.getLogger(__name__)
    expected_failure = sht_result_node == SHT.Failure
    if isinstance(report_graph, ValidationFailure):
        if not expected_failure:
            log.error("Validation failed, but the SHT entry does not expect a failure.")
        return expected_failure
    if expected_failure:
        log.error("SHT expects a validation failure, but validation produced a report.")
        return False
    if SH.ValidationReport not in set(sht_graph.objects(sht_result_node, RDF.type)):
        raise ReportableRuntimeError("SHT expected result must have type sh:ValidationReport")
    return compare_sht_report(report_graph, sht_graph, sht_result_node)


__all__ = [
    "DASH",
    "SHT",
    "check_dash_result",
    "check_query_result",
    "check_sht_result",
    "clean_validation_reports",
    "compare_inferencing_reports",
    "compare_sht_report",
    "compare_validation_reports",
    "evaluate_query_testcase",
    "extract_query_and_expected_result",
]
