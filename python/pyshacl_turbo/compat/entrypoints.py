"""``pyshacl.entrypoints``: the validation, rules and meta-validation functions."""

import logging
import sys
from collections.abc import Sequence
from functools import wraps
from io import BufferedIOBase, TextIOBase
from pathlib import Path

from pyshacl_turbo import meta_validate, shacl_rules, validate, validate_each
from pyshacl_turbo.compat.graph_abstraction import DataGraph
from pyshacl_turbo.compat.pytypes import GraphLike

DataGraphInput = DataGraph | GraphLike | BufferedIOBase | TextIOBase | str | bytes
"""Any single data-graph argument ``validate`` accepts, as in pySHACL."""

MultiDataGraphInput = Sequence[DataGraphInput]
"""A sequence of data graphs for ``validate_each``, as in pySHACL."""

SHACL_SHACL = Path(__file__).resolve().parents[1] / "assets" / "shacl-shacl.ttl"


def with_metashacl_shacl_graph_cache(f):
    """Give ``f`` a ``graph_cache`` attribute holding the SHACL-SHACL graph, loaded once."""
    empty = object()

    @wraps(f)
    def wrapped(*args, **kwargs):
        if wrapped.graph_cache is empty:
            from pyshacl_turbo.rdf import load_from_source

            wrapped.graph_cache = load_from_source(str(SHACL_SHACL))
        return f(*args, **kwargs)

    wrapped.graph_cache = empty
    return wrapped


def make_default_logger(name=None, debug=False, clear_handlers=True):
    """A logger writing INFO (DEBUG with ``debug``) to stderr, like pySHACL's commands."""
    log_handler = logging.StreamHandler(sys.stderr)
    log = logging.getLogger(name)
    if clear_handlers:
        # pySHACL removes while iterating, so every second handler stays; kept as is.
        for handler in log.handlers:
            log.removeHandler(handler)
    log.addHandler(log_handler)
    level = logging.DEBUG if debug else logging.INFO
    log.setLevel(level)
    log_handler.setLevel(level)
    return log


__all__ = [
    "DataGraphInput",
    "MultiDataGraphInput",
    "make_default_logger",
    "meta_validate",
    "shacl_rules",
    "validate",
    "validate_each",
    "with_metashacl_shacl_graph_cache",
]
