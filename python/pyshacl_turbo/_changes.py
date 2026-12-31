"""What a function in Python changes in the data that it gets.

The function gets a copy of RDFLib, so without this its changes would never reach the data that
the caller lets validation or rules change.
"""

import sys
import warnings
from collections import Counter

from rdflib import BNode, Literal, URIRef
from rdflib.graph import Graph
from rdflib.store import Store

from ._inferred import _unwrapped as unwrapped
from .errors import RemovedStatementWarning, UnseenStatementWarning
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

    def __init__(self, *, writes=True):
        # Whether the changes have to reach the caller.
        self._writes = writes
        # bounded: what the functions of the caller change themselves.
        self._added, self._removed = {}, {}
        # What the engine does not know, because only functions have added it.
        self._own = {}
        # What the engine still has, although functions have removed it.
        self._gone = set()
        # What the engine has only from functions, and what they have removed of that since.
        self._taken, self._taken_back = set(), set()
        # What was gone when the last rule ended, and what of that a later function has missed if
        # a rule has made it again. The engine does not say so, because it still had it.
        self._gone_before, self._maybe_there, self._called_later = set(), set(), set()
        # What the running function changes, and what was different after one had ended.
        self._touched, self._unseen = {}, set()
        # The same since the last rule ended, each with the function that changed it.
        self._recent = {}
        # The functions with something in `_unseen`.
        self._by = set()
        # How many statements of a predicate only the rule itself can have missed, by function.
        self._missed_within = Counter()

    def note(self, graph):
        """Note from now on what changes in the copy that functions get.

        After a rule they get a new copy, which has only what the engine knows.
        """
        for triple in self._own:
            graph.add(triple)
        for triple in self._gone:
            graph.remove(triple)
        for kind in ("add", "remove"):
            setattr(graph.store, kind, _Noting(graph, kind, self))
        # A store can have one of its own that does not call its add().
        graph.store.addN = _AddingEach(graph.store)

    def add(self, triple, *, new):
        self._added[triple] = None
        if triple in self._gone:
            self._gone.discard(triple)
        elif triple in self._taken_back:
            self._taken_back.discard(triple)
            self._taken.add(triple)
        elif new:
            self._own[triple] = None
            self._touched[triple] = None

    def remove(self, triples):
        for triple in triples:
            self._added.pop(triple, None)
            if triple in self._own:
                del self._own[triple]
            else:
                gone = self._taken_back if triple in self._taken else self._gone
                self._taken.discard(triple)
                gone.add(triple)
                self._touched[triple] = None
            self._removed[triple] = None

    def ended(self, function):
        """Note that code in Python has ended: what runs next misses what it has changed.

        `function` is its name in the shapes, or what calls it there: a target or a shape.
        """
        if self._gone_before:
            self._maybe_there |= self._gone_before
            self._called_later.add(function)
        # In a rule that makes nothing new, many calls follow, which must not cost this again.
        self._gone_before = set()
        for t in self._touched:
            if t in self._own or t in self._gone or t in self._taken_back:
                self._recent[t, function] = None
        self._touched.clear()

    def _keep_unseen(self, *, after_a_rule):
        """Note what later parts miss, and what only the rest of the rule has missed."""
        for triple, function in self._recent:
            if after_a_rule and triple not in self._own and triple not in self._gone:
                # The engine now has the same as the functions.
                self._missed_within[function, triple[1]] += 1
            else:
                self._unseen.add(triple)
                self._by.add(function)
        self._recent.clear()

    def take(self):
        """What functions have added and the engine doesn't have, and what it has to take back.

        It takes them over after each rule, so that later rules, targets and constraints see
        them. What it has no place for, such as a statement about a literal, stays here.
        """
        taken = [
            (s, p, o)
            for s, p, o in self._own
            if isinstance(s, (URIRef, BNode))
            and isinstance(p, URIRef)
            and isinstance(o, (URIRef, BNode, Literal))
        ]
        for triple in taken:
            del self._own[triple]
        self._taken.update(taken)
        removed, self._taken_back = self._taken_back, set()
        self._keep_unseen(after_a_rule=True)
        self._gone_before = set(self._gone)
        return taken, list(removed)

    def finish(self, *targets, has_rules, readers):
        """Give the changes to the caller, and warn if the result can be another one without them.

        `readers` gives the `Readers` of these shapes.
        """
        self._keep_unseen(after_a_rule=False)
        kept = self._write(targets, has_rules) if self._writes else set()
        shapes = readers() if self._maybe_there or self._unseen or self._missed_within else None
        if self._maybe_there:
            predicates = {p for _, p, _ in self._maybe_there}
            made = shapes.made_between(self._by, self._called_later, predicates)
            kept |= {triple for triple in self._maybe_there if triple[1] in made}
        if kept:
            warnings.warn(RemovedStatementWarning(len(kept)), stacklevel=_level_of_caller())
        unseen = Counter(p for s, p, o in self._unseen if (s, p, o) not in kept)
        if unseen or self._missed_within:
            later = shapes.after(self._by) if unseen else None
            count = sum(n for p, n in unseen.items() if later.read(p))
            count += sum(
                n
                for (function, p), n in self._missed_within.items()
                if shapes.read_in_a_rule_that_calls(function, p)
            )
            if count:
                warnings.warn(UnseenStatementWarning(count), stacklevel=_level_of_caller())

    def _write(self, targets, has_rules):
        """Do the same in each graph, dataset or pyoxigraph store; one can be there twice.

        The engine does not say when a rule has made a statement, nor that it has made one that
        is there already. So if rules run, nobody knows whether one made it after the removal.
        """
        if not self._added and not self._removed:
            return set()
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
                # No rule has run since a function removed what the engine had from functions.
                if not keeps or triple in self._taken_back:
                    wrapper.remove(triple)
                # The function had the statements of all graphs, also if the dataset is no union.
                elif triple not in self._added and any(
                    True for _ in wrapper.quads((*triple, None))
                ):
                    kept.add(triple)
            for triple in self._added:
                wrapper.add(triple)
        return kept


def _level_of_caller():
    """The `stacklevel` for the code that called this package."""
    level, frame = 1, sys._getframe(1)
    while frame.f_back and frame.f_globals.get("__name__", "").startswith(_PACKAGE):
        level, frame = level + 1, frame.f_back
    return level
