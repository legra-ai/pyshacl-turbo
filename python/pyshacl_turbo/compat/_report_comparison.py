# Ported from pySHACL 0.40.2, pyshacl/validator_conformance.py (clean_validation_reports,
# compare_validation_reports and compare_inferencing_reports). Copyright the pySHACL
# authors; Apache License 2.0, see pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports
# point at pyshacl_turbo.compat; the function bodies are unchanged.
"""pySHACL's report and inferencing comparison helpers for expected-result tests."""

import logging
from typing import Any, Dict, List, Set, Tuple, Union

from rdflib import BNode, Literal

from pyshacl_turbo.compat.consts import (
    RDF_object,
    RDF_predicate,
    RDF_subject,
    RDF_type,
    RDFS_Resource,
    SH_conforms,
    SH_detail,
    SH_focusNode,
    SH_result,
    SH_resultMessage,
    SH_resultPath,
    SH_ValidationReport,
    SH_value,
)
from pyshacl_turbo.compat.pytypes import GraphLike
from pyshacl_turbo.compat.rdfutil import compare_blank_node, order_graph_literal, stringify_node
from pyshacl_turbo.errors import ReportableRuntimeError


def clean_validation_reports(actual_graph, actual_report, expected_graph, expected_report):
    # remove rdfs-added stuff
    # remove resultMessage if expected_report does not include result_message
    # remove sh:detail if expected_report does not include details
    # expected_graph.remove((expected_report, RDF_type, RDFS_Resource))
    # actual_graph.remove((actual_report, RDF_type, RDFS_Resource))
    expected_graph.remove((None, RDF_type, RDFS_Resource))
    actual_graph.remove((None, RDF_type, RDFS_Resource))
    expected_results = list(expected_graph.objects(expected_report, SH_result))
    actual_results = list(actual_graph.objects(actual_report, SH_result))
    er_has_messages = None
    er_has_details = False
    for er in expected_results:
        expected_graph.remove((er, RDF_type, RDFS_Resource))
        er_has_messages = list(expected_graph.objects(er, SH_resultMessage))
        er_has_details = er_has_details or expected_graph.value(er, SH_detail) is not None
        # sourceShapes = list(expected_graph.objects(er, SH_sourceShape))
        # for s in sourceShapes:
        #     expected_graph.remove((s, RDF_type, RDFS_Resource))
        # resultPaths = list(expected_graph.objects(er, SH_resultPath))
        # for r in resultPaths:
        #     expected_graph.remove((r, RDF_type, RDFS_Resource))
        # sourceConstraints = list(expected_graph.objects(er, SH_sourceConstraint))
        # for s in sourceConstraints:
        #     expected_graph.remove((s, RDF_type, RDFS_Resource))
    if er_has_messages and len(er_has_messages) > 0:
        # keep messages in actual
        pass
    else:
        for ar in actual_results:
            actual_graph.remove((ar, SH_resultMessage, None))
    if not er_has_details:
        # If no expected result had details, remove all details from actual
        for ar in actual_results:
            for detail in actual_graph.objects(ar, SH_detail):
                actual_graph -= actual_graph.cbd(detail)
                actual_graph.remove((ar, SH_detail, detail))
    return True


def compare_validation_reports(
    report_graph: GraphLike, expected_graph: GraphLike, expected_result, log: logging.Logger
):
    expected_conforms_i = expected_graph.objects(expected_result, SH_conforms)
    expected_conforms = set(expected_conforms_i)
    if len(expected_conforms) < 1:  # pragma: no cover
        raise ReportableRuntimeError(
            "Cannot check the expected result, the given expectedResult does not have an sh:conforms."
        )
    expected_conform = next(iter(expected_conforms))
    expected_result_nodes_i = expected_graph.objects(expected_result, SH_result)
    expected_result_nodes = list(expected_result_nodes_i)
    expected_result_node_count = len(expected_result_nodes)

    validation_reports = report_graph.subjects(RDF_type, SH_ValidationReport)
    validation_reports_set = set(validation_reports)
    if len(validation_reports_set) < 1:  # pragma: no cover
        raise ReportableRuntimeError(
            "Cannot check the validation report, the report graph does not contain a ValidationReport"
        )
    validation_report = next(iter(validation_reports_set))
    clean_validation_reports(report_graph, validation_report, expected_graph, expected_result)
    eq = compare_blank_node(report_graph, validation_report, expected_graph, expected_result)
    if eq != 0:
        return False
    report_conforms_i = report_graph.objects(validation_report, SH_conforms)
    report_conforms = set(report_conforms_i)
    if len(report_conforms) < 1:  # pragma: no cover
        raise ReportableRuntimeError(
            "Cannot check the validation report, the report graph does not have an sh:conforms."
        )
    report_conform = next(iter(report_conforms))

    if (
        isinstance(expected_conform, Literal)
        and isinstance(report_conform, Literal)
        and bool(expected_conform.value) != bool(report_conform.value)
    ):
        # TODO:coverage: write a test for this
        log.error(
            "Expected Result Conforms value is different from Validation Report's Conforms value."
        )
        return False

    report_result_nodes_i = report_graph.objects(validation_report, SH_result)
    report_result_nodes = list(report_result_nodes_i)
    report_result_node_count = len(report_result_nodes)

    if expected_result_node_count != report_result_node_count:
        # TODO:coverage: write a test for this
        log.error(
            "Number of expected result's sh:result entries is different from Validation Report's sh:result entries.\n"
            "Expected {}, got {}.".format(expected_result_node_count, report_result_node_count)
        )
        return False

    expected_results_dict: Dict[Tuple[str, str, str], Any] = {}
    report_results_dict: Dict[Tuple[str, str, str], Any] = {}
    for result_nodes, result_graph, dest_dict in (
        (expected_result_nodes, expected_graph, expected_results_dict),
        (report_result_nodes, report_graph, report_results_dict),
    ):
        for result in result_nodes:
            result_focus_i = result_graph.objects(result, SH_focusNode)
            result_focus_list = list(result_focus_i)
            if len(result_focus_list) > 0:
                f_node = result_focus_list[0]
                if isinstance(f_node, Literal):
                    result_focus = str(f_node)
                elif isinstance(f_node, BNode):
                    # result_value = "_:" + str(v_node)
                    # Can't compare BNodes because they are
                    # different in the shapes graph than the data graph
                    result_focus = "BNode"
                else:
                    result_focus = stringify_node(result_graph, f_node)
            else:
                result_focus = ""
            result_value_i = result_graph.objects(result, SH_value)
            result_value_list = list(result_value_i)
            if len(result_value_list) > 0:
                v_node = result_value_list[0]
                if isinstance(v_node, Literal):
                    result_value = str(v_node)
                elif isinstance(v_node, BNode):
                    # result_value = "_:" + str(v_node)
                    # Can't compare BNodes because they are
                    # different in the shapes graph than the data graph
                    result_value = "BNode"
                else:
                    result_value = stringify_node(result_graph, v_node)
            else:
                result_value = ""
            result_path_i = result_graph.objects(result, SH_resultPath)
            result_path_list = list(result_path_i)
            if len(result_path_list) > 0:
                result_path = stringify_node(result_graph, result_path_list[0])
            else:
                result_path = ""
            dest_dict[(result_focus, result_value, result_path)] = result
    not_found_results = 0
    for expected_focus, expected_value, expected_path in expected_results_dict.keys():
        if (expected_focus, expected_value, expected_path) not in report_results_dict:
            log.error(
                "Expected result not found in Validation Report.\nExpected focus: {}, value: {}, path: {}.".format(
                    expected_focus, expected_value, expected_path
                )
            )
            not_found_results += 1
    if not_found_results > 0:
        return False
    return True


def compare_inferencing_reports(
    data_graph: GraphLike, expected_graph: GraphLike, expected_results: Union[List, Set]
):
    all_good = True
    for expected_result in expected_results:
        expected_objects = set(expected_graph.objects(expected_result, RDF_object))
        if len(expected_objects) < 1:
            raise ReportableRuntimeError(
                "Cannot check the expected result, the given expectedResult does not have an rdf:object."
            )
        expected_object = next(iter(expected_objects))
        expected_subjects = set(expected_graph.objects(expected_result, RDF_subject))
        if len(expected_subjects) < 1:
            raise ReportableRuntimeError(
                "Cannot check the expected result, the given expectedResult does not have an rdf:subject."
            )
        expected_subject = next(iter(expected_subjects))
        expected_predicates = set(expected_graph.objects(expected_result, RDF_predicate))
        if len(expected_predicates) < 1:
            raise ReportableRuntimeError(
                "Cannot check the expected result, the given expectedResult does not have an rdf:predicate."
            )
        expected_predicate = next(iter(expected_predicates))
        if isinstance(expected_object, Literal):
            found_objs = set(data_graph.objects(expected_subject, expected_predicate))
            if len(found_objs) < 1:
                all_good = False
                print(
                    "Found no sub/pred matching {} {}".format(expected_subject, expected_predicate)
                )
                continue
            found = False
            for o in found_objs:
                if isinstance(o, Literal):
                    found = 0 == order_graph_literal(expected_graph, expected_object, data_graph, o)
                    if found:
                        break
            if not found:
                print(
                    "Found no sub/pred/obj matching {} {} {}".format(
                        expected_subject, expected_predicate, expected_object
                    )
                )
            all_good = all_good and found
            continue

        elif isinstance(expected_object, BNode):
            found_objs = set(data_graph.objects(expected_subject, expected_predicate))
            if len(found_objs) < 1:
                all_good = False
                print(
                    "Found no sub/pred matching {} {}".format(expected_subject, expected_predicate)
                )
                continue
            found = False
            for o in found_objs:
                if isinstance(o, BNode):
                    found = 0 == compare_blank_node(expected_graph, expected_object, data_graph, o)
                    if found:
                        break
            if not found:
                print(
                    "Found no sub/pred/obj matching {} {} {}".format(
                        expected_subject, expected_predicate, expected_object
                    )
                )
            all_good = all_good and found
            continue
        else:
            found_triples = set(
                data_graph.triples((expected_subject, expected_predicate, expected_object))
            )
            if len(found_triples) < 1:
                all_good = False

    return all_good
