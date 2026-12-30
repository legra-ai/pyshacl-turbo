"""Queries and updates that find the functions of the running validation.

A graph of RDFLib first asks its store to answer a query, and answers it itself after a
NotImplementedError. The store of the graph that a callback gets answers them if the shapes have
functions, so each graph over that store has these, whatever its class.
"""

import copy

from rdflib.graph import DATASET_DEFAULT_GRAPH_ID, ConjunctiveGraph, Dataset, Graph

from .rdf import _default_context

_BOTH = ("query", "update")


class StoreQueries:
    """`store.query` or `store.update`, as RDFLib calls it."""

    def __init__(self, store, kind, functions, default=DATASET_DEFAULT_GRAPH_ID):
        self._store = store
        self._kind = kind
        # Gives the ShapeFunctions or None. Only the first query needs them.
        self._functions = functions
        # The name of the default graph, if a dataset is asked.
        self._default = default

    @classmethod
    def add(cls, graph, functions):
        dataset = isinstance(graph, ConjunctiveGraph)
        default = _default_context(graph).identifier if dataset else DATASET_DEFAULT_GRAPH_ID
        for kind in _BOTH:
            setattr(graph.store, kind, cls(graph.store, kind, functions, default))
        return graph

    @classmethod
    def pass_on(cls, source, graph):
        """Let a copy of (a part of) a graph have what the source has."""
        own = vars(source.store).get("query")
        return cls.add(graph, own._functions) if isinstance(own, cls) else graph

    def __call__(self, statement, prefixes, bindings, graph, **options):
        functions = self._functions and self._functions()
        if not functions:
            raise NotImplementedError
        run = getattr(functions, self._kind)
        return run(statement, prefixes, bindings, self._graph(graph), **options)

    def _graph(self, name):
        """The graph that asks. RDFLib gives the name of it only."""
        if name not in ("__UNION__", self._default):
            return Graph(self._store, name)
        graph = Dataset(self._store, default_union=name == "__UNION__")
        if self._default != DATASET_DEFAULT_GRAPH_ID:
            graph.default_graph = graph.get_context(self._default)
        return graph

    def __deepcopy__(self, memo):
        # The functions stay those of the validation.
        store = copy.deepcopy(self._store, memo)
        return type(self)(store, self._kind, self._functions, self._default)

    def __reduce__(self):
        # What is pickled leaves the validation, and has no functions.
        return type(self), (None, self._kind, None, self._default)
