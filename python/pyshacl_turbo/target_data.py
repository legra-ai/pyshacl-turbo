"""Explicit immutable data snapshots for repeated shape targeting."""

from rdflib import BNode, Literal, URIRef

from . import _native
from ._failures import native_failures
from ._profiles import _UNSET, select
from .rdf import decode, input_graph


class TargetData:
    """One data snapshot, reusable across shapes and focus-node calls.

    Changes to the original graph are visible only after preparing a new snapshot.
    Cached target sets belong to this snapshot and the immutable compiled shapes.
    """

    def __init__(self, data_graph, *, conformance=_UNSET):
        self._conformance = select(conformance, data_graph)
        data = input_graph(data_graph, direct=True)
        self._native = _native.TargetData(
            data.source, data.format, data.base, conformance=self.conformance.requested
        )
        self._blank_nodes = data.blank_nodes
        self._results = {}
        self._targeting_indexes = {}

    @property
    def conformance(self):
        """The immutable policy of this snapshot and its retained target sets."""
        return self._conformance

    def _focus_nodes(self, compiled, node, advanced):
        # Both artifacts retain immutable native policies. Identity also preserves
        # the compiled facade's original RDF term objects when decoding results.
        # A miss checks the native program/snapshot pair before evaluating targets.
        key = (compiled, node, advanced)
        if key not in self._results:
            with native_failures():
                output = compiled._native.focus_nodes(node.n3(), self._native, advanced)
            result = decode(output, compiled._blank_nodes | self._blank_nodes, preserve_ids=True)
            self._results[key] = frozenset(result.objects())
        return set(self._results[key])

    def _targeting(self, compiled, node, skip):
        if not isinstance(node, (URIRef, BNode, Literal)):
            raise TypeError("node must be an RDFLib IRI, blank node, or literal")
        if isinstance(skip, (str, BNode, Literal)):
            raise TypeError("skip must be an iterable of shape IRIs or blank nodes")
        skip = frozenset(skip)
        if any(not isinstance(shape, (URIRef, BNode)) for shape in skip):
            raise TypeError("skip must contain only shape IRIs or blank nodes")
        # This snapshot owns one policy; compiled identifies a policy-bound
        # artifact. A different program/profile cannot hit this decoded index.
        key = (compiled, skip)
        if key not in self._targeting_indexes:
            with native_failures():
                output = compiled._native.targeting_index(
                    self._native, sorted(shape.n3() for shape in skip)
                )
            result = decode(output, compiled._blank_nodes | self._blank_nodes, preserve_ids=True)
            index = {}
            for shape, _, focus in result:
                index.setdefault(focus, set()).add(shape)
            self._targeting_indexes[key] = {
                focus: tuple(sorted(shapes, key=lambda shape: shape.n3()))
                for focus, shapes in index.items()
            }
        return list(self._targeting_indexes[key].get(node, ()))


def prepare_target_data(data_graph, *, conformance=_UNSET):
    """Snapshot data once for repeated ``Shape.focus_nodes`` calls.

    Preparing an existing TargetData returns it unchanged. Prepare the original
    graph again when its mutations should become visible.
    """
    if isinstance(data_graph, TargetData):
        if conformance is not _UNSET:
            data_graph._native.require_conformance(conformance)
        return data_graph
    return TargetData(data_graph, conformance=conformance)
