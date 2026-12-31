"""What a function in Python changes in the data that it gets.

The function gets a copy of RDFLib, so without this its changes would never reach the data that
the caller lets validation or rules change.
"""

import sys
import warnings

from rdflib.graph import Graph
from rdflib.store import Store

from ._inferred import _unwrapped as unwrapped
from .errors import RemovedStatementWarning
from .graph_abstraction import DataGraph
from .rdf import is_oxigraph_store

_PACKAGE = __name__.partition(".")[0]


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
            # A pattern to remove can fit other statements of the caller.
            found = [statement for statement, _ in store.triples(triple, context)]
            if self._kind == "remove":
                self._changes.remove(found)
            else:
                self._changes.add(tuple(triple), new=not found)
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
    """The statements that functions add and remove, each with the last thing done to it."""

    def __init__(self):
        # bounded: what the functions of the caller change themselves.
        self._added, self._removed = {}, {}
        # What the engine does not know, because only functions have added it.
        self._own = {}

    def note(self, graph):
        """Note from now on what changes in the copy that functions get.

        After a rule they get a new copy, without what functions have added before.
        """
        for triple in self._own:
            graph.add(triple)
        for kind in ("add", "remove"):
            setattr(graph.store, kind, _Noting(graph, kind, self))
        # A store can have one of its own that does not call its add().
        graph.store.addN = _AddingEach(graph.store)

    def add(self, triple, *, new):
        self._added[triple] = None
        if new:
            self._own[triple] = None

    def remove(self, triples):
        for triple in triples:
            self._added.pop(triple, None)
            self._own.pop(triple, None)
            self._removed[triple] = None

    def write(self, *targets, has_rules):
        """Do the same in each graph, dataset or pyoxigraph store; one can be there twice.

        The engine does not say when a rule has made a statement, nor that it has made one that
        is there already. So if rules run, nobody knows whether one made it after the removal.
        """
        if not self._added and not self._removed:
            return
        keeps = bool(self._removed) and has_rules()
        kept = set()
        for target in {id(each): each for each in map(unwrapped, targets)}.values():
            if is_oxigraph_store(target):
                wrapper = DataGraph(target)
                # The function has all graphs as one, so it removes a statement from each.
                wrapper.default_union = True
            elif isinstance(target, Graph):
                wrapper = DataGraph.from_rdflib(target)
            else:
                # Text of the caller, which nothing can change.
                continue
            for triple in self._removed:
                if not keeps:
                    wrapper.remove(triple)
                # The function had the statements of all graphs, also if the dataset is no union.
                elif triple not in self._added and any(
                    True for _ in wrapper.quads((*triple, None))
                ):
                    kept.add(triple)
            for triple in self._added:
                wrapper.add(triple)
        if kept:
            warnings.warn(RemovedStatementWarning(len(kept)), stacklevel=_level_of_caller())


def _level_of_caller():
    """The `stacklevel` for the code that called this package."""
    level, frame = 1, sys._getframe(1)
    while frame.f_back and frame.f_globals.get("__name__", "").startswith(_PACKAGE):
        level, frame = level + 1, frame.f_back
    return level
