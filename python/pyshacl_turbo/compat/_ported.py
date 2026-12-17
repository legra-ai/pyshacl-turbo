"""Serve a module of ``pyshacl_turbo_ported`` (pySHACL's own code) under its pySHACL name."""

import importlib
from types import ModuleType

_MODULE_IDENTITY = frozenset(
    {"__name__", "__file__", "__spec__", "__loader__", "__package__", "__path__", "__cached__"}
)


def mirror(namespace, source):
    """Bind every name of the ``source`` module, its ``__all__`` and ``__doc__`` included.

    The objects are shared, so module state such as the baked-in graph table is one table.
    A submodule the source package imported is bound as its ``pyshacl_turbo.compat`` mirror.
    """
    module = importlib.import_module(source)
    for name, value in vars(module).items():
        if name in _MODULE_IDENTITY or name == "__builtins__":
            continue
        if isinstance(value, ModuleType) and value.__name__ == f"{source}.{name}":
            value = importlib.import_module(f"{namespace['__name__']}.{name}")
        namespace[name] = value
