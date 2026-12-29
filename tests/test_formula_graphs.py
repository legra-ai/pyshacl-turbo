"""Graphs with N3 formulas and variables, which rdflib-turbo keeps in RDFLib's Memory."""

import pyshacl
import pyshacl_turbo
import pytest
import rdflib
import rdflib_turbo
from pyshacl_turbo import compile_shapes
from rdflib import Literal, Namespace

E = Namespace("urn:e:")
SH = Namespace("http://www.w3.org/ns/shacl#")
PREFIXES = "@prefix : <urn:e:> . @prefix sh: <http://www.w3.org/ns/shacl#> .\n"
SHAPES = {
    "count": "sh:property [ sh:path :v ; sh:minCount 1 ]",
    "kind": "sh:property [ sh:path :v ; sh:nodeKind sh:Literal ]",
    "sparql": 'sh:sparql [ sh:select "SELECT $this WHERE { $this <urn:e:v> ?v }" ]',
}
DOCUMENTS = {
    "the value is in a formula": ":a a :T . :doc :says { :a :v 1 } .",
    "another node is in a formula": ":a a :T ; :v 1 . :doc :says { :b a :T } .",
    "the value is a formula": ":a a :T ; :v { :x :y :z } .",
    "the value is an empty formula": ":a a :T ; :v {} .",
    "the value is a variable": ":a a :T ; :v ?x .",
    "the focus node is a formula": "{ :x :y :z } a :T .",
    "the focus node is a variable": "?x a :T .",
    "a rule": ":a a :T . { ?x a :T } => { ?x :v 1 ; a :U } .",
    "a class is in a formula": (
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> . :S rdfs:subClassOf :T . "
        ":a a :S . :doc :says { :b a :S } ."
    ),
}


def shapes(name):
    text = PREFIXES + f":s a sh:NodeShape ; sh:targetClass :T ; {SHAPES[name]} ."
    return rdflib.Graph().parse(data=text, format="turtle")


def read(kind, text):
    graph = kind()
    graph.parse(data=PREFIXES + text, format="n3")
    return graph


def results(answer):
    conforms, report, _ = answer
    nodes = report.objects(None, SH.focusNode)
    # pySHACL gives a formula the text of its Python object as an IRI.
    return conforms, sorted(
        str(node) if str(node).startswith("urn:e:") else "node" for node in nodes
    )


@pytest.mark.parametrize("inference", ("none", "rdfs", "owlrl"))
@pytest.mark.parametrize("shape", SHAPES)
@pytest.mark.parametrize("name", DOCUMENTS)
def test_a_graph_gives_the_answer_of_pyshacl(name, shape, inference):
    text = DOCUMENTS[name]
    options = {"shacl_graph": shapes(shape), "inference": inference}
    expected = results(pyshacl.validate(read(rdflib.Graph, text), **options))
    assert results(pyshacl_turbo.validate(read(rdflib_turbo.Graph, text), **options)) == expected


@pytest.mark.parametrize("inference", ("none", "rdfs", "owlrl"))
@pytest.mark.parametrize("name", DOCUMENTS)
def test_no_statement_of_a_formula_is_a_fact_in_a_dataset(name, inference):
    # pySHACL takes them as facts when it infers on a Dataset. A Graph is right.
    options = {"shacl_graph": shapes("count"), "inference": inference}
    expected = results(pyshacl.validate(read(rdflib.Graph, DOCUMENTS[name]), **options))
    data = read(rdflib_turbo.Dataset, DOCUMENTS[name])
    assert results(pyshacl_turbo.validate(data, **options)) == expected


def test_a_compiled_program_validates_a_graph_with_formulas():
    program = compile_shapes(shapes("count"))
    assert program.validate(read(rdflib_turbo.Graph, DOCUMENTS["a rule"]))[0] is False
    assert program.validate(read(rdflib_turbo.Graph, ":a a :T ; :v {} ."))[0] is True


def test_inference_in_place_adds_facts_and_keeps_the_formula():
    data = read(rdflib_turbo.Graph, DOCUMENTS["a class is in a formula"])
    size = len(data)
    pyshacl_turbo.validate(data, shacl_graph=shapes("count"), inference="rdfs")
    assert len(data) == size
    pyshacl_turbo.validate(data, shacl_graph=shapes("count"), inference="rdfs", inplace=True)
    assert (E.a, rdflib.RDF.type, E.T) in data
    formula = data.value(E.doc, E.says)
    assert isinstance(formula, rdflib.graph.QuotedGraph) and len(formula) == 1


def test_shapes_and_ontology_with_formulas():
    text = PREFIXES + (
        ":s a sh:NodeShape ; sh:targetNode :a ; sh:property [ sh:path :v ; sh:minCount 1 ] . "
        ":doc :says { :s sh:property [ sh:path :w ; sh:minCount 1 ] } ."
    )
    with_formula = rdflib_turbo.Graph().parse(data=text, format="n3")
    data = rdflib_turbo.Graph().add((E.a, E.v, Literal(1)))
    ontology = read(rdflib_turbo.Graph, ":doc :says { :a :w 1 } .")
    assert pyshacl_turbo.validate(data, shacl_graph=with_formula, ont_graph=ontology)[0] is True


def test_rules_keep_a_clear_error():
    with pytest.raises(NotImplementedError, match="N3 formulas"):
        pyshacl_turbo.shacl_rules(
            read(rdflib_turbo.Graph, DOCUMENTS["a rule"]), shacl_graph=shapes("count")
        )
