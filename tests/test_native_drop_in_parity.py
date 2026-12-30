"""Native graphs behave like rdflib graphs under pySHACL 0.40.2 (PH-39).

With the rdflib-turbo import alias on, ``rdflib.Graph()`` is a native graph.
These cases are the drop-in gaps the upstream suite found with every alias on:
rule expansion with ``ont_graph`` and pre-inference, pySHACL's RDFS closure
(``CustomRDFSSemantics``, without owlrl's literal one-time rules),
``data_graph_format`` beside a parsed graph, and unsupported SPARQL constraints
in a native shapes graph.
"""

from urllib.parse import quote

import pytest
from pyshacl import shacl_rules as reference_rules
from pyshacl import validate as reference_validate
from pyshacl.errors import ValidationFailure as ReferenceValidationFailure
from pyshacl_turbo import ValidationFailure, shacl_rules, validate
from rdflib import Dataset, Graph, Literal, URIRef
from rdflib.compare import graph_diff, isomorphic, to_isomorphic
from rdflib_turbo import Graph as NativeGraph
from rdflib_turbo import Store, StoreDataset

ONTOLOGY = """@prefix ex: <urn:parity:> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix onto: <urn:parity:ontology#> .
ex:Child a owl:Class; rdfs:subClassOf ex:Parent .
ex:Parent a owl:Class; rdfs:label "Parent" .
ex:knows rdfs:domain ex:Person .
onto:alice a owl:NamedIndividual, ex:Person .
"""
DATA = """@prefix ex: <urn:parity:> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:x a ex:Child; ex:count 0; ex:flag false; ex:score 1.0 .
ex:y ex:knows ex:x; ex:count 1 .
"""
RULES = """@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <urn:parity:> .
ex:ParentRule a sh:NodeShape; sh:targetClass ex:Parent;
    sh:rule [a sh:TripleRule; sh:subject sh:this; sh:predicate ex:status; sh:object ex:Ready] .
ex:PersonRule a sh:NodeShape; sh:targetClass ex:Person;
    sh:rule [a sh:TripleRule; sh:subject sh:this; sh:predicate ex:seen; sh:object "yes"] .
"""
SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <urn:parity:> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:CountShape a sh:NodeShape; sh:targetSubjectsOf ex:count;
    sh:property [sh:path ex:count; sh:datatype xsd:integer] .
"""
UNSUPPORTED_SPARQL = """@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <urn:parity:> .
ex:Shape a sh:NodeShape; sh:targetNode ex:x;
    sh:sparql [a sh:SPARQLConstraint;
        sh:select "SELECT $this WHERE { $this ?p ?o MINUS { $this ?p ?o } }"] .
"""
INFERENCE = ["none", "rdfs", "owlrl", "both"]


def flattened(dataset):
    """One Graph whose predicates carry each quad's context."""
    graph = Graph()
    for s, p, o, context in dataset.quads():
        name = getattr(context, "identifier", context)
        graph.add(
            (s, URIRef(f"urn:context:{quote(str(name), safe='')}:{quote(str(p), safe='')}"), o)
        )
    return graph


def standard(graph):
    """What pySHACL gives, without its statements about literals: they are no RDF (ADR 0021)."""
    for row in list(graph.quads() if graph.context_aware else graph):
        if isinstance(row[0], Literal):
            graph.remove(row)
    return graph


def assert_same_dataset(actual, expected):
    _, only_turbo, only_reference = graph_diff(
        to_isomorphic(flattened(actual)), to_isomorphic(flattened(standard(expected)))
    )
    assert (set(only_turbo), set(only_reference)) == (set(), set())


def graph(factory, data=DATA):
    return factory().parse(data=data, format="turtle")


def dataset(factory):
    source = factory()
    source.default_graph.parse(data=DATA, format="turtle")
    return source


def unwrap(result):
    return getattr(result, "impl", result)


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCE)
@pytest.mark.parametrize("inplace", [False, True])
def test_native_graph_rules_match_pyshacl(ontology, inference, inplace):
    options = {"inference": inference, "inplace": inplace}
    if ontology:
        options["ont_graph"] = graph(Graph, ONTOLOGY)
    reference = graph(Graph)
    expected = unwrap(reference_rules(reference, shacl_graph=graph(Graph, RULES), **options))
    source = graph(NativeGraph)
    before, prefixes = set(source), dict(source.namespaces())
    actual = unwrap(shacl_rules(source, shacl_graph=graph(Graph, RULES), **options))
    assert isomorphic(actual, standard(expected))
    assert dict(actual.namespaces()) == dict(expected.namespaces())
    if inplace:
        assert isomorphic(source, standard(reference))
        assert dict(source.namespaces()) == dict(reference.namespaces())
    else:
        assert set(source) == before
        assert dict(source.namespaces()) == prefixes


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCE)
@pytest.mark.parametrize("inplace", [False, True])
def test_native_dataset_rules_match_pyshacl(ontology, inference, inplace):
    options = {"inference": inference, "inplace": inplace}
    if ontology:
        options["ont_graph"] = graph(Graph, ONTOLOGY)
    reference = dataset(Dataset)
    expected = unwrap(reference_rules(reference, shacl_graph=graph(Graph, RULES), **options))
    source = dataset(StoreDataset)
    before = set(source.quads())
    actual = unwrap(shacl_rules(source, shacl_graph=graph(Graph, RULES), **options))
    assert_same_dataset(actual, expected)
    if inplace:
        assert_same_dataset(source, reference)
    else:
        assert set(source.quads()) == before


@pytest.mark.parametrize("inplace", [False, True])
def test_store_rules_inoculate_and_infer_on_the_owner(inplace):
    query = "ASK { <urn:parity:y> <urn:parity:seen> 'yes' }"
    with Store() as source:
        source.parse(data=DATA, format="turtle")
        before = len(source)
        result = shacl_rules(
            source,
            shacl_graph=graph(Graph, RULES),
            ont_graph=graph(Graph, ONTOLOGY),
            inference="rdfs",
            inplace=inplace,
        )
        assert bool(result.query(query)) and (len(source) > before) is inplace


def test_pending_transaction_rules_inoculate_before_acceptance():
    reference = reference_rules(
        graph(Graph),
        shacl_graph=graph(Graph, RULES),
        ont_graph=graph(Graph, ONTOLOGY),
        inference="rdfs",
        inplace=True,
    )
    source = graph(NativeGraph)
    with source.transaction() as pending:
        shacl_rules(
            pending,
            shacl_graph=graph(Graph, RULES),
            ont_graph=graph(Graph, ONTOLOGY),
            inference="rdfs",
            inplace=True,
        )
    assert isomorphic(source, standard(unwrap(reference)))


@pytest.mark.parametrize("inference", ["rdfs", "both"])
def test_inplace_preinference_on_a_dataset_matches_pyshacl(inference):
    # pySHACL's CustomRDFSSemantics has no literal one-time rules: neither
    # literal-object copies in urn:pyshacl:inference nor 0 == false merges.
    reference = dataset(Dataset)
    expected = reference_validate(
        reference, shacl_graph=graph(Graph, SHAPES), inference=inference, inplace=True
    )
    source = dataset(StoreDataset)
    actual = validate(source, shacl_graph=graph(Graph, SHAPES), inference=inference, inplace=True)
    assert actual[0] is expected[0] is True
    assert_same_dataset(source, reference)


@pytest.mark.parametrize("factory", [NativeGraph, StoreDataset])
def test_data_graph_format_beside_a_parsed_graph_is_ignored(factory):
    expected = reference_validate(
        graph(Graph), shacl_graph=graph(Graph, SHAPES), data_graph_format="json-ld"
    )
    source = dataset(factory) if factory is StoreDataset else graph(factory)
    actual = validate(source, shacl_graph=graph(Graph, SHAPES), data_graph_format="json-ld")
    assert actual[0] is expected[0] is True
    assert isomorphic(actual[1], expected[1])
    rules = shacl_rules(source, shacl_graph=graph(Graph, RULES), data_graph_format="json-ld")
    assert len(unwrap(rules)) >= len(graph(Graph))


def test_unsupported_sparql_in_native_shapes_is_a_validation_failure():
    expected = reference_validate(graph(Graph), shacl_graph=graph(Graph, UNSUPPORTED_SPARQL))
    actual = validate(graph(NativeGraph), shacl_graph=graph(NativeGraph, UNSUPPORTED_SPARQL))
    assert expected[0] is actual[0] is False
    assert isinstance(expected[1], ReferenceValidationFailure)
    assert isinstance(actual[1], ValidationFailure)
    assert actual[2].startswith("Validation Failure - ")


@pytest.mark.needs_original(reason="this error is for RDFLib graphs only")
def test_compiled_rules_keep_native_only_preparation_explicit():
    from pyshacl_turbo import CompiledShapes, _Ontology

    program = CompiledShapes(graph(Graph, RULES), advanced=True)
    with pytest.raises(NotImplementedError, match="pre-inference requires a native source"):
        program.shacl_rules(graph(Graph), inference="rdfs")
    with pytest.raises(TypeError, match="native source"):
        program.shacl_rules(graph(Graph), _ontology=_Ontology(graph(Graph, ONTOLOGY), None, False))
