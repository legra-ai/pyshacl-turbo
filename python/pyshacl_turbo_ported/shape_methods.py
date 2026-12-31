# Ported from pySHACL 0.40.2, pyshacl/shape.py (Shape methods that read RDF; none validates).
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
import itertools
from time import perf_counter
from typing import Dict, Set, Type, Union

from rdflib import URIRef

# Changed in the port: load() keeps a fork, and other threads, from a module that is half loaded.
from pyshacl_turbo._loading import load
from pyshacl_turbo.errors import ReportableRuntimeError, ShapeLoadError
from pyshacl_turbo_ported.consts import (
    RDF_type,
    SH_jsFunctionName,
    SH_JSTarget,
    SH_JSTargetType,
    SH_select,
    SH_SPARQLTarget,
    SH_SPARQLTargetType,
    SH_target,
)

RDFNode = Union[URIRef, "rdflib.BNode", "rdflib.Literal"]
NO_TARGET = URIRef("urn:pyshacl-turbo:no-target")
"""In a query, a target that the shape doesn't have; no data has it."""


def _helpers():
    # Changed in the port: the helpers import pyshacl.errors, which imports this
    # package's Shape, so they load on first use instead of at import.
    load("pyshacl_turbo_ported.helper.expression_helper")
    load("pyshacl_turbo_ported.helper.path_helper")
    from pyshacl_turbo_ported.helper import get_query_helper_cls
    from pyshacl_turbo_ported.helper.expression_helper import value_nodes_from_path
    from pyshacl_turbo_ported.helper.path_helper import shacl_path_to_sparql_path

    return get_query_helper_cls, value_nodes_from_path, shacl_path_to_sparql_path


class ShapeMethods:
    """pySHACL's target, value-node and custom-constraint lookups for a Shape."""

    __slots__ = ()

    def advanced_target(self):
        custom_targets = set(self.sg.objects(self.node, SH_target))
        result_set = dict()
        if self.sg.js_enabled:
            use_JSTarget: Union[bool, Type] = True
        else:
            use_JSTarget = False

        for c in custom_targets:
            ct = dict()
            selects = list(self.sg.objects(c, SH_select))
            has_select = len(selects) > 0
            fn_names = list(self.sg.objects(c, SH_jsFunctionName))
            has_fnname = len(fn_names) > 0
            is_types = set(self.sg.objects(c, RDF_type))
            if has_select or (SH_SPARQLTarget in is_types):
                ct["type"] = SH_SPARQLTarget
                SPARQLQueryHelper = _helpers()[0]()
                qh = SPARQLQueryHelper(self, c, selects[0], deactivated=self._deactivated)
                qh.collect_prefixes()
                ct["qh"] = qh
            elif has_fnname or (SH_JSTarget in is_types):
                if use_JSTarget:
                    # Changed in the port: the lazy JSTarget import is cached on pyshacl.shape.
                    load("pyshacl_turbo.compat.shape")
                    from pyshacl_turbo.compat.shape import module

                    JST = getattr(module, "JSTarget", None)
                    if not JST:
                        # Lazy-import JS-Target to prevent RDFLib import error
                        load("pyshacl_turbo_ported.extras.js.target")
                        from pyshacl_turbo_ported.extras.js.target import JSTarget as JST

                        setattr(module, "JSTarget", JST)
                    ct["type"] = SH_JSTarget
                    ct["targeter"] = JST(self.sg, c)
                else:
                    #  Found JSTarget, but JS is not enabled in PySHACL. Ignore this target.
                    pass
            else:
                found_tt = None
                for t in is_types:
                    try:
                        found_tt = self.sg.get_shacl_target_type(t)
                        break
                    except LookupError:
                        continue
                if not found_tt:
                    msg = "None of these types match a TargetType: {}".format(" ".join(is_types))
                    raise ShapeLoadError(msg, "https://www.w3.org/TR/shacl-af/#SPARQLTargetType")
                bound_tt = found_tt.bind(self, c)
                ct["type"] = bound_tt.shacl_constraint_class()
                if ct["type"] == SH_SPARQLTargetType:
                    ct["qt"] = bound_tt
                elif ct["type"] == SH_JSTargetType:
                    ct["targeter"] = bound_tt
            result_set[c] = ct
        return result_set

    def make_focus_nodes_sparql_values(
        cls,
        target_classes_s: Set,
        implicit_classes_s: Set,
        target_objects_of_s: Set,
        target_subjects_of_s: Set,
    ):
        init_bindings = {}
        values_keys = []
        values_vals = []
        if len(target_classes_s) > 1:
            values_keys.append("$targetClass")
            values_vals.append(list(target_classes_s))
        else:
            init_bindings["targetClass"] = (
                next(iter(target_classes_s)) if len(target_classes_s) > 0 else "UNDEF"
            )
        if len(implicit_classes_s) > 1:
            values_keys.append("$implicitClass")
            values_vals.append(list(implicit_classes_s))
        else:
            init_bindings["implicitClass"] = (
                next(iter(implicit_classes_s)) if len(implicit_classes_s) > 0 else "UNDEF"
            )
        if len(target_subjects_of_s) > 1:
            values_keys.append("$targetSubjectsOf")
            values_vals.append(list(target_subjects_of_s))
        else:
            init_bindings["targetSubjectsOf"] = (
                next(iter(target_subjects_of_s)) if len(target_subjects_of_s) > 0 else "UNDEF"
            )
        if len(target_objects_of_s) > 1:
            values_keys.append("$targetObjectsOf")
            values_vals.append(list(target_objects_of_s))
        else:
            init_bindings["targetObjectsOf"] = (
                next(iter(target_objects_of_s)) if len(target_objects_of_s) > 0 else "UNDEF"
            )
        if len(values_keys) < 1:
            return "", init_bindings
        else:
            values_clause = f"VALUES ({' '.join(values_keys)}) {{\n"
            product = itertools.product(*values_vals)
            for p in product:
                values_clause += f"\t( {' '.join(p_x.n3() for p_x in p)} )\n"
            values_clause += "}"
            return values_clause, init_bindings

    def focus_nodes_sparql(self, data_graph, debug=False):
        """
        The set of focus nodes for a shape may be identified as follows:

        specified in a shape using target declarations
        specified in any constraint that references a shape in parameters of shape-expecting constraint parameters (e.g. sh:node)
        specified as explicit input to the SHACL processor for validating a specific RDF term against a shape
        :return:
        """
        t1 = 0.0
        if debug:
            t1 = perf_counter()
        (target_nodes, target_classes, implicit_classes, target_objects_of, target_subjects_of) = (
            self.target()
        )
        if self._advanced:
            advanced_targets = self.advanced_target()
        else:
            advanced_targets = False
        found_node_targets = set()
        target_nodes = set(target_nodes)
        target_classes = set(target_classes)
        implicit_classes = set(implicit_classes)
        target_objects_of = set(target_objects_of)
        target_subjects_of = set(target_subjects_of)
        if all(
            (
                advanced_targets is False,
                len(target_nodes) < 1,
                len(target_classes) < 1,
                len(implicit_classes) < 1,
                len(target_objects_of) < 1,
                len(target_subjects_of) < 1,
            )
        ):
            return found_node_targets

        found_node_targets.update(target_nodes)
        if (
            advanced_targets is False
            and len(target_classes) < 1
            and len(implicit_classes) < 1
            and len(target_objects_of) < 1
            and len(target_subjects_of) < 1
        ):
            return found_node_targets
        if (
            len(target_classes) > 0
            or len(implicit_classes) > 0
            or len(target_objects_of) > 0
            or len(target_subjects_of) > 0
        ):
            focus_query = """\
            SELECT ?targetClass_F ?targetSubjectsOf_F ?targetObjectsOf_F WHERE {
                {VALUES_CLAUSE}
                OPTIONAL { {
                ?targetClass_F rdf:type/rdfs:subClassOf* $targetClass .
                } UNION {
                ?targetClass_F rdf:type/rdfs:subClassOf* $implicitClass .
                }. }
                OPTIONAL { ?targetSubjectsOf_F $targetSubjectsOf ?anyA . }
                OPTIONAL {?anyB $targetObjectsOf ?targetObjectsOf_F . }
            }
            """
            values_clause, init_bindings = self.make_focus_nodes_sparql_values(
                target_classes, implicit_classes, target_objects_of, target_subjects_of
            )
            # Changed in the port: pySHACL gives the plain text "UNDEF" for a target that the
            # shape doesn't have. RDFLib finds nothing for it, and rdflib-turbo takes only terms.
            init_bindings = {
                name: NO_TARGET if value == "UNDEF" else value
                for name, value in init_bindings.items()
            }
            new_query = focus_query.replace("{VALUES_CLAUSE}", values_clause)
            try:
                resp = data_graph.query(new_query, initBindings=init_bindings)
            except Exception as e:
                print(new_query)
                raise e
            if len(resp) > 0:
                for result_set in resp:
                    target_class_f, target_subjects_of_f, target_objects_of_f = result_set
                    if target_class_f is not None and target_class_f != "UNDEF":
                        found_node_targets.add(target_class_f)
                    if target_subjects_of_f is not None and target_subjects_of_f != "UNDEF":
                        found_node_targets.add(target_subjects_of_f)
                    if target_objects_of_f is not None and target_objects_of_f != "UNDEF":
                        found_node_targets.add(target_objects_of_f)
        if advanced_targets:
            for at_node, at in advanced_targets.items():
                if at["type"] == SH_SPARQLTarget:
                    qh = at["qh"]
                    select = qh.apply_prefixes(qh.select_text)
                    results = data_graph.query(select, initBindings=None)
                    if not results or len(results.bindings) < 1:
                        continue
                    for r in results:
                        t = r["this"]
                        found_node_targets.add(t)
                elif at["type"] in (SH_JSTarget, SH_JSTargetType):
                    raise ReportableRuntimeError(
                        "SHACL Advanced Targets with JSTargets are not yet implemented in SPARQL Remote Graph Mode."
                    )
                else:
                    results = at["qt"].find_targets(data_graph)
                    if not results or len(results.bindings) < 1:
                        continue
                    for r in results:
                        t = r["this"]
                        found_node_targets.add(t)
        if debug:
            t2 = perf_counter()
            elapsed = t2 - t1
            self.logger.debug(f"Milliseconds to find focus nodes: {elapsed * 1000.0:.3f}ms")
        return found_node_targets

    def value_nodes(self, target_graph, focus, sparql_mode: bool = False, debug: bool = False):
        """
        For each focus node, you can get a set of value nodes.
        For a Node Shape, each focus node has just one value node,
            which is just the focus_node
        :param target_graph:
        :param focus:
        :param sparql_mode:
        :type sparql_mode: bool
        :param debug:
        :type debug: bool
        :return:
        """
        t1 = 0.0
        if debug:
            t1 = perf_counter()
        if not isinstance(focus, (tuple, list, set)):
            focus = [focus]
        if not self.is_property_shape:
            if debug:
                t2 = perf_counter()
                elapsed = t2 - t1
                self.logger.debug(
                    f"Milliseconds to find value nodes for focus nodes: {elapsed * 1000.0:.3f}ms"
                )
            return {f: set((f,)) for f in focus}
        path_val = self.path()

        focus_dict: Dict[RDFNode, Set[RDFNode]] = {}
        if sparql_mode:
            # Shortcut for simple URI path, path rewriting and everything else
            if isinstance(path_val, URIRef):
                sparql_path = path_val.n3(namespace_manager=target_graph.namespace_manager)
            else:
                prefixes = dict(target_graph.namespace_manager.namespaces())
                sparql_path = _helpers()[2](self.sg, path_val, prefixes=prefixes)
            values_query = f"SELECT {' '.join(f'?v{i}' for i, _ in enumerate(focus))} WHERE {{\n"
            init_bindings = {}
            for i, f in enumerate(focus):
                focus_dict[f] = set()
                values_query += f"OPTIONAL {{ \t$f{i} {sparql_path} ?v{i} . }}\n"
                init_bindings[f"f{i}"] = f
            values_query += "}"
            try:
                results = target_graph.query(values_query, initBindings=init_bindings)
            except Exception as e:
                print(e)
                raise
            if len(results) > 0:
                for r in results:
                    for i, f in enumerate(focus):
                        row_focus_result = r[i]
                        if row_focus_result is None or row_focus_result == "UNDEF":
                            continue
                        focus_dict[f].add(row_focus_result)
            else:
                pass
        else:
            for f in focus:
                focus_dict[f] = _helpers()[1](self.sg, f, path_val, target_graph)
        if debug:
            t2 = perf_counter()
            elapsed = t2 - t1
            self.logger.debug(
                f"Milliseconds to find value nodes for focus nodes: {elapsed * 1000.0:.3f}ms"
            )
        return focus_dict

    def find_custom_constraints(self):
        applicable_custom_constraints = set()
        for c in self.sg.custom_constraints:
            mandatory = (p for p in c.parameters if not p.optional)
            found_all_mandatory = True
            for mandatory_param in mandatory:
                path = mandatory_param.path()
                assert isinstance(path, URIRef)
                found_vals = set(self.sg.objects(self.node, path))
                # found_vals = value_nodes_from_path(self.node, mandatory_param.path(), self.sg.graph)
                found_all_mandatory = found_all_mandatory and bool(len(found_vals) > 0)
            if found_all_mandatory:
                applicable_custom_constraints.add(c)
        return applicable_custom_constraints
