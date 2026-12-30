"""Runners use what inference says about literals, whatever rdflib-turbo writes by default."""

import inspect

import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from rdflib import Literal, URIRef
from rdflib.namespace import SH
from test_datagraph_contract import wrapped


@pytest.mark.parametrize("runner", [turbo.Validator, turbo.RuleExpandRunner])
@pytest.mark.parametrize("runtime_default", list(rdflib_turbo.InferenceOutput))
def test_runners_use_facts_about_literals(runtime_default, runner, monkeypatch):
    infer = inspect.getattr_static(rdflib_turbo.Graph, "infer")
    monkeypatch.setitem(infer.__kwdefaults__, "output", runtime_default)
    data = rdflib_turbo.Graph()
    data.add((URIRef("urn:s"), URIRef("urn:p"), Literal("value")))
    shapes = rdflib_turbo.Graph().parse(
        data="""@prefix sh: <http://www.w3.org/ns/shacl#> .
            <urn:S> a sh:NodeShape ; sh:targetObjectsOf <http://www.w3.org/2002/07/owl#sameAs> ;
              sh:nodeKind sh:IRI ; sh:rule [ a sh:TripleRule ; sh:subject <urn:s> ;
                sh:predicate <urn:same> ; sh:object sh:this ] .""",
        format="turtle",
    )
    options, value = {"inference": "owlrl"}, Literal("value")
    runner = runner(wrapped("pyshacl_turbo", data), shacl_graph=shapes, options=options)
    result = runner.run()
    if isinstance(runner, turbo.Validator):
        assert (None, SH.focusNode, value) in result[1]
        return
    target = runner.target_graph.impl
    assert (URIRef("urn:s"), URIRef("urn:same"), value) in target
    # RDF has no literal as subject.
    assert not any(isinstance(subject, Literal) for subject in target.subjects())
