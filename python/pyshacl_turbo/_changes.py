"""What a function in Python changes in the data that it gets.

The function gets a copy of RDFLib, so without this its changes would never reach the data that
the caller lets validation or rules change.
"""

from rdflib.store import Store

from ._inferred import _unwrapped as unwrapped
from .graph_abstraction import DataGraph
from .rdf import is_oxigraph_store


class _Noting:
    """`store.add` or `store.remove`, which also notes what changes."""

    def __init__(self, graph, kind, changes):
        self._store = graph.store
        self._name = graph.identifier
        self._kind = kind
        self._changes = changes

    def __call__(self, triple, context=None, **options):
        store = self._store
        # Another graph over this store is no part of the data.
        if context is None or getattr(context, "identifier", context) == self._name:
            if self._kind == "add":
                self._changes.append(("add", tuple(triple)))
            else:
                # The same pattern can fit other statements of the caller.
                found = [statement for statement, _ in store.triples(triple, context)]
                self._changes.extend(("remove", statement) for statement in found)
        return getattr(type(store), self._kind)(store, triple, context, **options)

    def __reduce__(self):
        # Changes of a copy are of no interest.
        return getattr, (self._store, self._kind)


class _AddingEach:
    """`store.addN`, which adds the statements one by one."""

    def __init__(self, store):
        self._store = store

    def __call__(self, quads):
        Store.addN(self._store, quads)

    def __reduce__(self):
        return getattr, (self._store, "addN")


class Changes:
    """The statements that functions add and remove, in their order."""

    def __init__(self):
        # bounded: what the functions of the caller change themselves.
        self._changes = []

    def note(self, graph):
        """Note from now on what changes in the copy that functions get."""
        for kind in ("add", "remove"):
            setattr(graph.store, kind, _Noting(graph, kind, self._changes))
        # A store can have one of its own that does not call its add().
        graph.store.addN = _AddingEach(graph.store)

    def write(self, *targets):
        """Do the same in each graph, dataset or pyoxigraph store; one can be there twice."""
        if not self._changes:
            return
        for target in {id(each): each for each in map(unwrapped, targets)}.values():
            if is_oxigraph_store(target):
                wrapper = DataGraph(target)
                # The function has all graphs as one, so it removes a statement from each.
                wrapper.default_union = True
            else:
                wrapper = DataGraph.from_rdflib(target)
            for kind, triple in self._changes:
                getattr(wrapper, kind)(triple)
