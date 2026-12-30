"""Statements with a literal as subject: used, but never written by inference."""

import random
from collections import Counter

import owlrl
import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import RDF, RDFS, SH, Dataset, Graph, Literal, Namespace

EX = Namespace("http://e/")
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = PREFIXES + "ex:a a ex:C ; ex:p 1 ."
ONTOLOGY = PREFIXES + "ex:C rdfs:subClassOf ex:D . ex:q rdfs:range ex:W ."
SHAPES = (
    PREFIXES
    + """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property [ sh:path ex:p ; sh:minLength 9 ] .
ex:L a sh:NodeShape ; sh:targetClass ex:V ; sh:nodeKind sh:IRI .
ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ; sh:subject sh:this ;
  sh:predicate ex:made ; sh:object [ sh:path ( ex:p rdfs:label ) ] ] ."""
)
KINDS = {
    "graph": Graph,
    "dataset": Dataset,
    "subclass": type("Mine", (Graph,), {}),
    "native graph": rdflib_turbo.Graph,
    "native dataset": rdflib_turbo.Dataset,
}


def _graph(text, kind=Graph):
    return kind().parse(data=text, format="turtle")


def _inferred(graph):
    """As inference leaves a graph: with statements about the literal."""
    graph.add((Literal(1), RDF.type, EX.V))
    graph.add((Literal(1), RDFS.label, EX.label))
    return graph


def _results(outcome):
    report = outcome[1]
    found = report.subjects(RDF.type, SH.ValidationResult)
    parts = (SH.focusNode, SH.value, SH.sourceConstraintComponent)
    return outcome[0], Counter(tuple(report.value(node, part) for part in parts) for node in found)


def _made(graph):
    graph = getattr(graph, "impl", graph)
    return {row[2] for row in _rows(graph) if row[1] == EX.made}


def _rows(graph):
    return list(graph.quads() if graph.context_aware else graph)


def _about_literals(graph):
    return {
        tuple(row)[:3]
        for row in _rows(getattr(graph, "impl", graph))
        if isinstance(row[0], Literal)
    }


OPTIONS = {
    "plain": {},
    "advanced": {"advanced": True},
    "in place": {"advanced": True, "inplace": True},
    "ontology": {"ont_graph": ONTOLOGY, "ont_graph_format": "turtle"},
    "inference": {"inference": "rdfs"},
    "focus node": {"focus_nodes": ["http://e/a"]},
    "one shape": {"use_shapes": ["http://e/S"]},
    "meta": {"meta_shacl": True},
}


@pytest.mark.parametrize("options", OPTIONS)
@pytest.mark.parametrize("kind", KINDS)
def test_validation_uses_them(kind, options):
    options = OPTIONS[options]
    data, reference = _inferred(_graph(DATA, KINDS[kind])), _inferred(_graph(DATA))
    before = _about_literals(data)
    outcome = turbo.validate(data, shacl_graph=_graph(SHAPES), **options)
    expected = pyshacl.validate(reference, shacl_graph=_graph(SHAPES), **options)
    assert _results(outcome) == _results(expected)
    assert outcome[0] is False
    # What the caller had stays, and nothing of the kind is added.
    assert _about_literals(data) == before
    assert _made(data) == ({EX.label} if options.get("inplace") else set())


@pytest.mark.parametrize("options", ["plain", "in place", "ontology"])
@pytest.mark.parametrize("kind", KINDS)
def test_rules_use_them(kind, options):
    options = OPTIONS[options]
    data = _inferred(_graph(DATA, KINDS[kind]))
    before = _about_literals(data)
    result = turbo.shacl_rules(data, shacl_graph=_graph(SHAPES), **options)
    assert _made(result) == {EX.label}
    assert _about_literals(data) == before
    assert _about_literals(result) <= before
    assert _made(data) == ({EX.label} if options.get("inplace") else set())


@pytest.mark.parametrize("kind", KINDS)
def test_compiled_shapes_and_runners_use_them(kind):
    def data():
        return _inferred(_graph(DATA, KINDS[kind]))

    expected = _results(pyshacl.validate(_inferred(_graph(DATA)), shacl_graph=_graph(SHAPES)))
    program = turbo.compile_shapes(_graph(SHAPES), advanced=True)
    assert _results(program.validate(data())) == expected
    assert _made(program.shacl_rules(data())) == {EX.label}
    given = data()
    assert _made(program.shacl_rules(given, inplace=True)) == _made(given) == {EX.label}
    options = {"shacl_graph": _graph(SHAPES), "options": {"advanced": True}}
    assert _results(turbo.Validator(DataGraph.from_rdflib(data()), **options).run()) == expected
    assert _made(RuleExpandRunner(DataGraph.from_rdflib(data()), **options).run()) == {EX.label}


def test_an_ontology_and_shapes_with_them():
    for given in ({"ont_graph": _inferred(_graph(ONTOLOGY))}, {}):
        shapes = _graph(SHAPES) if given else _inferred(_graph(SHAPES))
        outcome = turbo.validate(_graph(DATA), shacl_graph=shapes, **given)
        expected = pyshacl.validate(_graph(DATA), shacl_graph=shapes, **given)
        assert _results(outcome) == _results(expected)
    dataset = _inferred(_graph(ONTOLOGY, Dataset))
    assert turbo.validate(_graph(DATA), shacl_graph=_graph(SHAPES), ont_graph=dataset)[0] is False


@pytest.mark.parametrize("ontology", [None, ONTOLOGY])
@pytest.mark.parametrize("kind", ["graph", "dataset", "native graph", "native dataset"])
def test_a_function_in_python_cannot_have_them_yet(kind, ontology):
    text = PREFIXES + "ex:F a sh:NodeShape ; sh:targetNode ex:a ; %s [ ex:f ( sh:this ) ] ] ."
    rule = "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object"
    shapes = turbo.ShapesGraph(_graph(text % rule))
    shapes.add_shacl_function("http://e/f", lambda data, node: Literal(True), (False,))
    options = {"shacl_graph": shapes, "advanced": True}
    if ontology:
        options.update(ont_graph=ontology, ont_graph_format="turtle")
    for run in (turbo.validate, turbo.shacl_rules):
        with pytest.raises(
            NotImplementedError, match='a literal as subject: "1".*inference="owlrl"'
        ):
            run(_inferred(_graph(DATA, KINDS[kind])), **options)


def test_another_error_stays_as_it_is():
    class Broken(Graph):
        def triples(self, triple):
            raise ValueError("broken")

    data = Broken()
    for error in (ValueError, turbo.ReportableRuntimeError):
        try:
            turbo.validate(data, shacl_graph=_graph(SHAPES))
        except error as caught:
            assert "broken" in str(caught)
            return
    raise AssertionError("no error")


VALUES = ["ex:a", "ex:b", "ex:c", "1", "2", '"x"', '"y"@en', '"z"^^xsd:token', "true"]
SCHEMA = [
    "ex:p rdfs:range ex:V .",
    "ex:q rdfs:subPropertyOf ex:p .",
    "ex:C rdfs:subClassOf ex:D .",
    "ex:V rdfs:subClassOf ex:C .",
    "ex:p owl:inverseOf ex:r .",
    "ex:q a owl:FunctionalProperty .",
]
PATHS = [
    *("ex:p", "ex:q", "ex:r", "rdf:type", "owl:sameAs", "( ex:p rdf:type )"),
    *("[ sh:inversePath rdf:type ]", "( [ sh:inversePath rdf:type ] ex:p )"),
    *("[ sh:oneOrMorePath ex:p ]", "[ sh:zeroOrMorePath ex:r ]"),
]
CHECKS = [
    *("sh:maxCount 0", "sh:maxCount 1", "sh:minCount 2", "sh:class ex:V", "sh:minLength 2"),
    *("sh:nodeKind sh:IRI", "sh:nodeKind sh:Literal", "sh:datatype xsd:string", "sh:hasValue 1"),
    *("sh:in ( ex:a 1 )", "sh:not [ sh:class ex:V ]", "sh:equals ex:q", "sh:disjoint ex:q"),
]
TARGETS = [
    *(f"sh:targetClass {name}" for name in ("ex:C", "ex:V", "rdfs:Literal", "rdfs:Resource")),
    *("sh:targetClass xsd:string", "sh:targetSubjectsOf ex:p", "sh:targetObjectsOf ex:r"),
    *("sh:targetNode ex:a", "sh:targetNode 1", "sh:targetObjectsOf ex:p"),
]


@pytest.mark.parametrize("seed", range(80))
def test_random_data_after_owlrl(seed):
    pick = random.Random(seed)
    nodes, properties = VALUES[:3], ["ex:p", "ex:q"]
    lines = [
        f"{pick.choice(nodes)} {pick.choice(properties)} {pick.choice(VALUES)} ." for _ in range(6)
    ]
    lines += [f"{pick.choice(nodes)} a ex:C .", *pick.sample(SCHEMA, 3)]
    shapes = [
        f"ex:S{number} a sh:NodeShape ; {pick.choice(TARGETS)} ; "
        f"sh:property [ sh:path {pick.choice(PATHS)} ; {pick.choice(CHECKS)} ] ."
        for number in range(3)
    ]
    kind = pick.choice([Graph, Dataset])
    semantics = pick.choice([owlrl.OWLRL_Semantics, owlrl.RDFS_Semantics])
    found = []
    for engine in (pyshacl, turbo):
        data = _graph(PREFIXES + "\n".join(lines), kind)
        owlrl.DeductiveClosure(semantics).expand(data)
        outcome = engine.validate(data, shacl_graph=_graph(PREFIXES + "\n".join(shapes)))
        found.append(_results(outcome))
    assert found[0] == found[1], (lines, shapes)


@pytest.mark.parametrize("inference", ["rdfs", "owlrl", "both"])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("kind", KINDS)
def test_inference_never_writes_them(kind, inplace, inference):
    schema = " ex:C rdfs:subClassOf ex:D . ex:p rdfs:range ex:V ; owl:inverseOf ex:of ."
    text = DATA + schema
    options = {"shacl_graph": _graph(SHAPES), "inference": inference, "inplace": inplace}
    data = _graph(text, KINDS[kind])
    assert turbo.validate(data, advanced=True, **options)[0] is False
    assert not _about_literals(data)
    assert ((EX.a, RDF.type, EX.D) in {tuple(r)[:3] for r in _rows(data)}) is inplace
    data = _graph(text, KINDS[kind])
    result = turbo.shacl_rules(data, **options)
    assert not _about_literals(result)
    assert not _about_literals(data)


def test_a_native_store_never_gets_them():
    store = _graph(DATA + " ex:p rdfs:range ex:V .", rdflib_turbo.Dataset).store.backend
    options = {"shacl_graph": _graph(SHAPES), "inference": "rdfs", "inplace": True}
    turbo.shacl_rules(store, **options)
    query = "SELECT ?s { { ?s ?p ?o } UNION { GRAPH ?g { ?s ?p ?o } } FILTER(isLiteral(?s)) }"
    assert not list(store.query(query))


def test_what_is_in_a_named_graph_stays_and_what_is_new_there_goes():
    data = rdflib_turbo.Dataset()
    data.graph(EX.g).parse(data=DATA + " ex:p rdfs:range ex:V .", format="turtle")
    kept = (Literal(7), RDF.type, EX.V)
    data.graph(EX.g).add(kept)
    turbo.validate(data, shacl_graph=_graph(SHAPES), inference="both", inplace=True)
    assert _about_literals(data) == {kept}


TARGET_RUNS = [
    {"advanced": advanced, "inplace": inplace, "inference": inference}
    for advanced in (False, True)
    for inplace in (False, True)
    for inference in (None, "rdfs")
]


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("options", TARGET_RUNS, ids=str)
@pytest.mark.parametrize("runner", [turbo.Validator, RuleExpandRunner])
@pytest.mark.parametrize("kind", ["graph", "dataset", "native graph", "native dataset"])
def test_the_target_graph_has_what_was_inferred(kind, runner, options, ontology):
    """`target_graph` is what pySHACL validates: the caller's data only with inplace=True."""

    def run(run, wrapper, make):
        graph = make(default_union=True) if "dataset" in kind else make()
        text = PREFIXES + "ex:a a ex:C . ex:C rdfs:subClassOf ex:D ."
        graph.parse(data=text, format="turtle")
        shapes = (
            PREFIXES
            + """ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [
            a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:b ] ."""
        )
        extra = {"ont_graph": _graph(ONTOLOGY)} if ontology else {}
        given = run(wrapper(graph), shacl_graph=_graph(shapes), options=dict(options), **extra)
        given.run()
        looked_for = [(EX.a, EX.made, EX.b), (EX.a, RDF.type, EX.D)]
        target = given.target_graph.impl
        return [bool(list(g.triples(row))) for g in (target, graph) for row in looked_for]

    reference = pyshacl.Validator if runner is turbo.Validator else ReferenceRunner
    expected = run(
        reference, ReferenceDataGraph.from_rdflib, Dataset if "dataset" in kind else Graph
    )
    assert run(runner, DataGraph.from_rdflib, KINDS[kind]) == expected
