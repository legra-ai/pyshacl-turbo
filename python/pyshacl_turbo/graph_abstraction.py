"""Live RDFLib graph views used by the public validation and rule runners.

The wrapper retains the caller's graph/store; it neither snapshots nor reasons.
Native I/O explicitly uses the underlying graph to preserve its real scope.
"""

import sys
from importlib.util import find_spec

from rdflib import URIRef
from rdflib.graph import Dataset, Graph

from ._loading import load
from ._store_queries import StoreQueries, asking


def _native_view(graph):
    while isinstance(graph, DataGraph):
        graph = graph.impl
    runtime = sys.modules.get("rdflib_turbo")
    load("rdflib_turbo.graph")
    if runtime is not None and isinstance(graph, (runtime.Graph, runtime.StoreDataset)):
        return graph
    return None


def _reject_native_store_graph(graph):
    while isinstance(graph, DataGraph):
        graph = graph.impl
    if getattr(graph, "_turbo_native_graph", False) and _native_view(graph) is None:
        raise NotImplementedError(
            "SHACL input through the native Store Graph facade is not implemented"
        )


class DataGraph(Dataset):
    """pySHACL's data-graph wrapper over an RDFLib graph or a pyoxigraph Store."""

    def __new__(cls, store, impl=None, locked_context=None):
        from .rdf import is_oxigraph_store

        oxigraph = is_oxigraph_store(store)
        selected = cls
        if cls is DataGraph:
            if oxigraph:
                from .compat.graph_abstraction import OxigraphDataGraph

                selected = OxigraphDataGraph
            else:
                selected = RdfLibDataGraph
        self = object.__new__(selected)
        self.is_oxigraph = oxigraph
        self._default_union = False
        return self

    @classmethod
    def is_multigraph(cls):
        return False

    @property
    def default_union(self):
        return self._default_union

    @default_union.setter
    def default_union(self, value):
        self._default_union = value
        impl = getattr(self, "impl", None)
        if not self.is_oxigraph and isinstance(impl, Dataset):
            impl.default_union = value

    @property
    def default_graph(self):
        raise NotImplementedError("Default graph is not supported for this graph type")

    @property
    def namespace_manager(self):
        raise NotImplementedError("Namespace manager is not supported for this graph type")

    def query(self, **kwargs):
        raise NotImplementedError("Query is not supported for this graph type")

    @classmethod
    def from_oxigraph_store(cls, store):
        if find_spec("pyoxigraph") is None:
            raise ValueError("pyoxigraph is not installed")
        return cls(store, impl=None)

    def register_custom_function(
        self,
        function_name,
        rdflib_fn,
        oxigraph_fn,
        override=False,
        raw=False,
        is_aggregate=False,
    ):
        raise NotImplementedError("register_custom_function is not supported for this graph type")

    def clone(self):
        raise NotImplementedError("clone is not supported for this graph type")

    @property
    def identifier(self):
        return self.impl.identifier

    @classmethod
    def from_rdflib_graph(cls, graph):
        return cls(graph.store, impl=graph)

    @classmethod
    def from_rdflib_dataset(cls, dataset):
        return cls(dataset.store, impl=dataset)

    @classmethod
    def from_rdflib(cls, source):
        _reject_native_store_graph(source)
        if not isinstance(source, Graph):
            raise ValueError("Invalid rdflib source type")  # noqa: TRY004 - reference API
        return cls(source.store, impl=source)


class RdfLibDataGraph(DataGraph):
    def __init__(self, store, impl=None, locked_context=None):
        self.impl = impl if impl is not None else Dataset(store=store)
        _reject_native_store_graph(self.impl)
        self._backing_store = store
        self.is_oxigraph = False
        self.is_multi_graph = isinstance(self.impl, Dataset)
        self._default_union = self.impl.default_union if self.is_multi_graph else False
        super().__init__(store=store, default_union=self._default_union)
        if isinstance(locked_context, Graph):
            self.locked_context = locked_context
        elif isinstance(locked_context, str):
            self.locked_context = self.get_context(locked_context)
        else:
            self.locked_context = None

    @property
    def identifier(self):
        if self.is_multi_graph:
            return (
                self.locked_context.identifier
                if self.locked_context is not None
                else "RDFLibDataset"
            )
        return str(self.impl.identifier)

    @property
    def store(self):
        return self._backing_store

    # Reference DataGraph deliberately removes RDFLib's inherited setters.
    @property  # type: ignore[misc]
    def namespace_manager(self):
        return self.impl.namespace_manager

    @property  # type: ignore[misc]  # Same read-only reference contract as above.
    def default_graph(self):
        if self.is_multi_graph:
            return self.impl.default_graph
        if self._one_graph is not None:
            self._one_graph.default_graph()
        return self.impl

    @property
    def default_context(self):
        # RDFLib keeps a graph of its own for this old name, which the data is not in.
        return super().default_context if self._one_graph is None else self.default_graph

    @default_context.setter
    def default_context(self, value):
        Dataset.default_context.fset(self, value)

    @property
    def default_union(self):
        return self._default_union

    @default_union.setter
    def default_union(self, value):
        self._default_union = value
        if self.impl and isinstance(self.impl, Dataset):
            self.impl.default_union = value

    def is_multigraph(self):
        return self.is_multi_graph

    @property
    def _view(self):
        return self.locked_context if self.locked_context is not None else self.impl

    @property
    def _validate_shared_shapes(self):
        if _native_view(self) is None:
            raise AttributeError("Ordinary RDFLib DataGraph has no borrowed native validation")
        return self._view._validate_shared_shapes

    @property
    def _expand_shared_shapes(self):
        if _native_view(self) is None:
            raise AttributeError("Ordinary RDFLib DataGraph has no borrowed native rules")
        return self._view._expand_shared_shapes

    @property
    def _compile_shared_shapes(self):
        if _native_view(self) is None:
            raise AttributeError("Ordinary RDFLib DataGraph has no borrowed native compiler")
        return self._view._compile_shared_shapes

    def triples(self, triple):
        yield from self._view.triples(triple)

    def quads(self, quad=None):
        if self.is_multi_graph:
            yield from self.impl.quads(quad)
        else:
            named = quad is not None and len(quad) > 3 and quad[3] is not None
            if named and self._one_graph is not None:
                self._one_graph.quads(quad[3], "quads() with a graph", self.impl.identifier)
            triple = (None, None, None) if quad is None else quad[:3]
            for s, p, o in self._view.triples(triple):
                yield s, p, o, self._view.identifier

    def graphs(self, triple=None):
        if self.is_multi_graph:
            yield from self.impl.graphs(triple)
        else:
            if self._one_graph is not None:
                self._one_graph.every_graph()
            yield self.impl

    contexts = graphs

    def add(self, triple):
        return self._view.add(triple)

    def addN(self, quads):
        if self._one_graph is None:
            return super().addN(quads)
        for *triple, graph in quads:
            # A function that got a dataset can name it as the graph.
            if graph is self:
                self.add(tuple(triple))
            else:
                super().addN([(*triple, graph)])
        return self

    def remove(self, triple):
        return self._view.remove(triple)

    def __contains__(self, triple):
        return triple in self._view

    def __len__(self):
        return len(self._view)

    def objects(self, subject, predicate, unique=False):
        subjects = subject if isinstance(subject, (list, tuple)) else [subject]
        for item in subjects:
            yield from self._view.objects(item, predicate, unique=unique)

    def subjects(self, predicate, object_, unique=False):
        objects = object_ if isinstance(object_, (list, tuple)) else [object_]
        for item in objects:
            yield from self._view.subjects(predicate, item, unique=unique)

    def predicate_objects(self, subject, unique=False):
        return self._view.predicate_objects(subject, unique=unique)

    def subject_objects(self, predicate, unique=False):
        return self._view.subject_objects(predicate, unique=unique)

    def subject_predicates(self, object_, unique=False):
        return self._view.subject_predicates(object_, unique=unique)

    def transitive_objects(self, subject, predicate, remember=None):
        return self._view.transitive_objects(subject, predicate, remember=remember)

    def transitive_subjects(self, predicate, object_, remember=None):
        return self._view.transitive_subjects(predicate, object_, remember=remember)

    def items(self, list_):
        return self._view.items(list_)

    def bind(self, prefix, namespace, **kwargs):
        return self.impl.bind(prefix, namespace, **kwargs)

    def query(
        self,
        query_object,
        processor="sparql",
        result="sparql",
        initNs=None,
        initBindings=None,
        use_store_provided=True,
        **kwargs,
    ):
        if not use_store_provided:
            StoreQueries.check(self.impl, query_object, initNs, kwargs)
        return self.impl.query(
            query_object, processor, result, initNs, initBindings, use_store_provided, **kwargs
        )

    def update(
        self,
        update_object,
        processor="sparql",
        initNs=None,
        initBindings=None,
        use_store_provided=True,
        **kwargs,
    ):
        given = (processor, initNs, initBindings, use_store_provided)
        prefixes = initNs or dict(self.impl.namespaces())
        if self._one_graph is not None:
            if not use_store_provided:
                update_object = self._one_graph.update(update_object, prefixes)
        elif self.is_multi_graph or (own := self._for_its_graph(update_object, prefixes)) is None:
            with asking(self):
                return super().update(update_object, *given, **kwargs)
        else:
            update_object = own
        return self.impl.update(update_object, *given, **kwargs)

    def _for_its_graph(self, update, prefixes):
        """What to run on the one graph that this wraps, or None if this has to be a dataset.

        In pySHACL it is always a dataset, whose default graph is empty. So INSERT and DELETE with
        WHERE do nothing there, and INSERT DATA is an error.
        """
        if _native_view(self) is not None:
            return update
        from ._one_graph import for_one_graph

        return for_one_graph(update, prefixes)

    @property
    def _one_graph(self):
        """What guards requests for one graph, if a function in Python got this as a dataset."""
        queries = StoreQueries.of(self.impl)
        return None if queries is None or self.is_multi_graph else queries.one_graph

    def graph(self, identifier=None, base=None):
        if self._one_graph is not None:
            self._one_graph.graph(identifier, "graph()", self.impl.identifier)
            return self.impl
        return super().graph(identifier, base)

    def get_context(self, identifier):
        if self.is_multi_graph:
            return self.impl.graph(URIRef(identifier))
        if self._one_graph is not None:
            self._one_graph.graph(identifier, "get_context()", self.impl.identifier)
        return self.impl

    def remove_graph(self, g):
        if self._one_graph is not None:
            self._one_graph.remove(g, self.impl.identifier)
        return super().remove_graph(g)

    def remove_context(self, context):
        if self._one_graph is not None:
            self._one_graph.remove(context, self.impl.identifier)
        return super().remove_context(context)

    def with_locked_context(self, identifier):
        if not self.is_multi_graph:
            raise ValueError("Cannot create a locked context on a non-dataset graph")
        context = self.get_context(identifier)
        return RdfLibDataGraph(context.store, context, context)

    def clone(self, destination=None, identifier=None):
        _reject_native_store_graph(self)
        from .rdf import merge_graph

        native = _native_view(self)
        if native is not None and destination is None:
            if (
                identifier is not None
                and not self.is_multi_graph
                and identifier != native.identifier
            ):
                result = type(native)(identifier=identifier, bind_namespaces="none")
                result += native
                for prefix, namespace in native.namespaces():
                    result.bind(prefix, namespace)
            else:
                result = native.copy()
                if self.is_multi_graph:
                    # A copy has forgotten which graph is the default one.
                    result.default_graph = result.graph(native.default_graph.identifier)
            return DataGraph.from_rdflib(result)
        if destination is not None:
            result = destination
        elif self.is_multi_graph:
            result = Dataset(default_union=self.impl.default_union)
            result.default_graph = result.graph(self.impl.default_graph.identifier)
        else:
            selected = self.impl.identifier if identifier is None else identifier
            result = Graph(identifier=selected)
        result = merge_graph(result, self.impl)
        for prefix, namespace in self.impl.namespaces():
            result.bind(prefix, namespace)
        if destination is None:
            StoreQueries.pass_on(self, result)
        return DataGraph.from_rdflib(result)

    def cbd(self, resource, *, target_graph=None, **options):
        result = super().cbd(resource, target_graph=target_graph, **options)
        return StoreQueries.pass_on(self, result, part=True) if target_graph is None else result

    def register_custom_function(
        self,
        function_name,
        rdflib_fn,
        oxigraph_fn=None,
        override=False,
        raw=False,
        is_aggregate=False,
    ):
        load("rdflib.plugins.sparql")
        from rdflib.plugins.sparql.operators import register_custom_function

        register_custom_function(function_name, rdflib_fn, override, raw)

    def unregister_custom_function(self, function_name, rdflib_fn, oxigraph_fn=None):
        load("rdflib.plugins.sparql")
        from rdflib.plugins.sparql.operators import unregister_custom_function

        unregister_custom_function(function_name, rdflib_fn)
