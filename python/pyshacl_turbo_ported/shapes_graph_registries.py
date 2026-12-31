# Ported from pySHACL 0.40.2, pyshacl/shapes_graph.py (the extension registries).
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
import warnings
from typing import Union

import rdflib

RDFNode = Union[rdflib.URIRef, rdflib.BNode, rdflib.Literal]
from pyshacl_turbo_ported.consts import SH, RDF_type, RDFS_subClassOf, SH_ConstraintComponent


class ShapesGraphRegistries:
    """pySHACL's SHACL function, target type, custom constraint and JS switches."""

    __slots__ = ()

    def _init_registries(self):
        # Changed in the port: pySHACL sets these in ShapesGraph.__init__.
        self._custom_constraints = None
        self._shacl_functions = {}
        self._shacl_target_types = {}
        self._filtered_out_shapes = set()
        self._use_js = False

    def _registered_extensions(self):
        # Added in the port: what the native engine would have to call back into.
        return bool(self._shacl_functions or self._shacl_target_types or self._use_js)

    def _registered_in_use(self, graph=None):
        # Added in the port: the names of the functions and target types from Python that a
        # shape uses, or that this part of the shapes graph uses. A node expression calls a
        # function by its name as the predicate.
        graph = self.graph if graph is None else graph
        return [
            name for name in self._shacl_functions if (None, rdflib.URIRef(name), None) in graph
        ] + [
            name
            for name in self._shacl_target_types
            if (None, RDF_type, rdflib.URIRef(name)) in graph
        ]

    def enable_js(self):
        self._use_js = True

    @property
    def js_enabled(self):
        return bool(self._use_js)

    @property
    def custom_constraints(self):
        if self._custom_constraints is None:
            self._custom_constraints = self._find_custom_constraints()
        return self._custom_constraints

    def _find_custom_constraints(self):
        # Changed in the port: loaded on first use; it imports pyshacl.shape.
        from pyshacl_turbo._loading import load

        load("pyshacl_turbo_ported.constraints.constraint_component")
        from pyshacl_turbo_ported.constraints.constraint_component import (
            CustomConstraintComponentFactory,
        )

        g = self.graph
        constraint_component_set = set(g.subjects(RDF_type, SH_ConstraintComponent))
        constraint_subclasses = set(g.subjects(RDFS_subClassOf, SH_ConstraintComponent))
        for sc in iter(constraint_subclasses):
            subclass_components = set(g.subjects(RDF_type, sc))
            constraint_component_set.update(subclass_components)
        components = set()
        for c in iter(constraint_component_set):
            if c.startswith(SH):
                # ignore all constraint components from shacl.ttl, these are all hardcoded into PySHACL
                continue
            components.add(CustomConstraintComponentFactory(self, c))
        return components

    def add_shacl_function(self, uri: Union[str, RDFNode], function, optionals):
        uri_str = str(uri)
        if uri_str in self._shacl_functions:
            warnings.warn(Warning("SHACLFunction {} is already registered.".format(uri)))
        else:
            self._shacl_functions[uri_str] = (function, optionals)

    def get_shacl_function(self, uri: Union[str, RDFNode]):
        uri_str = str(uri)
        try:
            f = self._shacl_functions[uri_str]
        except LookupError:
            raise KeyError("SHACLFunction {} not found.".format(uri))
        return f

    def remove_shacl_function(self, uri, function):
        uri = str(uri)
        try:
            f, _ = self.get_shacl_function(uri)
            if f != function:
                warnings.warn(
                    Warning(
                        "Cannot remove a different function than what was registered for {}.".format(
                            uri
                        )
                    )
                )
                return
        except KeyError:
            return  # Not registered
        del self._shacl_functions[uri]

    def add_shacl_target_type(self, uri: Union[str, RDFNode], tt):
        uri_str = str(uri)
        if uri_str in self._shacl_target_types:
            warnings.warn(Warning("SHACL TargetType {} is already registered.".format(uri)))
        else:
            self._shacl_target_types[uri_str] = tt

    def get_shacl_target_type(self, uri: Union[str, RDFNode]):
        uri_str = str(uri)
        try:
            tt = self._shacl_target_types[uri_str]
        except LookupError:
            raise KeyError("SHACL TargetType {} not found.".format(uri))
        return tt

    def is_filtered_out_shape(self, node) -> bool:
        return isinstance(node, rdflib.URIRef) and node in self._filtered_out_shapes
