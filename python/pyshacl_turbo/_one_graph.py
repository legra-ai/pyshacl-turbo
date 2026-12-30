"""What a function in Python cannot ask of a dataset: one of its graphs.

The engine hands a function all graphs of a dataset as one graph, without their names. A
request for one graph would silently get the statements of all, so it is an error.
"""

import re

from rdflib.graph import Graph

from ._store_queries import READING_SPARQL
from .errors import ReportableRuntimeError

# RDFLib reads \u and \U before anything else, so a word can hide in them.
_MAY_NAME_GRAPHS = re.compile(r"from|graph|\\u", re.IGNORECASE)


class OneGraph:
    """The data of a validation as functions see it. `is_dataset` tells if it had more graphs."""

    def __init__(self, is_dataset):
        self._is_dataset = is_dataset
        self._found = None

    def refuse(self, request):
        """Raise an error if the data has named graphs. Only the first request looks for them."""
        if self._found is None:
            self._found = self._is_dataset()
        if self._found:
            raise ReportableRuntimeError(
                f"A function in Python asked for one graph of a dataset ({request}). This is not "
                "supported yet: the function gets all graphs as one, without their names. "
                "Queries and patterns without a graph work, and they read all graphs. To read one "
                "graph, use your own dataset in the function. It does not have what inference and "
                "rules added."
            )

    def check(self, query, prefixes, base):
        """The same for a query, if it has FROM or GRAPH."""
        if self._found is False:
            return
        if isinstance(query, str):
            if not _MAY_NAME_GRAPHS.search(query):
                return
            # A validation that needs no SPARQL must not wait until this is loaded.
            from rdflib.plugins.sparql.algebra import translateQuery
            from rdflib.plugins.sparql.parser import parseQuery

            with READING_SPARQL:
                query = translateQuery(parseQuery(query), base, prefixes)
        if query.algebra.get("datasetClause"):
            self.refuse("FROM in a query")
        if _has_graph(query.algebra):
            self.refuse("GRAPH in a query")


def _has_graph(part):
    # A part of a query is a dict with a name.
    if isinstance(part, dict):
        named = getattr(part, "name", None) == "Graph"
        # RDFLib keeps the translation of what EXISTS has as an attribute.
        inside = [*dict.values(part), *getattr(part, "__dict__", {}).values()]
        return named or any(map(_has_graph, inside))
    return isinstance(part, (list, tuple)) and any(map(_has_graph, part))


def has_named_graphs(given, data):
    """Whether the data has statements in named graphs. `data` is what the engine got of it."""
    from .graph_abstraction import DataGraph
    from .rdf import _default_context, is_oxigraph_store, load_from_source

    if isinstance(given, DataGraph):
        given = given.impl
    if is_oxigraph_store(given):
        return any(True for _ in given.named_graphs())
    if not isinstance(given, Graph):
        given = load_from_source(data)
    if not given.context_aware:
        return False
    default = _default_context(given).identifier
    return any(len(graph) and graph.identifier != default for graph in given.graphs())
