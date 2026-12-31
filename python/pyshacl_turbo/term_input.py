"""Shared typed RDF transfer encoding for complete inputs and bounded batches."""

from rdflib import BNode, Literal, URIRef, Variable
from rdflib.graph import Dataset, QuotedGraph

from .errors import ReportableRuntimeError

# The engine has the same text for a graph that it reads itself.
NO_TERM = "Expected an RDFLib IRI, blank node or literal"

# What N3 has and RDF does not: formulas (`{ ... }`) and variables (`?x`).
FORMULA_TERMS = (QuotedGraph, Variable)


def no_term_in_rdflib(kind):
    """The error for data that is right in RDF 1.2, where a graph of RDFLib is needed."""
    return ReportableRuntimeError(
        f"RDFLib has no term for {kind} of RDF 1.2. Text is read into a graph of RDFLib, and "
        "functions in Python and JavaScript get one too. Without such functions, this data can "
        "be used in a graph of rdflib-turbo."
    )


TRIPLE_TERM = "a triple term, <<( ... )>>,"
DIRECTION = "a literal with a base direction"


def refuse_new_terms(graph):
    """Refuse a graph of rdflib-turbo that would lose something as a graph of RDFLib.

    Without its direction, a literal can be equal to another one of the same node.
    """
    from .graph_abstraction import _native_view

    graph = _native_view(graph)
    if graph is None:
        return
    if isinstance(graph, Dataset):
        scope, where = "__UNION__", "{ ?s ?p ?o } UNION { GRAPH ?g { ?s ?p ?o } }"
    else:
        # Other graphs can have the same store, and are no part of this one.
        scope, where = graph.identifier, "?s ?p ?o"
    where = f"{{ {where} FILTER(isTRIPLE(?o) || hasLANGDIR(?o)) }}"
    query = f"SELECT (isTRIPLE(?o) AS ?triple) {where} LIMIT 1"
    # The graph itself leaves queries to RDFLib if the process has evaluators of its own.
    for (triple,) in graph.store.query(query, {}, {}, scope):
        raise no_term_in_rdflib(TRIPLE_TERM if triple.value else DIRECTION)


class _TermBatch:
    def __init__(self, nodes, *, preserve_empty_datatypes=False, formulas=False):
        self.records, self.quads, self.indices = [], [], {}
        self.nodes = nodes
        self.preserve_empty_datatypes = preserve_empty_datatypes
        self.formulas = formulas

    def intern(self, term, *, retain_blank_owner=True):
        if retain_blank_owner and isinstance(term, BNode):
            self.nodes[str(term)] = term
        index = self.indices.get(term)
        if index is not None:
            return index
        if isinstance(term, URIRef):
            record = (0, str(term), None, None)
        elif isinstance(term, BNode):
            record = (1, str(term), None, None)
        elif isinstance(term, Literal):
            record = (
                2,
                str(term),
                str(term.datatype)
                if term.datatype is not None
                and (self.preserve_empty_datatypes or bool(term.datatype))
                and not term.language
                else None,
                term.language,
            )
        elif self.formulas and isinstance(term, FORMULA_TERMS):
            # RDF has no formulas and variables of N3: each is a blank node, the same one in
            # each batch that shares these nodes.
            return self.intern(self.nodes.setdefault(term, BNode()))
        else:
            raise TypeError(NO_TERM)
        index = len(self.records)
        self.indices[term] = index
        self.records.append(record)
        return index

    def append(self, subject, predicate, value, graph=None, *, retain_graph_owner=True):
        self.quads.append(
            (
                self.intern(subject),
                self.intern(predicate),
                self.intern(value),
                None
                if graph is None
                else self.intern(graph, retain_blank_owner=retain_graph_owner),
            )
        )
