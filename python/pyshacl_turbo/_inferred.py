"""Inference on data that rdflib-turbo doesn't store yet: text, files and RDFLib's own graphs.

A graph of RDFLib that was inferred before, for example by owlrl, comes here too.

Inference can say something about a literal: with ``ex:p rdfs:range ex:Val`` every value of
``ex:p`` is an ``ex:Val``, also ``"x"``. RDF text has no place for a literal as subject, so
such facts were lost when the inferred data went from one step to the next as text. A graph
of rdflib-turbo does keep them. The data therefore goes into a private one, and validation
and rules use it like the caller's own graph. Only facts that RDF allows are written back.
"""

import json

from rdflib import BNode, Literal, URIRef
from rdflib.graph import DATASET_DEFAULT_GRAPH_ID, Dataset, Graph
from rdflib.namespace import XSD, NamespaceManager
from rdflib_turbo import DirectionalLiteral, TripleTerm

from ._loading import load
from .graph_abstraction import DataGraph
from .rdf import _decoded_dataset, _default_context, is_oxigraph_store, merge_graph


class _OxigraphTerms(dict):
    """The terms of a pyoxigraph store as RDFLib terms; each IRI is converted once."""

    def __missing__(self, iri):
        result = self[iri] = URIRef(iri)
        return result

    def __call__(self, term):
        import pyoxigraph

        kind = type(term)
        if kind is pyoxigraph.NamedNode:
            return self[term.value]
        if kind is pyoxigraph.BlankNode:
            return BNode(term.value)
        if kind is pyoxigraph.DefaultGraph:
            return None
        if kind is pyoxigraph.Triple:
            return TripleTerm(*map(self, term))
        if term.direction is not None:
            return DirectionalLiteral(term.value, term.language, term.direction.value)
        datatype = self[term.datatype.value]
        if term.language or datatype == XSD.string:
            datatype = None
        return Literal(term.value, term.language, datatype, normalize=False)


def _to_oxigraph(term):
    import pyoxigraph

    if term is None:
        return pyoxigraph.DefaultGraph()
    if isinstance(term, URIRef):
        return pyoxigraph.NamedNode(str(term))
    if isinstance(term, BNode):
        return pyoxigraph.BlankNode(str(term))
    if isinstance(term, TripleTerm):
        return pyoxigraph.Triple(*map(_to_oxigraph, (term.subject, term.predicate, term.object)))
    if isinstance(term, DirectionalLiteral):
        direction = pyoxigraph.BaseDirection(term.direction.value)
        return pyoxigraph.Literal(str(term), language=term.language, direction=direction)
    datatype = None if term.datatype is None else pyoxigraph.NamedNode(str(term.datatype))
    return pyoxigraph.Literal(str(term), datatype=datatype, language=term.language)


def _rows(source):
    """All statements, with None for the default graph."""
    if is_oxigraph_store(source):
        convert = _OxigraphTerms()
        return (tuple(map(convert, quad)) for quad in source)
    if not source.context_aware:
        return ((s, p, o, None) for s, p, o in source)
    default = _default_context(source).identifier
    quads = ((s, p, o, getattr(g, "identifier", g)) for s, p, o, g in source.quads())
    return ((s, p, o, None if g == default else g) for s, p, o, g in quads)


def _add(target, rows):
    """Add statements to a graph, or to the graphs of a dataset."""
    add = target.store.add
    if not isinstance(target, Dataset):
        for s, p, o, _ in rows:
            add((s, p, o), target)
        return
    graphs = {None: target.default_graph}
    for s, p, o, name in rows:
        if name not in graphs:
            graphs[name] = target.graph(name)
        add((s, p, o), graphs[name])


# What the engine says about data that has one: for its terms, and for its text.
_NO_LITERAL_SUBJECT = (
    "RDF subjects must be IRIs or blank nodes",
    "expected an IRI or a blank node as the subject",
)
_ABOUT_LITERALS = "{ { ?s ?p ?o } UNION { GRAPH ?g { ?s ?p ?o } } FILTER(isLiteral(?s)) }"


def _unwrapped(data):
    while isinstance(data, DataGraph):
        data = data.impl
    return data


def add_to_oxigraph(store, graph, name):
    """Add a graph of RDFLib to the graph with this name in a pyoxigraph store."""
    import pyoxigraph

    store.extend([pyoxigraph.Quad(*map(_to_oxigraph, (*row, name))) for row in graph])


def native_graph(data):
    """A graph or store of rdflib-turbo as a graph."""
    load("rdflib_turbo.graph")
    from rdflib_turbo import Dataset as NativeDataset

    data = _unwrapped(data)
    return data if isinstance(data, Graph) else NativeDataset(store=data)


class LiteralSubjects:
    """Takes what inference said about literals out of a graph or store of rdflib-turbo.

    The engine needs these statements for validation and rules, but RDF has no literal as
    subject. What the caller had before stays.
    """

    def __init__(self, data):
        self._before = set(self._patterns(native_graph(data)))

    @staticmethod
    def _patterns(graph, names="?g ?s ?p ?o"):
        """The statements about literals, or only their literals, as the engine reads them.

        There can be many, so none of them becomes a term of RDFLib.
        """
        engine = graph.store.backend._native
        query = f"SELECT DISTINCT {names} {_ABOUT_LITERALS}"
        if isinstance(graph, Dataset):
            own, (_, found) = "", engine.query(query)
        else:
            own = graph.store._graph(graph)
            _, found = engine.query_graph(query, own)
        for row in json.loads(found)["rows"]:
            name = json.dumps(row["g"]) if "g" in row else own
            yield json.dumps([row["s"], row.get("p"), row.get("o"), name])

    def take_out(self, result):
        """Take out what is new in the result, or in the data that was changed itself."""
        graph = native_graph(result)
        if self._before:
            new = set(self._patterns(graph)) - self._before
        else:
            new = self._patterns(graph, "?g ?s")
        for pattern in new:
            graph.store.backend._native.remove_pattern(pattern)


class OwnDefaultGraph:
    """Puts what rules add in the graph that the caller has made the default one of a dataset.

    The engine adds it to the graph without a name.
    """

    def __init__(self, data):
        graph = _unwrapped(data)
        # A store has no such choice.
        self._name = graph.default_graph.identifier if isinstance(graph, Dataset) else None
        if self._name == DATASET_DEFAULT_GRAPH_ID:
            self._name = None
        self._before = None if self._name is None else self._without_a_name(graph)

    @staticmethod
    def _without_a_name(graph):
        return set(graph.get_context(DATASET_DEFAULT_GRAPH_ID))

    def put_right(self, result):
        """Do so for the result, or for the data that was changed itself."""
        if self._name is None:
            return
        graph = native_graph(result)
        if not isinstance(graph, Dataset):
            # No statement has a graph name, and the rules ran with a function: one graph.
            return
        without_a_name, own = graph.get_context(DATASET_DEFAULT_GRAPH_ID), graph.graph(self._name)
        for triple in self._without_a_name(graph) - self._before:
            own.add(triple)
            without_a_name.remove(triple)
        graph.default_graph = own


def refuses_literal_subject(error):
    return isinstance(error, ValueError) and str(error).endswith(_NO_LITERAL_SUBJECT)


def first_literal_subject(data):
    """A statement of a graph of RDFLib that has a literal as subject, or None."""
    if isinstance(data, DataGraph):
        data = data.impl
    if not isinstance(data, Graph):
        return None
    return next((row[:3] for row in _rows(data) if isinstance(row[0], Literal)), None)


def without_literal_subjects(ontology):
    """An ontology without statements about literals: these define no class or property."""
    if first_literal_subject(ontology) is None:
        return ontology
    result = _decoded_dataset("none") if ontology.context_aware else Graph(bind_namespaces="none")
    _add(result, (row for row in _rows(ontology) if not isinstance(row[0], Literal)))
    for prefix, namespace in ontology.namespaces():
        result.bind(prefix, namespace)
    return result


class InferredData:
    """A private native copy of the caller's data, for inference, validation and rules."""

    def __init__(self, source, ontology=None, *, inplace=False):
        load("rdflib_turbo.graph")
        from rdflib_turbo import Dataset as NativeDataset
        from rdflib_turbo import Graph as NativeGraph

        if isinstance(source, DataGraph):
            source = source.impl
        oxigraph = is_oxigraph_store(source)
        if oxigraph or source.context_aware:
            self.graph = NativeDataset(default_union=True)
            manager = NamespaceManager(self.graph, "none")
            self.graph.namespace_manager = self.graph.default_graph.namespace_manager = manager
        else:
            self.graph = NativeGraph(identifier=source.identifier, bind_namespaces="none")
        # A pyoxigraph store has no prefixes.
        self.namespaces = {} if oxigraph else dict(source.namespaces())
        for prefix, namespace in self.namespaces.items():
            self.graph.bind(prefix, namespace)
        if ontology is not None:
            self.namespaces.update(ontology.missing(self.namespaces.items()))
        _add(self.graph, _rows(source))
        # Quads that the caller deletes in the meantime must not come back.
        self._input = self.graph.copy() if oxigraph and inplace else None

    def expand_names(self, names, shape_namespaces):
        """Expand prefixed names with those of the shapes if the data has no prefixes."""
        if self.namespaces or not names:
            return names
        prefixes = dict(shape_namespaces)

        def expand(name):
            prefix, separator, local = str(name).partition(":")
            if isinstance(name, (BNode, Literal)) or not separator or prefix not in prefixes:
                return name
            return URIRef(str(prefixes[prefix]) + local)

        return [expand(name) for name in names]

    def _facts(self):
        """The statements that RDF allows: subjects are IRIs or blank nodes, predicates IRIs."""
        return (
            row
            for row in _rows(self.graph)
            if isinstance(row[0], (URIRef, BNode)) and isinstance(row[1], URIRef)
        )

    def _was_input(self, row):
        *triple, name = row
        graph = self._input.default_graph if name is None else self._input.graph(name)
        return tuple(triple) in graph

    def facts(self, bind_namespaces="rdflib"):
        """The statements that RDF allows, in a graph or dataset of RDFLib."""
        result = (
            _decoded_dataset(bind_namespaces)
            if isinstance(self.graph, Dataset)
            else Graph(identifier=self.graph.identifier, bind_namespaces=bind_namespaces)
        )
        _add(result, self._facts())
        for prefix, namespace in self.namespaces.items():
            result.bind(prefix, namespace)
        return result

    def write_back(self, target):
        """Add the new facts to the caller's graph or pyoxigraph store."""
        if self._input is None:
            merge_graph(target, self.facts(), changed_copy=True)
            return
        import pyoxigraph

        target.extend(
            [
                pyoxigraph.Quad(*map(_to_oxigraph, row))
                for row in self._facts()
                if not self._was_input(row)
            ]
        )
