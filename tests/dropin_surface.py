"""Compare the alias-served ``pyshacl`` surface with the real pySHACL 0.40.2 source.

pySHACL's own modules are walked with :mod:`pkgutil`; each module's public
surface is read from its source with :mod:`ast` (top-level definitions,
assignments and names imported from pySHACL itself), then looked up on the
``pyshacl_turbo.compat`` module that the start-up alias serves under the same
name (ADR 0049). Callables are compared by parameter names, kinds and defaults;
annotations are ignored because they differ only in spelling.
"""

import ast
import importlib
import inspect
import pkgutil
from pathlib import Path

REFERENCE = "pyshacl"
MIRROR = "pyshacl_turbo.compat"


class Surface:
    """The public surface of one reference module and its gaps in the mirror."""

    def __init__(self, reference_name):
        self.reference_name = reference_name
        self.reference_error = None
        try:
            self.reference = importlib.import_module(reference_name)
        except (ImportError, RuntimeError) as error:
            # Needs an optional pySHACL dependency: pyduktape2 (extras.js), sanic (sh_http).
            self.reference = None
            self.reference_error = describe(error)
        self.mirror_name = MIRROR + reference_name[len(REFERENCE) :]

    @classmethod
    def walk(cls):
        root = importlib.import_module(REFERENCE)
        yield cls(REFERENCE)
        for info in pkgutil.walk_packages(root.__path__, REFERENCE + "."):
            leaf = info.name.rsplit(".", 1)[-1]
            if leaf.startswith(("_", "test")):
                continue
            yield cls(info.name)

    def public_names(self):
        source = Path(inspect.getfile(self.reference)).read_text(encoding="utf-8")
        names = set(getattr(self.reference, "__all__", ()))
        for node in ast.parse(source).body:
            names.update(self._defined(node))
        return sorted(name for name in names if not name.startswith("_"))

    def _defined(self, node):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            yield node.name
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    yield target.id
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            yield node.target.id
        elif isinstance(node, ast.ImportFrom) and self._reexported(node):
            for alias in node.names:
                yield alias.asname or alias.name
        elif isinstance(node, ast.If):
            # pySHACL can set such a name later, when it first needs it.
            typing_only = isinstance(node.test, ast.Name) and node.test.id == "TYPE_CHECKING"
            for child in node.orelse if typing_only else node.body + node.orelse:
                yield from self._defined(child)
        elif isinstance(node, ast.Try):
            for child in node.body:
                yield from self._defined(child)

    def _reexported(self, node):
        # Only a package barrel re-exports what it imports from pySHACL itself; a
        # plain module's own imports are incidental and not its public surface.
        internal = node.level > 0 or (node.module or "").split(".")[0] == REFERENCE
        return internal and hasattr(self.reference, "__path__")

    def gaps(self):
        try:
            mirror = importlib.import_module(self.mirror_name)
        except (ImportError, RuntimeError) as error:
            # Without the optional dependency, the mirror must fail exactly like pySHACL.
            if self.reference_error is None or describe(error) != self.reference_error:
                yield f"module {self.reference_name}"
            return
        if self.reference is None:
            yield f"module {self.reference_name}"
            return
        for name in self.public_names():
            if not hasattr(self.reference, name):
                continue  # Guarded by an optional dependency that is not installed.
            qualified = f"{self.reference_name}.{name}"
            if not hasattr(mirror, name):
                yield f"name {qualified}"
                continue
            yield from compare(qualified, getattr(self.reference, name), getattr(mirror, name))


def describe(error):
    """An import failure's kind and message; a missing module is compared by name."""
    if isinstance(error, ModuleNotFoundError):
        return ("ModuleNotFoundError", error.name)
    return (type(error).__name__, str(error))


def compare(qualified, reference, mirror):
    if inspect.isclass(reference):
        if not inspect.isclass(mirror):
            yield f"kind {qualified}"
            return
        for attribute in class_attributes(reference):
            if not hasattr(mirror, attribute):
                yield f"attribute {qualified}.{attribute}"
                continue
            theirs = inspect.getattr_static(reference, attribute)
            ours = inspect.getattr_static(mirror, attribute)
            if callable(theirs) and not inspect.isclass(theirs):
                yield from compare_signature(
                    f"{qualified}.{attribute}", unwrap(theirs), unwrap(ours)
                )
    elif inspect.isfunction(reference) or inspect.isbuiltin(reference):
        yield from compare_signature(qualified, reference, mirror)


def class_attributes(cls):
    names = set()
    for klass in cls.__mro__:
        if klass.__module__.split(".")[0] != REFERENCE:
            continue
        names.update(
            name
            for name in vars(klass)
            if not name.startswith("_") or name in ("__init__", "__call__")
        )
    return sorted(names)


def unwrap(value):
    if isinstance(value, (staticmethod, classmethod)):
        return value.__func__
    return value


def signature(function):
    try:
        return inspect.signature(function)
    except (TypeError, ValueError):
        return None


POSITIONAL = (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
KEYWORD = (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
VARIADIC = (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD)


def accepts_every_reference_call(reference, mirror):
    """True when every call the reference accepts binds the same way on the mirror.

    The mirror may add parameters only if they have defaults (pySHACL takes those
    options through ``**kwargs``); every reference parameter keeps its name,
    position, keyword use and default. Annotations are ignored.
    """
    theirs = list(reference.parameters.values())
    ours = {parameter.name: parameter for parameter in mirror.parameters.values()}
    ordered = [p.name for p in mirror.parameters.values() if p.kind in POSITIONAL]
    expected = [p.name for p in theirs if p.kind in POSITIONAL]
    if ordered[: len(expected)] != expected:
        return False
    for parameter in theirs:
        if parameter.kind in VARIADIC:
            if not any(p.kind == parameter.kind for p in ours.values()):
                return False
            continue
        mine = ours.get(parameter.name)
        if mine is None or repr(mine.default) != repr(parameter.default):
            return False
        if parameter.kind in KEYWORD and mine.kind not in KEYWORD:
            return False
    names = {parameter.name for parameter in theirs}
    return all(
        p.kind in VARIADIC or p.default is not inspect.Parameter.empty
        for name, p in ours.items()
        if name not in names
    )


def compare_signature(qualified, reference, mirror):
    if not callable(mirror):
        yield f"kind {qualified}"
        return
    expected = signature(reference)
    actual = signature(mirror)
    if expected is None:
        return
    if actual is None or not accepts_every_reference_call(expected, actual):
        yield f"signature {qualified}"


def all_gaps():
    gaps = set()
    for surface in Surface.walk():
        gaps.update(surface.gaps())
    return gaps
