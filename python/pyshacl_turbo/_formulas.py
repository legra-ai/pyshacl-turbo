"""Graphs of RDFLib with N3 formulas (``{ ... }``) and variables (``?x``), for validation.

RDF has no term for them. As for graphs of rdflib-turbo, what is validated is a copy of the
facts, in which each formula and variable is a blank node. The statements inside a formula are
no facts.
"""

from rdflib.graph import ConjunctiveGraph, Dataset, Graph, QuotedGraph
from rdflib.term import BNode

from .graph_abstraction import DataGraph
from .rdf import _default_context, _legacy_context_graph, _ordered_rows
from .term_input import FORMULA_TERMS


def _contexts(graph):
    if not graph.context_aware:
        return [graph]
    contexts = graph.contexts() if _legacy_context_graph(graph) else graph.graphs()
    return [context for context in contexts if not isinstance(context, QuotedGraph)]


def _holds_formulas(graph):
    return graph.store.formula_aware and any(
        isinstance(term, FORMULA_TERMS)
        for context in _contexts(graph)
        for triple in context
        for term in triple
    )


class Facts:
    """A copy of a graph or dataset of RDFLib without formulas and variables."""

    def __init__(self, source):
        self._source = source
        # bounded: one entry for each formula and variable that the source holds.
        self._names = {}
        self.graph = self._empty()
        for context in _contexts(source):
            target = self._counterpart(context, source, self.graph)
            target.addN((*map(self._name, row), target) for row in _ordered_rows(context.triples))
        for prefix, namespace in source.namespaces():
            self.graph.bind(prefix, namespace)
        self._terms = {name: term for term, name in self._names.items()}

    def _empty(self):
        source = self._source
        if not source.context_aware:
            return Graph(identifier=source.identifier)
        default = _default_context(source).identifier
        if _legacy_context_graph(source):
            return ConjunctiveGraph(identifier=default)
        result = Dataset(default_union=source.default_union)
        if default != result.default_graph.identifier:
            result.default_graph = result.graph(default)
        return result

    @staticmethod
    def _counterpart(context, source, target):
        """The graph of the target with the same name."""
        if not source.context_aware:
            return target
        if context.identifier == _default_context(source).identifier:
            return _default_context(target)
        return target.get_context(context.identifier)

    def _name(self, term):
        if isinstance(term, FORMULA_TERMS):
            return self._names.setdefault(term, BNode())
        return term

    def write_back(self):
        """Do in the source what validation in place did in the copy."""
        for context in _contexts(self.graph):
            target = self._counterpart(context, self.graph, self._source)
            for row in context:
                row = tuple(self._terms.get(term, term) for term in row)
                if row not in target:
                    target.add(row)
        for context in _contexts(self._source):
            facts = self._counterpart(context, self._source, self.graph)
            for row in list(context):
                if tuple(map(self._name, row)) not in facts:
                    context.remove(row)


def facts_of(data):
    """`Facts` for a graph of RDFLib that has a formula or a variable, or None."""
    while isinstance(data, DataGraph):
        if data.is_oxigraph:
            return None
        data = data._view
    return Facts(data) if isinstance(data, Graph) and _holds_formulas(data) else None
