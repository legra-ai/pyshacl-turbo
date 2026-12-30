"""Queries and updates that find the functions of the running validation.

A graph of RDFLib first asks its store to answer a query, and answers it itself after a
NotImplementedError. The store of the graph that a callback gets answers those that call a
function of the shapes, so each graph over that store has them, whatever its class.
"""

import copy

_BOTH = ("query", "update")


class StoreQueries:
    """`store.query` or `store.update`, as RDFLib calls it."""

    def __init__(self, store, kind, functions):
        self._store = store
        self._kind = kind
        # Gives the ShapeFunctions or None. Only the first query needs them.
        self._functions = functions

    @classmethod
    def add(cls, graph, functions):
        for kind in _BOTH:
            setattr(graph.store, kind, cls(graph.store, kind, functions))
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
        return run(self._store, statement, prefixes, bindings, graph, **options)

    def __deepcopy__(self, memo):
        # The functions stay those of the validation.
        return type(self)(copy.deepcopy(self._store, memo), self._kind, self._functions)

    def __reduce__(self):
        # What is pickled leaves the validation, and has no functions.
        return type(self), (None, self._kind, None)
