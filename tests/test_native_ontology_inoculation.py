"""Native owners inoculate ont_graph exactly like pySHACL 0.40.2 (PH-38).

pySHACL's ``Validator.mix_in_ontology`` copies the ontology's RDFS/OWL axioms
and explicit NamedIndividuals into the data graph (a Graph itself, a Dataset's
``urn:pyshacl:inoculation`` graph) before pre-inference, on a clone unless
``inplace``. Turbo stages the same copy privately on the borrowed native owner.
"""

import json
import os
import subprocess
import sys
from urllib.parse import quote

import pytest
from pyshacl import validate as reference_validate
from pyshacl_turbo import CompiledShapes, validate
from rdflib import Dataset, Graph, Literal, URIRef
from rdflib.compare import graph_diff, isomorphic, to_isomorphic
from rdflib_turbo import Graph as NativeGraph
from rdflib_turbo import StoreDataset
from upstream_support.process_launch import Popen

ONTOLOGY = """@prefix ex: <urn:inoculation:> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
ex:Child a owl:Class; rdfs:subClassOf ex:Parent, [
    a owl:Restriction; owl:onProperty ex:name; owl:someValuesFrom ex:Name ] .
ex:Parent a owl:Class; rdfs:label "Parent" .
ex:knows rdfs:domain ex:Person .
ex:alice a owl:NamedIndividual, ex:Person; ex:note "deep" .
ex:bob ex:knows ex:alice .
ex:ignored ex:unrelated ex:nothing .
"""
DATA = """@prefix ex: <urn:inoculation:> .
ex:x a ex:Child .
ex:y ex:knows ex:x .
"""
SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <urn:inoculation:> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
ex:ClassShape sh:targetClass owl:Class; sh:property [sh:path rdfs:label; sh:minCount 1] .
ex:ParentShape sh:targetClass ex:Parent; sh:property [sh:path ex:name; sh:minCount 1] .
ex:PersonShape sh:targetClass ex:Person; sh:property [sh:path ex:age; sh:minCount 1] .
"""
INFERENCE = ["none", "rdfs", "owlrl", "both"]
INOCULATION = URIRef("urn:pyshacl:inoculation")


def graphs():
    return Graph().parse(data=SHAPES, format="turtle"), Graph().parse(
        data=ONTOLOGY, format="turtle"
    )


def reference_dataset():
    dataset = Dataset()
    dataset.default_graph.parse(data=DATA, format="turtle")
    return dataset


def native_dataset():
    dataset = StoreDataset()
    dataset.default_graph.parse(data=DATA, format="turtle")
    return dataset


INFERRED = URIRef("urn:pyshacl:inference")


def flattened(dataset):
    """One Graph whose predicates carry each quad's context, so blank nodes
    shared between contexts (inoculated and inferred) are matched together.

    Native in-place RDFS over a Dataset also republishes each literal-object
    statement in ``urn:pyshacl:inference`` (owlrl's one-time literal rule, see
    rdflib-turbo ``inference/kernel.rs``), with or without ``ont_graph``; pySHACL
    leaves those statements in their source context only. That pre-existing
    difference is not part of inoculation, so the copies are dropped here.
    """
    graph = Graph()
    for s, p, o, context in dataset.quads():
        name = getattr(context, "identifier", context)
        if name == INFERRED and isinstance(o, Literal) and _elsewhere(dataset, s, p, o):
            continue
        graph.add(
            (s, URIRef(f"urn:context:{quote(str(name), safe='')}:{quote(str(p), safe='')}"), o)
        )
    return graph


def _elsewhere(dataset, s, p, o):
    return any(
        getattr(context, "identifier", context) != INFERRED
        for *_, context in dataset.quads((s, p, o, None))
    )


def contexts(dataset):
    return {
        context.identifier
        for context in dataset.graphs()
        if len(context) and context.identifier != URIRef("urn:x-rdflib:default")
    }


@pytest.mark.parametrize("inference", INFERENCE)
@pytest.mark.parametrize("inplace", [False, True])
def test_native_graph_matches_pyshacl(inference, inplace):
    shapes, ontology = graphs()
    reference = Graph().parse(data=DATA, format="turtle")
    expected = reference_validate(
        reference, shacl_graph=shapes, ont_graph=ontology, inference=inference, inplace=inplace
    )
    source = NativeGraph().parse(data=DATA, format="turtle")
    before, prefixes = set(source), dict(source.namespaces())
    actual = validate(
        source, shacl_graph=shapes, ont_graph=ontology, inference=inference, inplace=inplace
    )
    assert actual[0] == expected[0] is False
    assert isomorphic(actual[1], expected[1])
    assert actual[2] == expected[2]
    if inplace:
        assert isomorphic(source, reference)
        assert dict(source.namespaces()) == dict(reference.namespaces())
    else:
        assert set(source) == before
        assert dict(source.namespaces()) == prefixes


@pytest.mark.parametrize("inference", INFERENCE)
@pytest.mark.parametrize("inplace", [False, True])
def test_native_dataset_matches_pyshacl(inference, inplace):
    shapes, ontology = graphs()
    reference = reference_dataset()
    expected = reference_validate(
        reference, shacl_graph=shapes, ont_graph=ontology, inference=inference, inplace=inplace
    )
    source = native_dataset()
    before = set(source.quads())
    actual = validate(
        source, shacl_graph=shapes, ont_graph=ontology, inference=inference, inplace=inplace
    )
    assert actual[0] == expected[0] is False
    assert isomorphic(actual[1], expected[1])
    assert actual[2] == expected[2]
    if inplace:
        assert contexts(source) == contexts(reference) >= {INOCULATION}
        _, only_turbo, only_reference = graph_diff(
            to_isomorphic(flattened(source)), to_isomorphic(flattened(reference))
        )
        assert (set(only_turbo), set(only_reference)) == (set(), set())
    else:
        assert set(source.quads()) == before


def test_pending_transaction_is_inoculated_without_mutation():
    shapes, ontology = graphs()
    expected = reference_validate(
        Graph().parse(data=DATA, format="turtle"), shacl_graph=shapes, ont_graph=ontology
    )
    source = NativeGraph().parse(data=DATA, format="turtle")
    before = set(source)
    with source.transaction() as pending:
        actual = validate(pending, shacl_graph=shapes, ont_graph=ontology)
        assert set(pending) == before
    assert actual[0] == expected[0]
    assert isomorphic(actual[1], expected[1])
    assert set(source) == before


def test_ontology_document_and_format_inputs_are_accepted(tmp_path):
    shapes, ontology = graphs()
    path = tmp_path / "ontology.nt"
    path.write_text(ontology.serialize(format="nt"))
    expected = reference_validate(
        Graph().parse(data=DATA, format="turtle"),
        shacl_graph=shapes,
        ont_graph=str(path),
        ont_graph_format="nt",
        inference="rdfs",
    )
    actual = validate(
        NativeGraph().parse(data=DATA, format="turtle"),
        shacl_graph=shapes,
        ont_graph=str(path),
        ont_graph_format="nt",
        inference="rdfs",
    )
    assert actual[0] == expected[0]
    assert isomorphic(actual[1], expected[1])


def test_native_ontology_requires_a_native_source():
    shapes, ontology = graphs()
    from pyshacl_turbo import _ontology_inoculation

    with pytest.raises(TypeError, match="native source"):
        CompiledShapes(shapes).validate(
            Graph(), _ontology=_ontology_inoculation(ontology, None, False)
        )


def test_check_dash_result_with_native_ontology_stays_explicit():
    shapes, ontology = graphs()
    with pytest.raises(NotImplementedError, match="check_dash_result"):
        validate(
            NativeGraph().parse(data=DATA, format="turtle"),
            shacl_graph=shapes,
            ont_graph=ontology,
            check_dash_result=True,
        )


ALIASED = """
import json, pyshacl, rdflib
assert pyshacl.__turbo__ is True
data = rdflib.Graph().parse(data={data!r}, format="turtle")
assert type(data).__module__.startswith("rdflib_turbo"), type(data)
result = pyshacl.validate(
    data,
    shacl_graph=rdflib.Graph().parse(data={shapes!r}, format="turtle"),
    ont_graph=rdflib.Graph().parse(data={ontology!r}, format="turtle"),
    inference={inference!r},
)
print(json.dumps([result[0], result[2], len(data)]))
"""


@pytest.mark.parametrize("inference", INFERENCE)
def test_import_pyshacl_with_aliases_on_validates_natively(inference):
    shapes, ontology = graphs()
    expected = reference_validate(
        Graph().parse(data=DATA, format="turtle"),
        shacl_graph=shapes,
        ont_graph=ontology,
        inference=inference,
    )
    env = {
        k: v
        for k, v in os.environ.items()
        if k
        not in {"PYSHACL_TURBO_ALIAS", "RDFLIB_TURBO_ALIAS", "OWLRL_TURBO_ALIAS", "TURBO_ALIAS"}
    }
    code = ALIASED.format(data=DATA, shapes=SHAPES, ontology=ONTOLOGY, inference=inference)
    with Popen(
        [sys.executable, "-c", code],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    ) as process:
        out, err = process.communicate(timeout=120)
    assert process.returncode == 0, err
    conforms, text, size = json.loads(out)
    assert [conforms, text, size] == [expected[0], expected[2], 2]
