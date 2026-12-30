"""An ontology for data in a pyoxigraph store, with pySHACL's Validator and RuleExpandRunner."""

import importlib

import pyoxigraph
import pyshacl
import pyshacl.rule_expand_runner
import pyshacl.validator
import pyshacl_turbo
import pyshacl_turbo.rule_expand_runner
import pyshacl_turbo.validator
import pytest
from rdflib import Dataset, Graph
from rdflib.compare import to_canonical_graph

pytestmark = pytest.mark.needs_original(reason="wraps a pyoxigraph store")

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
ONTOLOGIES = {
    "a class": "ex:D a owl:Class ; rdfs:subClassOf ex:C . ex:x ex:p ex:v .",
    "nothing": "ex:x ex:p ex:v .",
}
SHAPES = """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ; sh:minCount 1 ] ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:v ] ."""


def _store():
    store = pyoxigraph.Store()
    turtle = pyoxigraph.RdfFormat.TURTLE
    store.load((PREFIXES + "ex:a a ex:D .").encode(), format=turtle)
    graph = pyoxigraph.NamedNode("http://e/ng")
    store.load((PREFIXES + "ex:b a ex:D ; ex:p ex:v .").encode(), format=turtle, to_graph=graph)
    return store


def _statements(store):
    """For each graph what it has, with the same names for the same blank nodes."""
    text = store.dump(format=pyoxigraph.RdfFormat.N_QUADS).decode()
    graphs = Dataset().parse(data=text, format="nquads").graphs()
    return {str(g.identifier): set(to_canonical_graph(g)) for g in graphs if len(g)}


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("kind", [Graph, Dataset])
@pytest.mark.parametrize("ontology", ONTOLOGIES)
@pytest.mark.parametrize("runner", ["Validator", "RuleExpandRunner"])
def test_the_result_is_that_of_pyshacl(runner, ontology, kind, inference, inplace):
    found = []
    for engine in (pyshacl, pyshacl_turbo):
        module = engine.validator if runner == "Validator" else engine.rule_expand_runner
        store = _store()
        run = getattr(module, runner)(
            engine.graph_abstraction.DataGraph(store),
            shacl_graph=Graph().parse(data=PREFIXES + SHAPES, format="turtle"),
            ont_graph=kind().parse(data=PREFIXES + ONTOLOGIES[ontology], format="turtle"),
            options={"advanced": True, "inference": inference, "inplace": inplace},
        )
        result = run.run()
        verdict = result[0] if runner == "Validator" else None
        target = _statements(run.target_graph.impl)
        if inference == "none":
            found.append((verdict, target, _statements(store)))
        else:
            # Each engine infers other axioms, so only the default graph is compared.
            changed = _statements(store) != _statements(_store())
            found.append((verdict, target["urn:x-rdflib:default"], changed))
    assert found[0] == found[1]


def _run(engine, store, ontology, *, inplace):
    run = engine.validator.Validator(
        engine.graph_abstraction.DataGraph(store),
        shacl_graph=Graph().parse(data=PREFIXES + SHAPES, format="turtle"),
        ont_graph=Graph().parse(data=PREFIXES + ontology, format="turtle"),
        options={"advanced": True, "inplace": inplace},
    )
    return run.run()[0], _statements(run.target_graph.impl)


@pytest.mark.parametrize("inplace", [False, True])
def test_an_ontology_with_a_list(inplace):
    """pySHACL has a TypeError for it."""
    ontology = "ex:D a owl:Class ; rdfs:subClassOf ex:C ; owl:unionOf ( ex:A ex:B ) ."
    verdict, target = _run(pyshacl_turbo, _store(), ontology, inplace=inplace)
    whole = to_canonical_graph(Graph().parse(data=PREFIXES + ontology, format="turtle"))
    assert verdict is False
    assert target["urn:pyshacl:inoculation"] == set(whole)


def test_the_full_mix_in(monkeypatch):
    for name in ("pyshacl.validator", "pyshacl_turbo.compat.validator"):
        monkeypatch.setattr(importlib.import_module(name), "USE_FULL_MIXIN", True)
    ontology = ONTOLOGIES["a class"]
    expected = _run(pyshacl, _store(), ontology, inplace=True)
    assert _run(pyshacl_turbo, _store(), ontology, inplace=True) == expected
    # Without inplace, pySHACL has an AttributeError.
    assert _run(pyshacl_turbo, _store(), ontology, inplace=False) == expected
