"""What another thread has not finished yet must not break a validation."""

import sys
from types import ModuleType

import pyshacl_turbo as turbo
from rdflib import Graph

SHAPES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:property [ sh:path ex:p ; sh:minCount 1 ] ."""


def test_pyoxigraph_that_another_thread_is_importing(monkeypatch):
    # Python puts a module there before it runs it.
    monkeypatch.setitem(sys.modules, "pyoxigraph", ModuleType("pyoxigraph"))
    data = Graph().parse(data="<http://e/a> <http://e/p> 1 .", format="turtle")
    assert turbo.validate(data, shacl_graph=SHAPES)[0]
