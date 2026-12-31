"""Modules that are loaded when they are first needed, and locks that a fork can meet.

A forked child has the locks of its parent, but not the threads that would free them. Python has
such a lock for each module while a thread loads it, so a child that needs the module waits for
ever. A fork therefore waits until nobody loads. Python also gives a thread a module that isn't
complete yet if two threads load modules that need each other, so only one of them loads at a time.
"""

import os
import warnings
from contextlib import contextmanager
from functools import partial
from importlib import import_module
from threading import RLock

# Loading RDFLib's SPARQL engine also loads the plugins that the program has for it. These, and a
# function that is called while a query is read, can wait for a thread that needs the lock. So
# nobody waits longer than this many seconds; it takes a fraction of a second to load everything.
LONGEST_WAIT = 10


def fork_waits_for(lock):
    """Let a fork wait for an RLock, so that nobody has it in the child."""
    if hasattr(os, "register_at_fork"):
        os.register_at_fork(
            before=partial(_wait, lock),
            after_in_parent=partial(_free, lock),
            after_in_child=partial(_free_in_the_child, lock),
        )


def _wait(lock):
    if not lock.acquire(timeout=LONGEST_WAIT):
        # An error here would not stop the fork: Python only prints it.
        warnings.warn(
            f"pyshacl-turbo has been loading a module or reading a query for {LONGEST_WAIT} "
            "seconds, and this fork waits no longer. A validation in the child can wait for ever.",
            RuntimeWarning,
            stacklevel=2,
        )


def _free(lock):
    # The fork didn't get it if it waited too long.
    if lock._is_owned():
        lock.release()


def _free_in_the_child(lock):
    if lock._is_owned():
        # Not a new start: the thread that forks can be inside a block that has the lock.
        lock.release()
    else:
        lock._at_fork_reinit()


LOADING = RLock()
fork_waits_for(LOADING)
_loaded = set()


@contextmanager
def _alone():
    has_it = LOADING.acquire(timeout=LONGEST_WAIT)
    try:
        yield
    finally:
        if has_it:
            LOADING.release()


def load(name):
    """Load a module before the statement that imports it from a function."""
    if name not in _loaded:
        with _alone():
            import_module(name)
        _loaded.add(name)
