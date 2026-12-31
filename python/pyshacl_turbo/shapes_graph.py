"""Shape inspection backed by the native structural compiler and target evaluator."""

import logging
import os
from collections.abc import Iterable
from copy import copy
from threading import Lock
from typing import ClassVar

from pyshacl_turbo_ported.shapes_graph_registries import ShapesGraphRegistries
from rdflib import BNode, Literal, URIRef
from rdflib.graph import Dataset, Graph
from rdflib.namespace import OWL, RDF, RDFS
from rdflib.util import from_n3

from ._profiles import _UNSET, select
from .shape import Shape

_system_triples_lock = Lock()


def _new_lock():
    global _system_triples_lock
    _system_triples_lock = Lock()


if hasattr(os, "register_at_fork"):
    # In a forked child, the thread that has the lock doesn't exist. The fork doesn't wait for
    # it: the caller's own graph can run any code while it adds a statement. That code can also
    # fork, and then the child still has to free the old lock.
    os.register_at_fork(after_in_child=_new_lock)


class ShapesGraph(ShapesGraphRegistries):
    system_triples: ClassVar[list[tuple[URIRef, URIRef, URIRef]]] = [
        (OWL.Class, RDFS.subClassOf, RDFS.Class),
        (OWL.DatatypeProperty, RDFS.subClassOf, RDF.Property),
    ]

    _shares_graph = False
    # Whether a runner has made a copy of the data, so that no caller has that graph.
    _for_private_data = False

    def __init__(self, graph, debug=False, logger=None, *, conformance=_UNSET):
        self._conformance = select(conformance, graph)
        if not isinstance(graph, Graph):
            raise TypeError("ShapesGraph requires an RDFLib Graph or Dataset")
        self.graph = graph
        if isinstance(graph, Dataset):
            graph.default_union = True
        self.debug = debug
        self.logger = logger or logging.getLogger(__name__)
        self._compiled = None
        self._node_shape_cache = {}
        self._numeric_booleans = True
        self._init_registries()
        if not self._shares_graph:
            self._add_system_triples()

    @classmethod
    def _of(cls, graph, **options):
        """The shapes in a graph that also holds data, or that is the caller's.

        It adds no statement to that graph: inference would take it as data. The compiler
        doesn't need the system triples.
        """
        shapes = cls.__new__(cls)
        shapes._shares_graph = True
        shapes.__init__(graph, **options)
        return shapes

    def _with_graph(self, graph):
        """These registered functions and target types, with other shapes."""
        shapes = copy(self)
        shapes.graph, shapes._compiled, shapes._node_shape_cache = graph, None, {}
        return shapes

    @property
    def conformance(self):
        """The immutable policy used by this graph's shape compiler."""
        return self._conformance

    def _add_system_triples(self):
        graph = self.graph.default_graph if isinstance(self.graph, Dataset) else self.graph
        with _system_triples_lock:
            for triple in self.system_triples:
                if triple not in graph:
                    graph.add(triple)

    def _compile(self):
        from . import CompiledShapes

        if self._compiled is None:
            self._compiled = CompiledShapes(
                self.graph,
                advanced=True,
                conformance=self.conformance.requested,
                _warn_later=True,
            )
        return self._compiled

    @property
    def shapes(self):
        from rdflib.namespace import SH

        if not self._node_shape_cache:
            for term in self._compile()._native.shape_nodes():
                node = from_n3(term)
                path = self.graph.value(node, SH.path)
                self._node_shape_cache[node] = Shape(
                    self, node, p=path is not None, path=path, logger=self.logger
                )
        return self._node_shape_cache.values()

    def lookup_shape_from_node(self, node):
        return self._node_shape_cache[node]

    def targeting(
        self,
        data_graph,
        node: URIRef | BNode | Literal,
        *,
        skip: Iterable[URIRef | BNode] = (),
        conformance=_UNSET,
    ) -> list[URIRef | BNode]:
        """Return active node-shape identifiers targeting node, including AF targets."""
        from .target_data import TargetData

        if conformance is _UNSET and isinstance(data_graph, TargetData):
            return self._compile().targeting(data_graph, node, skip=skip)
        select(conformance, data_graph, retained=self.conformance)
        return self._compile().targeting(data_graph, node, skip=skip)

    def shapes_from_uris(self, shapes_uris):
        if not self._node_shape_cache:
            list(self.shapes)
        return [self._node_shape_cache[node] for node in shapes_uris]

    def subjects(self, p, o):
        return self.graph.subjects(p, o)

    def predicates(self, s, o):
        return self.graph.predicates(s, o)

    def objects(self, s, p):
        return self.graph.objects(s, p)

    def subject_objects(self, p):
        return self.graph.subject_objects(p)

    def subject_predicates(self, o):
        return self.graph.subject_predicates(o)

    def predicate_objects(self, s):
        return self.graph.predicate_objects(s)
