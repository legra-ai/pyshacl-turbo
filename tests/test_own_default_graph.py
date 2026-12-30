"""What rules add goes to the graph that the caller has made the default one of a dataset."""

import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import Dataset, Graph, Literal, URIRef

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
SHAPES = """ex:S a sh:NodeShape ; sh:targetNode ex:a ;
    sh:property [ sh:path ex:n ; sh:hasValue 1 ] ;
    sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:n ; sh:object 1 ] ,
        [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:again ; sh:object 1 ] .
"""
MINE, OTHER, UNNAMED = map(URIRef, ("urn:mine", "urn:other", "urn:x-rdflib:default"))
CALLS = ["validate", "shacl_rules", "Validator", "RuleExpandRunner"]


def _data(kind, places):
    data = kind()
    graphs = {MINE: data.graph(MINE), OTHER: data.graph(OTHER)}
    graphs[UNNAMED] = data.get_context(UNNAMED)
    for number, place in enumerate(places):
        graphs[place].parse(data=PREFIXES + f"ex:a ex:p {number} .", format="turtle")
    # The engine has this one already, so no rule adds it.
    graphs[places[0]].add((URIRef("http://e/a"), URIRef("http://e/again"), Literal(1)))
    data.default_graph = graphs[MINE]
    return data


def _statements(graph):
    """All of them, except about literals: these are no RDF (ADR 0021)."""
    graph = getattr(graph, "impl", graph)
    rows = {(*row[:3], getattr(row[3], "identifier", row[3])) for row in graph.quads()}
    return graph.default_graph.identifier, {row for row in rows if not isinstance(row[0], Literal)}


def _run(engine, call, data, options):
    shapes = Graph().parse(data=PREFIXES + SHAPES, format="turtle")
    if call == "shacl_rules":
        return _statements(engine.shacl_rules(data, shacl_graph=shapes, **options))
    if call == "validate":
        return engine.validate(data, shacl_graph=shapes, advanced=True, **options)[0]
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    runner = getattr(engine, call, None) or (
        ReferenceRunner if engine is pyshacl else RuleExpandRunner
    )
    ontology = options.pop("ont_graph", None)
    run = runner(
        wrapper.from_rdflib(data),
        shacl_graph=shapes,
        ont_graph=ontology,
        options={"advanced": True, **options},
    )
    run.run()
    return _statements(run.target_graph)


@pytest.mark.parametrize("ontology", [None, "ex:p rdfs:domain ex:C ; rdfs:range ex:V ."])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("inference", [None, "rdfs", "owlrl"])
@pytest.mark.parametrize("call", CALLS)
@pytest.mark.parametrize("places", [(MINE,), (OTHER,), (UNNAMED, MINE), (OTHER, UNNAMED)])
def test_what_rules_add_is_where_pyshacl_adds_it(places, call, inference, inplace, ontology):
    found = []
    kinds = [(pyshacl, Dataset), (turbo, rdflib_turbo.Dataset)]
    # With one of RDFLib, what the graph without a name has is added to the default graph too.
    if UNNAMED not in places:
        kinds.append((turbo, Dataset))
    for engine, kind in kinds:
        options = {"inference": inference, "inplace": inplace}
        if ontology:
            options["ont_graph"] = Graph().parse(data=PREFIXES + ontology, format="turtle")
        data = _data(kind, places)
        found.append((_run(engine, call, data, options), _statements(data)))
    assert all(each == found[0] for each in found[1:])


@pytest.mark.parametrize("kind", [Dataset, rdflib_turbo.Dataset])
def test_a_clone_knows_its_default_graph(kind):
    data = _data(kind, (OTHER, MINE))
    copy = DataGraph.from_rdflib(data).clone()
    assert _statements(copy) == _statements(data)
    assert copy.impl.default_graph.identifier == MINE
    copy.impl.default_graph.add((MINE, MINE, MINE))
    assert _statements(copy) != _statements(data)
