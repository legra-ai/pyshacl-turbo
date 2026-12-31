"""The functions of a shapes graph, for the queries of functions in Python.

The engine runs a `sh:SPARQLFunction` itself. A function in Python queries a graph of RDFLib, which
finds functions in one table for the whole process. pySHACL puts its functions there while it
validates, where other threads, and the engine, find them too. Here that table stays as it is:
RDFLib's translation of a query has an expression for each call, with the Python function that
evaluates it, and the expressions that call a function of the shapes get another one.
"""

from collections import OrderedDict
from contextlib import contextmanager, nullcontext
from functools import cache, partial
from types import MethodType

import rdflib
from rdflib import RDF, SH, URIRef, plugin
from rdflib.graph import Graph
from rdflib.plugins.sparql.algebra import translateQuery, translateUpdate
from rdflib.plugins.sparql.evaluate import evalQuery
from rdflib.plugins.sparql.operators import Function
from rdflib.plugins.sparql.parser import parseQuery, parseUpdate
from rdflib.plugins.sparql.parserutils import CompValue
from rdflib.plugins.sparql.processor import (
    SPARQLProcessor,
    SPARQLResult,
    SPARQLUpdateProcessor,
)
from rdflib.plugins.sparql.sparql import Query, SPARQLError, Update
from rdflib.plugins.sparql.update import evalUpdate
from rdflib.query import Processor, Result, UpdateProcessor
from rdflib.term import Node

from ._loading import load
from ._store_queries import READING_SPARQL, StoreQueries
from .errors import ReportableRuntimeError

# How many queries one validation remembers in RDFLib's translation. A function in Python often asks
# the same for each node.
_MOST_TRANSLATED = 128


class ShapeFunctions:
    """The functions that the queries of one validation find, besides those of the program."""

    def __init__(self, shapes_graph, *, js, around=None):
        if shapes_graph is not None:
            with READING_SPARQL:
                _check_rdflib()
        # Shapes can have many functions, and a query names few. So a function is prepared when a
        # query names it. A validation that a function starts also finds those around it.
        self._makers = dict(around._makers) if around else {}
        self._prepared = {}
        self._translated = {}
        if shapes_graph is None:
            return
        nodes = shapes_graph.graph.subjects
        if js:
            for node in nodes(RDF.type, SH.JSFunction):
                self._makers[node] = partial(self._in_javascript, node, shapes_graph)
        for node in nodes(RDF.type, SH.SPARQLFunction):
            self._makers[node] = partial(self._in_sparql, node, shapes_graph)

    def _named(self, name):
        """What RDFLib has to call for this name, or None if it is not one of these functions."""
        if name not in self._makers:
            return None
        if name not in self._prepared:
            self._prepared[name] = self._makers[name]()
        return self._prepared[name]

    def query(self, statement, prefixes, bindings, graph, *, base=None, DEBUG=False, **options):
        """The result of a query, as RDFLib gives it. Its calls find these functions too."""
        if options:
            # RDFLib knows no others, and says so.
            raise NotImplementedError
        query, calls = self._with_calls(statement, Query, prefixes, base)
        with _answered_here() if calls else nullcontext():
            return SPARQLResult(evalQuery(graph, query, bindings, base))

    def update(self, statement, prefixes, bindings, graph, **options):
        """The same for an update."""
        if options:
            raise NotImplementedError
        update, _ = self._with_calls(statement, Update, prefixes)
        with _answered_here():
            return evalUpdate(graph, update, bindings)

    def _with_calls(self, given, kind, prefixes, base=None):
        """A query or update that calls these functions, and whether it has such a call.

        RDFLib's translation decides, and the same translation is evaluated.
        """
        statement = (
            self._translate(given, kind, prefixes, base) if isinstance(given, str) else given
        )
        found = []
        if isinstance(statement, kind):
            algebra = self._copy(statement.algebra, found)
        # Without a call, RDFLib does the same with a text, unless the program has replaced what
        # evaluates SPARQL there. A prepared query need not be read again.
        if not found and not (isinstance(given, str) and _evaluates(kind)):
            raise NotImplementedError
        return kind(statement.prologue, algebra), bool(found)

    def _translate(self, text, kind, prefixes, base):
        if kind is Update:
            # RDFLib makes the new blank nodes of INSERT DATA while it reads the text.
            with READING_SPARQL:
                return translateUpdate(parseUpdate(text), initNs=prefixes)
        # RDFLib also makes the literals while it reads, and this decides their form.
        key = text, base, tuple(prefixes.items()), rdflib.NORMALIZE_LITERALS
        # Another thread can clear them at any time.
        statement = self._translated.get(key)
        if statement is None:
            with READING_SPARQL:
                statement = translateQuery(parseQuery(text), base, prefixes)
            if len(self._translated) >= _MOST_TRANSLATED:
                self._translated.clear()
            self._translated[key] = statement
        return statement

    def _copy(self, part, found):
        # RDFLib keeps the current row in an expression, so an evaluation needs one of its own.
        if isinstance(part, (list, tuple)):
            return type(part)([self._copy(item, found) for item in part])
        if not isinstance(part, CompValue):
            return part
        copy = type(part).__new__(type(part))
        # RDFLib's own access looks up the value in the current row.
        for name, value in dict.items(part):
            OrderedDict.__setitem__(copy, name, self._copy(value, found))
        for name, value in vars(part).items():
            if isinstance(value, MethodType):
                evaluate = value.__func__
                if evaluate is Function and (call := self._named(dict.get(part, "iri"))):
                    found.append(call)
                    evaluate = call
                value = MethodType(evaluate, copy)
            vars(copy)[name] = None if name == "ctx" else self._copy(value, found)
        return copy

    def _in_sparql(self, node, shapes_graph):
        load("pyshacl_turbo_ported.functions.shacl_function")
        from pyshacl_turbo_ported.functions.shacl_function import NoValueError, SPARQLFunction

        function = SPARQLFunction(node, shapes_graph)
        query = function.execute_ask if function.ask else function.execute_select

        def run(graph, given):
            # Only the parameters are given. pySHACL 0.40.2 gives the variables of the calling query
            # too, so that `?t` in the function is the `?t` of the caller.
            try:
                value = query(_Asked(graph, self), given)
            except NoValueError:
                return None
            # pySHACL 0.40.2 gives an empty list if there is no row.
            return None if isinstance(value, list) else value

        return self._for_rdflib(function, run)

    def _in_javascript(self, node, shapes_graph):
        load("pyshacl_turbo_ported.extras.js.function")
        from pyshacl_turbo_ported.extras.js.function import JSFunction

        function = JSFunction(node, shapes_graph)

        def run(graph, given):
            ordered = [given.get(p.localname) for p in function.get_params_in_order()]
            value = function.execute(graph, *ordered)
            return getattr(value, "inner", value)

        return self._for_rdflib(function, run)

    def _for_rdflib(self, function, run):
        """What RDFLib calls with an expression: `run` gets the graph and the parameters by name."""
        name = function.node.n3()

        def call(expression, context):
            # A SPARQLError means "no value" here, for this row only. In `run` it is a failure.
            with _failures(f"An argument of the function {name}", besides=(SPARQLError,)):
                given = _arguments(function, expression)
            with _failures(f"The function {name} of the shapes graph"):
                value = run(context.ctx.graph, given)
            if value is None:
                raise SPARQLError(f"The function {name} has no value.")
            return value

        return call


@contextmanager
def _failures(what, besides=()):
    """Let a failure of the function reach the caller of the validation.

    RDFLib takes a SPARQLError in an expression for "no value" and can lose a KeyError. list() of
    a result loses a TypeError, and all rows with it, because it asks for the length first.
    """
    try:
        yield
    except (ReportableRuntimeError, *besides):
        raise
    except Exception as error:
        raise ReportableRuntimeError(f"{what} failed: {error!r}") from error


def _arguments(function, expression):
    """The parameters with a value. The last ones can be left out if they are optional."""
    parameters = function.get_params_in_order()
    # RDFLib has evaluated them, and raises a SPARQLError for a variable without a value.
    # `expression.expr` would turn a KeyError in one of them into "no arguments".
    arguments = []
    if "expr" in expression:
        arguments = expression["expr"]
    for argument in arguments:
        # The error of an expression, such as 1/0, takes the place of its value.
        if isinstance(argument, SPARQLError):
            raise argument
        if argument is None:
            raise SPARQLError("An argument has no value.")
        if not isinstance(argument, Node):
            # From a function of the program.
            raise TypeError(f"{argument!r} is no term of RDF")
    left_out = parameters[len(arguments) :]
    if len(arguments) > len(parameters) or not all(p.optional for p in left_out):
        raise SPARQLError(f"Wrong number of arguments for {function.node.n3()}.")
    pairs = zip(parameters, arguments, strict=False)
    return {parameter.localname: argument for parameter, argument in pairs}


class _Asked:
    """The graph for the query of a function of the shapes, which can call the others."""

    def __init__(self, graph, functions):
        self._graph, self._functions = graph, functions

    def query(self, text, initBindings):
        graph = self._graph
        one_graph = StoreQueries.of(graph).one_graph
        if one_graph is not None:
            one_graph.check(text, dict(graph.namespaces()), None)
        try:
            return self._functions.query(text, dict(graph.namespaces()), initBindings, graph)
        except NotImplementedError:
            return graph.query(text, initBindings=initBindings, use_store_provided=False)


@contextmanager
def _answered_here():
    """RDFLib would answer again, without these functions, after a NotImplementedError."""
    try:
        yield
    except NotImplementedError as error:
        raise ReportableRuntimeError(
            f"A query or update of a function in Python failed: {error!r}"
        ) from error


def _evaluates(kind):
    """Whether RDFLib itself evaluates a query or update, and not a plugin of the program."""
    if kind is Query:
        return (
            plugin.get("sparql", Processor) is SPARQLProcessor
            and plugin.get("sparql", Result) is SPARQLResult
        )
    return plugin.get("sparql", UpdateProcessor) is SPARQLUpdateProcessor


@cache
def _check_rdflib():
    """Fail if a new RDFLib has another form, because its queries would silently find nothing."""
    name = URIRef("urn:pyshacl-turbo:check")
    called = []

    def call(expression, context):
        called.append(expression["expr"])
        return rdflib.Literal(True)

    functions = object.__new__(ShapeFunctions)
    functions._makers, functions._prepared = {name: None}, {name: call}
    functions._translated = {}
    graph = StoreQueries.add(Graph().add((name, name, name)), lambda: functions)
    text = """SELECT ?a { ?s ?p ?o BIND(CALL(1) AS ?a) FILTER(CALL(2) && EXISTS { ?s ?p ?o
        FILTER(CALL(3)) }) OPTIONAL { ?s ?p ?o FILTER(CALL(4)) } }""".replace("CALL", name.n3())
    try:
        rows = [tuple(row) for row in graph.query(text)]
    except Exception as error:  # noqa: BLE001 - whatever it is, the form is another one
        rows = error
    numbers = {argument.toPython() for (argument,) in called}
    if rows != [(rdflib.Literal(True),)] or numbers != {1, 2, 3, 4}:
        raise ReportableRuntimeError(
            f"RDFLib {rdflib.__version__} evaluates queries in a way that this version of "
            "pyshacl-turbo does not know, so a query of a function in Python cannot call the "
            f"functions of the shapes graph. Use another version of RDFLib. ({rows!r}, {called!r})"
        )
