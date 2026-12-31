"""What a function in Python cannot ask of a dataset: one of its graphs.

The engine hands a function all graphs of a dataset as one graph, without their names. A
request for one graph would silently get the statements of all, so it is an error. What the
caller gave decides that, and the name that is asked for: a graph with this name that is empty
or missing has no statements, so the answer would be wrong too. Only the default graph has an
answer, by its own name, if no other graph has statements.
"""

import re
from functools import cache, partial

from rdflib.graph import DATASET_DEFAULT_GRAPH_ID, Dataset, Graph

from ._loading import load
from ._store_queries import READING_SPARQL
from .errors import ReportableRuntimeError

# RDFLib reads \u and \U before anything else, so a word can hide in them.
_MAY_NAME_GRAPHS = re.compile(r"from|graph|\\u", re.IGNORECASE)
# What else than a graph can make an update one that needs a look.
_MAY_DELETE_OR_NAME = re.compile(
    r"graph|delete|clear|drop|create|load|add|move|copy|with|using|\\u", re.IGNORECASE
)

_MAY_NAME_OR_CLEAR = re.compile(
    r"graph|clear|drop|create|load|add|move|copy|with|using|\\u", re.IGNORECASE
)


class Given:
    """What the caller gave as data."""

    def __init__(self, data, *, copied, added=False, changes=None):
        """Say what pySHACL would do with it.

        `copied`: it validates a copy, in which the graphs of a ConjunctiveGraph are one graph.
        `added`: inference or an ontology adds statements, which get a graph of their own.
        """
        # Notes what functions change in it, if that has to reach the caller.
        self.changes = changes
        self._several = isinstance(data, (list, tuple)) and len(data) > 1
        if isinstance(data, (list, tuple)) and len(data) == 1:
            data = data[0]
        self._data = _unwrapped(data)
        self._copied = copied
        self._added = added
        # The graphs with statements of several sources, which are one graph afterwards.
        self._named = set()

    def note(self, source):
        """Remember the named graphs of one of several sources."""
        default, names = _names(source)
        self._named |= {name for name, filled in names.items() if filled and name != default}

    def one_graph(self, prepared):
        """What guards the requests of a function, or None. `prepared` is what is validated."""
        given = self._data
        if self._several or not isinstance(given, Graph):
            return OneGraph(partial(self._read, prepared), added=self._added)
        if isinstance(given, Dataset):
            return OneGraph(partial(_names, given), added=self._added)
        if given.context_aware and not self._copied:
            return ContextsOfOneGraph(partial(_names, given), added=self._added)
        return None

    def _read(self, prepared):
        from .rdf import load_from_source

        default, names = _names(load_from_source(_unwrapped(prepared)))
        return default, names | dict.fromkeys(self._named, True)


def _unwrapped(data):
    from .graph_abstraction import DataGraph

    while isinstance(data, DataGraph):
        data = data.impl
    return data


def _names(graph):
    """The name of the default graph, and for the name of each graph if it has statements."""
    from .rdf import _default_context, _legacy_context_graph

    if not graph.context_aware:
        return str(DATASET_DEFAULT_GRAPH_ID), {}
    graphs = graph.contexts() if _legacy_context_graph(graph) else graph.graphs()
    names = {str(each.identifier): any(True for _ in each) for each in graphs}
    return str(_default_context(graph).identifier), names


class OneGraph:
    """The graphs of a dataset, of which functions see one graph with all statements."""

    def __init__(self, names, *, added=False):
        # Only the first request looks for them.
        self._names = cache(names)
        self._added = added

    def _default_is_all(self):
        """Whether no other graph than the default one has statements."""
        default, names = self._names()
        return not self._added and not any(
            filled for name, filled in names.items() if name != default
        )

    def _is_all(self, name):
        """Whether the graph with this name has all statements."""
        return str(name) == self._names()[0] and self._default_is_all()

    def graph(self, name, request, same=None):
        """Raise an error if one graph is asked for, unless it has all statements.

        `same` is the name of the graph that the function has, which is what a list gives.
        """
        name = getattr(name, "identifier", name)
        if name is not None and same is not None and str(name) == str(same):
            name = self._names()[0]
        if not self._is_all(name):
            self._refuse(request)

    # quads() with a graph is the same request; only a ConjunctiveGraph makes a difference.
    quads = graph

    def remove(self, graph, same):
        """Raise an error if a graph is removed, unless it has all statements."""
        self.graph(graph, "remove_graph() or remove_context()", same)

    def default_graph(self):
        """Raise an error if the default graph does not have all statements."""
        self.graph(self._names()[0], "default_graph")

    def every_graph(self):
        """Raise an error if a list of the graphs would have more than one."""
        default, names = self._names()
        # RDFLib always has the graph with this name.
        always = {default, str(DATASET_DEFAULT_GRAPH_ID)}
        if self._added or any(
            filled or name not in always for name, filled in names.items() if name != default
        ):
            self._refuse("graphs() or contexts()")

    def check(self, query, prefixes, base):
        """The same for a query, if it has FROM or GRAPH."""
        if isinstance(query, str):
            if not _MAY_NAME_GRAPHS.search(query):
                return
            # A validation that needs no SPARQL must not wait until this is loaded.
            load("rdflib.plugins.sparql")
            from rdflib.plugins.sparql.algebra import translateQuery
            from rdflib.plugins.sparql.parser import parseQuery

            with READING_SPARQL:
                query = translateQuery(parseQuery(query), base, prefixes)
        for clause in query.algebra.get("datasetClause") or ():
            # FROM NAMED leaves the default graph empty.
            if not clause.default or not self._is_all(clause.default):
                self._refuse("FROM in a query")
        if _has_graph(query.algebra):
            self._refuse("GRAPH in a query")

    def update(self, update, prefixes):
        """What to run for an update: the update itself, or one that says it for one graph.

        In pySHACL the default graph of the dataset has the statements of all graphs, so most
        operations are for all of them. Only what deletes from the default graph itself is an error
        if another graph has statements. This is decided for all operations before the first runs.
        """
        if isinstance(update, str):
            if not _MAY_DELETE_OR_NAME.search(update):
                return update
            load("rdflib.plugins.sparql")
            from rdflib.plugins.sparql.algebra import translateUpdate
            from rdflib.plugins.sparql.parser import parseUpdate

            with READING_SPARQL:
                translated = translateUpdate(parseUpdate(update), initNs=prefixes)
        else:
            translated = update
        operations = translated.algebra
        if any(map(_names_a_graph, operations)):
            self._refuse("an update that names a graph")
        if any(map(_is_for_the_default_graph, operations)) and not self._default_is_all():
            self._refuse("an update that deletes from the default graph only")
        return _clearing_one_graph(translated) or update

    @staticmethod
    def _refuse(request):
        raise ReportableRuntimeError(
            f"A function in Python asked for one graph of a dataset ({request}). This is not "
            "supported yet: the function gets all graphs as one, without their names. "
            "Queries and patterns without a graph work, and they read all graphs. INSERT, "
            "DELETE WHERE, DELETE DATA and CLEAR ALL work too, for all graphs. To use one graph, "
            "take your own dataset in the function. It does not have what inference and rules "
            "added."
        )


class ContextsOfOneGraph(OneGraph):
    """The graphs of a ConjunctiveGraph that pySHACL does not copy.

    pySHACL takes it for one graph, whatever name graph() and get_context() get. But queries and
    quads() do look at the names.
    """

    def __init__(self, names, *, added=False):
        # What inference adds is in no list of the graphs, but it can be in another graph.
        super().__init__(names)
        self._inferred = added

    def _default_is_all(self):
        return not self._inferred and super()._default_is_all()

    def graph(self, name, request, same=None):
        """Each name gives all statements."""

    def default_graph(self):
        """This is the graph with all statements."""

    def _is_all(self, name):
        return False

    def remove(self, graph, same):
        # In pySHACL this leaves all statements, whatever the graph is.
        self._refuse("remove_graph() or remove_context()")

    def quads(self, name, request, same=None):
        self._refuse(request)


_WHOLE_GRAPHS = ("Clear", "Drop")


def _names_a_graph(operation):
    """Whether an operation of an update is about a graph that has a name."""
    if operation.name in _WHOLE_GRAPHS:
        return operation.graphiri not in ("DEFAULT", "ALL")
    if operation.name in ("Create", "Add", "Move", "Copy"):
        return True
    parts = (operation, operation.delete, operation.insert)
    return bool(
        operation.graphiri
        or operation.using
        or operation.withClause
        or any(part and part.quads for part in parts)
        or _has_graph(operation.where)
    )


def _clearing_one_graph(update):
    """An update that clears the default graph for each CLEAR or DROP, or None if it has none.

    RDFLib looks for a list of graphs to run ALL, and for DROP of the default graph.
    """
    if not any(operation.name in _WHOLE_GRAPHS for operation in update.algebra):
        return None
    from rdflib.plugins.sparql.parserutils import CompValue
    from rdflib.plugins.sparql.sparql import Update

    clear = partial(CompValue, "Clear", graphiri="DEFAULT")
    return Update(
        update.prologue,
        [
            clear(prologue=each.prologue, silent=each.silent)
            if each.name in _WHOLE_GRAPHS
            else each
            for each in update.algebra
        ],
    )


def for_one_graph(update, prefixes):
    """What to run on a graph of RDFLib for an update, or None if the update names a graph."""
    translated = update
    if isinstance(update, str):
        if not _MAY_NAME_OR_CLEAR.search(update):
            return update
        load("rdflib.plugins.sparql")
        from rdflib.plugins.sparql.algebra import translateUpdate
        from rdflib.plugins.sparql.parser import parseUpdate

        with READING_SPARQL:
            translated = translateUpdate(parseUpdate(update), initNs=prefixes)
    if any(each.name == "Load" or _names_a_graph(each) for each in translated.algebra):
        return None
    return _clearing_one_graph(translated) or update


def _is_for_the_default_graph(operation):
    """Whether an operation deletes from the default graph, and not from the others.

    pySHACL leaves everything at DROP DEFAULT. This is a fault of RDFLib, so here it does what
    SPARQL says.
    """
    if operation.name == "Drop":
        return operation.graphiri == "DEFAULT"
    return bool(operation.delete)


def _has_graph(part):
    # A part of a query is a dict with a name.
    if isinstance(part, dict):
        named = getattr(part, "name", None) == "Graph"
        # RDFLib keeps the translation of what EXISTS has as an attribute.
        inside = [*dict.values(part), *getattr(part, "__dict__", {}).values()]
        return named or any(map(_has_graph, inside))
    return isinstance(part, (list, tuple)) and any(map(_has_graph, part))
