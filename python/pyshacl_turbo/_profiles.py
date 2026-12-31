"""Forward selection and owner checks to the sole native policy authority."""

import rdflib_turbo as runtime
from rdflib_turbo import ConformanceInfo, inspect_conformance, resolve_conformance

from ._loading import load
from .graph_abstraction import DataGraph

_UNSET = object()
__all__ = ["ConformanceInfo", "inspect_conformance", "resolve_conformance"]


def _owner(value):
    from .shapes_graph import ShapesGraph

    if isinstance(value, ShapesGraph):
        value = value.graph
    while isinstance(value, DataGraph):
        value = value.impl
    load("rdflib_turbo.graph")
    if isinstance(value, (runtime.Graph, runtime.Dataset)):
        return value.store.backend
    if isinstance(value, (runtime.Store, runtime.Transaction)):
        return value
    return None


def _owners(sources):
    for source in sources:
        values = source if isinstance(source, (tuple, list)) else (source,)
        for value in values:
            owner = _owner(value)
            if owner is not None:
                yield owner


def select(conformance=_UNSET, *sources, retained=None):
    """Resolve before input I/O; caught preflight failures abort native writes."""
    try:
        if conformance is _UNSET:
            first = next(_owners(sources), None)
            info = retained or (first.conformance if first is not None else resolve_conformance())
        else:
            info = resolve_conformance(conformance)
        for owner in _owners(sources):
            owner._require_conformance(info.canonical)
        if retained is not None and info.policy_id != retained.policy_id:
            raise ValueError("Conformance selection conflicts with the compiled artifact policy")
        return info
    except BaseException:
        for owner in _owners(sources):
            if isinstance(owner, runtime.Transaction):
                owner._native.rollback()
        raise


def result_policy(value, info):
    """Retain policy on reference results; native outputs keep their actual owner."""
    owner = _owner(value)
    if owner is None:
        value.conformance = info
    else:
        owner._native.require_conformance(info.canonical)
    return value
