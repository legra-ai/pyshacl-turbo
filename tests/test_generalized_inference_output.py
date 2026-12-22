"""Runners validate the reference closure whatever rdflib-turbo's default output is."""

import inspect

import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from rdflib import Literal, URIRef
from rdflib.namespace import OWL
from test_datagraph_contract import wrapped


@pytest.mark.parametrize("runtime_default", list(rdflib_turbo.InferenceOutput))
def test_runner_closure_keeps_literal_subjects(runtime_default, monkeypatch):
    infer = inspect.getattr_static(rdflib_turbo.Graph, "infer")
    monkeypatch.setitem(infer.__kwdefaults__, "output", runtime_default)
    data = rdflib_turbo.Graph()
    data.add((URIRef("urn:s"), URIRef("urn:p"), Literal("value")))
    runner = turbo.RuleExpandRunner(
        wrapped("pyshacl_turbo", data),
        shacl_graph=rdflib_turbo.Graph(),
        options={"inference": "owlrl"},
    )
    runner.run()
    value = Literal("value")
    assert (value, OWL.sameAs, value) in runner.target_graph.impl
