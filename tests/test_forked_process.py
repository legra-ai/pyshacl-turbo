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

def lock():
    # The child has a new lock for "adding".
    if sys.argv[1] == "adding":
        return shapes_graph._system_triples_lock
    return _store_queries.READING_SPARQL

taken, done = threading.Event(), threading.Event()

def work():
    with lock():
        taken.set()
        done.wait(DELAY)

thread = threading.Thread(target=work)
thread.start()
taken.wait()
child = os.fork()
if not child:
    signal.alarm(10)
    ShapesGraph(Graph())
    with lock():
        os._exit(0)
status = os.waitpid(child, 0)[1]
done.set()
thread.join()
assert status == 0, f"The child ended with {status}"
ShapesGraph(Graph())
with lock():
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


SHAPES = """
import os, signal, sys, threading, warnings
import pyshacl_turbo as turbo
from rdflib import SH, Graph, Literal, URIRef
from rdflib.term import bind

PREFIXES = "@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> . "
SHAPES = PREFIXES + '''
ex:f a sh:SPARQLFunction ; sh:parameter [ sh:path ex:x ] ; sh:select "SELECT ($x + 1 AS ?r) {}" .
ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:q ] ;
  sh:validator [ a sh:SPARQLAskValidator ; sh:ask "ASK { FILTER($value != $q) }" ] .
ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:property [ sh:path ex:p ; ex:q 1 ] ;
  sh:sparql [ sh:select "SELECT $this { $this <http://e/p> ?v FILTER(<http://e/f>(?v) = 2) }" ] ;
  sh:expression [ ex:g ( [ sh:path ex:p ] ) ] .
'''
QUERY = "SELECT ?r { BIND(<http://e/f>(2) AS ?r) }"

def ask(graph, value):
    [[found]] = graph.query(QUERY)
    return Literal(found.toPython() != 3)

def validate():
    shapes = turbo.ShapesGraph(Graph().parse(data=SHAPES, format="turtle"))
    shapes.add_shacl_function("http://e/g", ask, [False])
    data = Graph().parse(data=PREFIXES + "ex:a ex:p 1 .", format="turtle")
    conforms, report, _ = turbo.validate(data, shacl_graph=shapes, advanced=True)
    # One result each of the component, the query, and the function in Python.
    assert not conforms and len(set(report.subjects(None, SH.ValidationResult))) == 3

def in_a_child(work):
    child = os.fork()
    if child:
        status = os.waitpid(child, 0)[1]
        assert status == 0, f"The child ended with {status}"
    else:
        signal.alarm(20)
        work()
        os._exit(0)
"""


def run(program, *arguments):
    ran = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", SHAPES + program, *arguments],
        check=False,
        timeout=100,
        capture_output=True,
        text=True,
    )
    assert ran.returncode == 0, ran.stderr
    return ran.stdout


def test_a_graph_of_the_caller_can_fork_while_it_gets_a_statement():
    program = """
class Forks(Graph):
    child = None
    def add(self, triple):
        if self.child is None:
            self.child = os.fork()
        return super().add(triple)

graph = Forks()
turbo.ShapesGraph(graph)
if not graph.child:
    signal.alarm(20)
    validate()
    os._exit(0)
assert os.waitpid(graph.child, 0)[1] == 0
validate()
"""
    run(program)


def test_a_function_of_the_caller_can_fork_while_a_query_is_read():
    program = """
child = None
def value(text):
    global child
    if child is None:
        child = os.fork()
    return text

bind(URIRef("http://e/type"), str, value)
QUERY = "SELECT ?r { BIND(<http://e/f>(2) AS ?r) FILTER(BOUND(?r) || 'x'^^<http://e/type>) }"
def ask(graph, value):
    [[found]] = graph.query(QUERY)
    return Literal(found.toPython() != 3)

if child == 0:
    signal.alarm(20)
validate()
if child == 0:
    os._exit(0)
assert child and os.waitpid(child, 0)[1] == 0
"""
    run(program)


SLOWLY = """
reached = threading.Event()
class Slowly:
    @staticmethod
    def find_spec(name, path=None, target=None):
        if name == sys.argv[1] and not reached.is_set():
            reached.set()
            # The other thread now comes to the same module.
            threading.Event().wait(0.5)

sys.meta_path.insert(0, Slowly)
errors = []
def first():
    try:
        validate()
    except BaseException as error:
        errors.append(error)

thread = threading.Thread(target=first, daemon=True)
thread.start()
assert reached.wait(50)
"""
LATE = [
    "rdflib_turbo.graph",
    "rdflib.plugins.sparql.algebra",
    "pyshacl_turbo.report_decode",
    "pyshacl_turbo._shape_functions",
    "pyshacl_turbo_ported.constraints.constraint_component",
    "pyshacl_turbo_ported.functions.shacl_function",
]


# With the aliases on, the program's own first Graph() loads this one, inside rdflib-turbo. LOADING
# doesn't cover that, so a child that is forked meanwhile waits for ever. rdflib-turbo has to
# repair it. The case can run again with the version that does.
LOADED_BY_THE_ALIAS = pytest.param(
    LATE[0],
    marks=pytest.mark.needs_original(reason="rdflib-turbo's alias loads it for the program"),
)


@pytest.mark.parametrize("module", [LOADED_BY_THE_ALIAS, *LATE[1:]])
def test_a_child_has_no_module_that_a_thread_of_its_parent_was_loading(module):
    run(SLOWLY + "in_a_child(validate)\nthread.join()\nassert not errors, errors\n", module)


# With the aliases on, both threads wait in the same Graph() and go on at the same moment. Then one
# can use RDFLib's SPARQL engine while the other one is still loading it, which fails in
# rdflib-turbo 0.2.87: "partially initialized module 'rdflib.plugins.sparql.operators'".
TOGETHER_BY_THE_ALIAS = pytest.param(
    LATE[0],
    marks=pytest.mark.needs_original(reason="rdflib-turbo uses an engine that is being loaded"),
)


@pytest.mark.parametrize("module", [TOGETHER_BY_THE_ALIAS, *LATE[1:]])
def test_threads_can_start_their_first_validation_together(module):
    run(SLOWLY + "validate()\nthread.join()\nassert not errors, errors\n", module)


def test_a_validation_loads_modules_only_while_a_fork_waits():
    program = """
from pyshacl_turbo._loading import LOADING

# This reads the data with RDFLib itself.
Graph().parse(data=PREFIXES, format="turtle")
class Reports:
    @staticmethod
    def find_spec(name, path=None, target=None):
        if not LOADING._is_owned():
            print(name)

sys.meta_path.insert(0, Reports)
validate()
"""
    assert run(program) == ""


def test_neither_a_fork_nor_a_validation_waits_for_ever():
    program = """
from pyshacl_turbo import _loading, _store_queries

_loading.LONGEST_WAIT = 0.1
taken, done = threading.Event(), threading.Event()
def keep():
    # What a plugin of the program can do while RDFLib loads it.
    with _loading.LOADING, _store_queries.READING_SPARQL:
        taken.set()
        done.wait()

thread = threading.Thread(target=keep, daemon=True)
thread.start()
taken.wait()
turbo.validate(Graph(), shacl_graph=Graph())
with warnings.catch_warnings(record=True) as given:
    warnings.simplefilter("always")
    in_a_child(validate)
# One for each lock.
assert sum("this fork waits no longer" in str(each.message) for each in given) == 2, given
done.set()
thread.join()
validate()
in_a_child(validate)
"""
    run(program)
