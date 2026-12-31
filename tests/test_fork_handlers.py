"""What runs at a fork, called here in one process. test_forked_process.py really forks."""

import importlib.util
import os
import sys
import threading
import warnings
from contextlib import contextmanager

import pytest
from pyshacl_turbo import _loading, shapes_graph


@contextmanager
def held_by_another_thread(lock):
    taken, done = threading.Event(), threading.Event()

    def hold():
        with lock:
            taken.set()
            done.wait(60)

    thread = threading.Thread(target=hold)
    thread.start()
    assert taken.wait(60)
    try:
        yield
    finally:
        done.set()
        thread.join()


@pytest.mark.parametrize("free", [_loading._free, _loading._free_in_the_child])
@pytest.mark.parametrize("before", [0, 1])
def test_the_thread_that_forks_keeps_what_it_had(free, before):
    lock = threading.RLock()
    for _ in range(before):
        lock.acquire()
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        _loading._wait(lock)
    free(lock)
    assert lock._is_owned() is bool(before)


def test_a_fork_that_waited_too_long_gives_a_warning(monkeypatch):
    monkeypatch.setattr(_loading, "LONGEST_WAIT", 0.01)
    lock = threading.RLock()
    with held_by_another_thread(lock):
        with pytest.warns(RuntimeWarning, match="this fork waits no longer"):
            _loading._wait(lock)
        # The parent leaves the lock to the other thread.
        _loading._free(lock)
        assert not lock.acquire(blocking=False)


@pytest.mark.skipif(not hasattr(os, "fork"), reason="Without a fork, no lock starts anew")
def test_a_child_does_not_keep_the_lock_of_a_thread_that_it_does_not_have():
    lock = threading.RLock()
    done = threading.Event()
    threading.Thread(target=lambda: lock.acquire() and done.set()).start()
    assert done.wait(60)
    assert not lock.acquire(blocking=False)
    _loading._free_in_the_child(lock)
    assert lock.acquire(blocking=False)


def test_a_module_is_loaded_although_another_thread_never_ends(monkeypatch):
    monkeypatch.setattr(_loading, "LONGEST_WAIT", 0.01)
    monkeypatch.setattr(_loading, "_loaded", set())
    with held_by_another_thread(_loading.LOADING):
        _loading.load("json")
    assert _loading._loaded == {"json"}


def test_a_child_gets_a_new_lock_for_the_system_triples(monkeypatch):
    old = shapes_graph._system_triples_lock
    monkeypatch.setattr(shapes_graph, "_system_triples_lock", old)
    with old:
        shapes_graph._new_lock()
        assert shapes_graph._system_triples_lock is not old
        assert not shapes_graph._system_triples_lock.locked()


@pytest.mark.parametrize("module", [_loading, shapes_graph])
def test_a_system_without_fork(monkeypatch, module):
    monkeypatch.delattr(os, "register_at_fork", raising=False)
    name = f"{module.__name__}_without_fork"
    spec = importlib.util.spec_from_file_location(name, module.__file__)
    copy = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, copy)
    spec.loader.exec_module(copy)
