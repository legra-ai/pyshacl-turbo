"""The functions of a shapes graph, for the queries of functions in Python.

The engine runs a `sh:SPARQLFunction` itself. A function in Python queries a graph of RDFLib, which
finds functions in one table for the whole process. Like pySHACL, a validation puts its functions
there while it runs. Validations that run at the same time can give one name different meanings, so
each entry of the table looks up the functions of the validation that is making the call.
"""

from contextlib import contextmanager
from contextvars import ContextVar
from threading import Lock
from typing import ClassVar

from rdflib import RDF, SH
from rdflib.plugins.sparql import operators
from rdflib.plugins.sparql.sparql import SPARQLError

from .errors import ReportableRuntimeError

# The functions of the validations that are running here: of one that a function of another one
# started, and of that other one, in this order.
_CURRENT = ContextVar("functions of the running validations", default=())
_LOCK = Lock()


class _Entry:
    """What RDFLib's table has for one name, as long as a validation uses it."""

    in_table: ClassVar = {}

    def __init__(self, name):
        self.name = name
        self.users = []
        self.of_the_program = None

    def __call__(self, expression, context):
        for functions in _CURRENT.get():
            if self.name in functions:
                return functions[self.name](expression, context)
        # Another thread, of the program or started by a function.
        if self.of_the_program is not None:
            return _as_rdflib(*self.of_the_program, expression, context)
        users = self.users[:]
        if len(users) == 1:
            return users[0][self.name](expression, context)
        raise ReportableRuntimeError(
            f"A query in a thread of its own calls {self.name.n3()}, and several validations "
            "with a function of that name are running. Run the query in the thread in which "
            "your function was called, or in a copy of its context (contextvars.copy_context)."
        )

    @classmethod
    def add(cls, name, functions):
        entry = cls.in_table.setdefault(name, cls(name))
        entry.users.append(functions)
        found = operators._CUSTOM_FUNCTIONS.get(name)
        if found is None or found[0] is not entry:
            # What the program has registered, also since an earlier validation started.
            entry.of_the_program = found
            operators._CUSTOM_FUNCTIONS[name] = (entry, True)

    @classmethod
    def remove(cls, name, functions):
        entry = cls.in_table.get(name)
        if entry is None:
            return
        entry.users = [user for user in entry.users if user is not functions]
        if entry.users:
            return
        del cls.in_table[name]
        found = operators._CUSTOM_FUNCTIONS.get(name)
        if found is None or found[0] is not entry:
            # The program has removed it or registered another one, and that stays.
            return
        if entry.of_the_program is None:
            del operators._CUSTOM_FUNCTIONS[name]
        else:
            operators._CUSTOM_FUNCTIONS[name] = entry.of_the_program


def _as_rdflib(function, raw, expression, context):
    """Call a function of the program as RDFLib does."""
    if raw:
        return function(expression, context)
    try:
        return function(*expression.expr)
    except TypeError as error:
        raise SPARQLError(*error.args) from error


def while_running(shapes_graph, *, js):
    """A context in which RDFLib's queries can call the functions of these shapes."""
    functions = {
        node: _in_sparql(node, shapes_graph)
        for node in shapes_graph.graph.subjects(RDF.type, SH.SPARQLFunction)
    }
    if js:
        for node in shapes_graph.graph.subjects(RDF.type, SH.JSFunction):
            functions.setdefault(node, _in_javascript(node, shapes_graph))
    return _callable(functions)


@contextmanager
def _callable(functions):
    token = None
    try:
        with _LOCK:
            for name in functions:
                _Entry.add(name, functions)
        token = _CURRENT.set((functions, *_CURRENT.get()))
        yield
    finally:
        with _LOCK:
            for name in functions:
                _Entry.remove(name, functions)
        if token is not None:
            _CURRENT.reset(token)


def _in_sparql(node, shapes_graph):
    from pyshacl_turbo_ported.functions.shacl_function import SPARQLFunction

    function = SPARQLFunction(node, shapes_graph)

    def call(expression, context):
        # Only the parameters are given. pySHACL 0.40.2 gives the variables of the calling query
        # too, so that `?t` in the function is the `?t` of the caller.
        given = _arguments(function, expression, context)
        run = function.execute_ask if function.ask else function.execute_select
        with _failures(node):
            value = run(context.ctx.graph, given)
        # pySHACL 0.40.2 gives an empty list if there is no row.
        return _value(None if isinstance(value, list) else value)

    return call


def _in_javascript(node, shapes_graph):
    from pyshacl_turbo_ported.extras.js.function import JSFunction

    function = JSFunction(node, shapes_graph)

    def call(expression, context):
        given = _arguments(function, expression, context)
        ordered = [given.get(p.localname) for p in function.get_params_in_order()]
        with _failures(node):
            value = function.execute(context.ctx.graph, *ordered)
        return _value(getattr(value, "inner", value))

    return call


@contextmanager
def _failures(name):
    """Let a failure of the function itself reach the caller of the validation.

    Within an expression, RDFLib takes a SPARQLError for "no value" and can lose a KeyError.
    list() of a result loses a TypeError, because it asks for the length first.
    """
    try:
        yield
    except (SPARQLError, KeyError, TypeError) as error:
        raise ReportableRuntimeError(
            f"The function {name.n3()} of the shapes graph failed: {error!r}"
        ) from error


def _value(value):
    if value is None:
        raise SPARQLError("A function of the shapes graph has no value.")
    return value


def _arguments(function, expression, context):
    """The parameters with a value. The last ones can be left out if they are optional."""
    parameters = function.get_params_in_order()
    arguments = expression.expr or []
    left_out = parameters[len(arguments) :]
    if len(arguments) > len(parameters) or not all(p.optional for p in left_out):
        raise SPARQLError(f"Wrong number of arguments for {function.node.n3()}.")
    # RDFLib raises a SPARQLError for an argument without a value.
    pairs = zip(parameters, arguments, strict=False)
    return {parameter.localname: context[argument] for parameter, argument in pairs}
