"""Warnings about a shapes graph, in the log ``rdflib_turbo.shacl``, for each call that uses it.

The engine logs what is suspicious while it compiles shapes. Compiled shapes are used again, so
the messages are kept with them: otherwise only the first of several equal calls would warn.
"""

import logging
import re
import sys
import threading
import traceback
from contextlib import contextmanager
from contextvars import ContextVar

from rdflib.namespace import RDF, SH

from ._javascript import javascript_needs

LOG = logging.getLogger("rdflib_turbo.shacl")
_compiling = threading.local()
_logged = ContextVar("messages that the current call has logged", default=None)


class _Keep(logging.Filter):
    """Keep the messages of a thread that compiles shapes, instead of logging them."""

    def filter(self, record):
        kept = getattr(_compiling, "kept", None)
        if kept is None:
            return True
        kept.append((record.msg, *record.args))
        return False


_KEEP = _Keep()


@contextmanager
def kept_warnings():
    """The list that gets the warnings of the shapes compiled in this block."""
    # Again each time: a new configuration of logging may have removed it.
    LOG.addFilter(_KEEP)
    before = getattr(_compiling, "kept", None)
    _compiling.kept = kept = []
    try:
        yield kept
    finally:
        _compiling.kept = before


@contextmanager
def one_call():
    """Log each message once in this block, however many data graphs it validates."""
    if _logged.get() is not None:
        yield
        return
    token = _logged.set(set())
    try:
        yield
    finally:
        _logged.reset(token)


def log(messages):
    logged = _logged.get()
    for message in messages:
        if logged is not None:
            if message in logged:
                continue
            logged.add(message)
        warn(*message)


def warn(message, *values):
    """Log a warning. A handler or filter that raises doesn't stop the validation.

    pySHACL logs nothing here, so there such a handler has no effect. As ``logging`` does for its
    own handlers, the error goes to stderr.
    """
    try:
        LOG.warning(message, *values)
    except Exception:  # noqa: BLE001 - whatever a handler of the caller raises
        if logging.raiseExceptions and sys.stderr:
            traceback.print_exc()


def ignored_javascript(graph, advanced):
    """A warning for each constraint and each called function that needs JavaScript to run.

    Without it they have no result, so data can conform that was not checked.
    """
    shapes = sorted(
        {
            shape.n3()
            for shape, _, constraint in _facts(graph, SH.js)
            if not _deactivated(graph, shape) and not _deactivated(graph, constraint)
        }
    )
    messages = [
        ("Shape %s: its constraint in JavaScript (sh:js) is ignored: %s", shape, javascript_needs())
        for shape in shapes
    ]
    # Without advanced=True no declared function has a value, in whatever language.
    functions = advanced and {
        function
        for function, _, _ in _facts(graph, RDF.type, SH.JSFunction)
        if not any(_facts(graph, RDF.type, SH.SPARQLFunction, function))
    }
    if functions:
        messages += [
            (
                "The function %s has no value, so what calls it can miss violations: %s",
                function.n3(),
                javascript_needs(),
            )
            for function in sorted(_called(graph, functions))
        ]
    return messages


def _deactivated(graph, node):
    return any(value.value is True for _, _, value in _facts(graph, SH.deactivated, subject=node))


def _facts(graph, predicate=None, value=None, subject=None):
    pattern = (subject, predicate, value)
    if graph.context_aware:
        return (quad[:3] for quad in graph.quads((*pattern, None)))
    return graph.triples(pattern)


def _called(graph, functions):
    """The functions that a query or an expression of the shapes graph calls."""
    # A query may write a function as a prefixed name, so its last part counts too.
    patterns = {
        function: re.compile(
            f"<{re.escape(function)}>|:{re.escape(re.split('[/#:]', function)[-1])}(?![\\w-])"
        )
        for function in functions
    }
    queries = [
        str(query)
        for predicate in (SH.select, SH.ask, SH.construct)
        for _, _, query in _facts(graph, predicate)
    ]
    return {
        function
        for function, pattern in patterns.items()
        if any(_facts(graph, function)) or any(pattern.search(query) for query in queries)
    }
