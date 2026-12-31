"""Queries and updates that find the functions of the running validation.

A graph of RDFLib first asks its store to answer a query, and answers it itself after a
NotImplementedError. The store of the graph that a callback gets answers them if the shapes have
functions, so each graph over that store has these, whatever its class.
"""

import copy
import os
from contextlib import contextmanager
from contextvars import ContextVar
from threading import RLock

from rdflib.graph import DATASET_DEFAULT_GRAPH_ID, ConjunctiveGraph, Dataset, Graph

from .rdf import _default_context

_BOTH = ("query", "update")
# pyparsing finds out how to call each part of a grammar when that part first reads something. If
# two threads do that at once, it can stay wrong for the rest of the process.
READING_SPARQL = RLock()
if hasattr(os, "register_at_fork"):
    # A forked child has the locks of its parent, but not the threads that would free them. The
    # fork waits until nobody reads, so that the child doesn't get a grammar that is half ready.
    os.register_at_fork(
        before=READING_SPARQL.acquire,
        after_in_child=READING_SPARQL._at_fork_reinit,
        after_in_parent=READING_SPARQL.release,
    )
_ASKING = ContextVar("the dataset that asks for an update, if its name does not tell", default=None)


@contextmanager
def asking(dataset):
    """Run the updates of this block on the dataset itself.

    RDFLib gives a store only the name of what asks. pySHACL's wrapper of one graph asks as a
    dataset, whose default graph isn't the one with the statements.
    """
    token = _ASKING.set(dataset)
    try:
        yield
    finally:
        _ASKING.reset(token)


class StoreQueries:
    """`store.query` or `store.update`, as RDFLib calls it."""

    def __init__(self, store, kind, functions, default=DATASET_DEFAULT_GRAPH_ID, one_graph=None):
        self._store = store
        self._kind = kind
        # Gives the ShapeFunctions or None. Only the first query needs them.
        self._functions = functions
        # The name of the default graph, if a dataset is asked.
        self._default = default
        # Refuses to look for one graph of a dataset, or None.
        self.one_graph = one_graph

    @classmethod
    def of(cls, graph):
        """The one for queries over the store of a graph, or None."""
        own = vars(graph.store).get("query")
        return own if isinstance(own, cls) else None

    @classmethod
    def add(cls, graph, functions, one_graph=None):
        dataset = isinstance(graph, ConjunctiveGraph)
        default = _default_context(graph).identifier if dataset else DATASET_DEFAULT_GRAPH_ID
        for kind in _BOTH:
            setattr(graph.store, kind, cls(graph.store, kind, functions, default, one_graph))
        return graph

    @classmethod
    def check(cls, graph, query, prefixes, options):
        """Refuse a query for one graph that does not come here, with use_store_provided=False."""
        own = cls.of(graph)
        if own is not None and own.one_graph is not None:
            prefixes = prefixes or dict(graph.namespaces())
            own.one_graph.check(query, prefixes, options.get("base"))

    @classmethod
    def pass_on(cls, source, graph, *, part=False):
        """Let a copy of a graph, or of a part of it, have what the source has."""
        own = cls.of(source)
        if own is None:
            return graph
        cls.add(graph, own._functions, own.one_graph)
        if part:
            # In pySHACL this is a graph without others, so an update is for all of it.
            graph.store.update.one_graph = None
        return graph

    def __call__(self, statement, prefixes, bindings, graph, **options):
        given = statement
        if self.one_graph is not None:
            if self._kind == "query":
                self.one_graph.check(statement, prefixes, options.get("base"))
            else:
                statement = self.one_graph.update(statement, prefixes)
        functions = self._functions and self._functions()
        if functions:
            run = getattr(functions, self._kind)
            try:
                return run(statement, prefixes, bindings, self._graph(graph), **options)
            except NotImplementedError:
                if statement is given:
                    raise
        if statement is given or options:
            raise NotImplementedError
        from rdflib.plugins.sparql.update import evalUpdate

        return evalUpdate(self._graph(graph), statement, bindings)

    def _graph(self, name):
        """The graph that asks. RDFLib gives the name of it only."""
        if self._kind == "update" and (dataset := _ASKING.get()) is not None:
            return dataset
        if name not in ("__UNION__", self._default):
            return Graph(self._store, name)
        graph = Dataset(self._store, default_union=name == "__UNION__")
        if self._default != DATASET_DEFAULT_GRAPH_ID:
            graph.default_graph = graph.get_context(self._default)
        return graph

    def __deepcopy__(self, memo):
        # The functions stay those of the validation.
        store = copy.deepcopy(self._store, memo)
        return type(self)(store, self._kind, self._functions, self._default, self.one_graph)

    def __reduce__(self):
        # What is pickled leaves the validation, and has no functions.
        return type(self), (None, self._kind, None, self._default)
