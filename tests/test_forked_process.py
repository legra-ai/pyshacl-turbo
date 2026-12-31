"""A forked child can validate while threads of its parent were validating."""

import os
import subprocess
import sys

import pytest

pytestmark = pytest.mark.skipif(not hasattr(os, "fork"), reason="This system has no fork")

PROGRAM = """
import os, signal, sys, threading
from pyshacl_turbo import _store_queries, shapes_graph
from pyshacl_turbo.shapes_graph import ShapesGraph
from rdflib import Graph

LOCKS = {"adding": shapes_graph._system_triples_lock, "parsing": _store_queries.READING_SPARQL}
lock = LOCKS[sys.argv[1]]
taken, done = threading.Event(), threading.Event()

def work():
    with lock:
        taken.set()
        done.wait(DELAY)

thread = threading.Thread(target=work)
thread.start()
taken.wait()
child = os.fork()
if not child:
    signal.alarm(10)
    ShapesGraph(Graph())
    with lock:
        os._exit(0)
status = os.waitpid(child, 0)[1]
done.set()
thread.join()
assert status == 0, f"The child ended with {status}"
ShapesGraph(Graph())
with lock:
    pass
"""


@pytest.mark.parametrize(
    ("work", "delay"),
    # A fork waits until nobody parses, so there the other thread has to end by itself.
    [("adding", "None"), ("parsing", "0.5")],
)
def test_a_child_does_not_wait_for_a_thread_of_its_parent(work, delay):
    subprocess.run(
        [sys.executable, "-W", "ignore", "-c", PROGRAM.replace("DELAY", delay), work],
        check=True,
        timeout=60,
    )
