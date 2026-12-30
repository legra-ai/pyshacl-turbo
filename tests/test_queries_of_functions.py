"""What a query of a function can see is judged with the names that the query has.

Inference says that the literals have a class, which the data of a function can't hold.
"""

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl_turbo._literal_facts import Readers, Watch, WatchedData
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import RDF, RDFS, Graph, Literal, URIRef, plugin
from rdflib.plugins.sparql import prepareQuery
from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS
from rdflib.query import Processor

F = URIRef("http://e/f")
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = PREFIXES + 'ex:a a ex:C ; ex:p "x" , "y" .'
SHAPES = (
    PREFIXES + "ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:expression [ ex:f ( sh:this ) ] ."
)
OF_LITERALS = "ASK { ?s ex:type ?c FILTER(isLiteral(?s)) }"
RELATIVE = "ASK { ?s <#type> ?c FILTER(isLiteral(?s)) }"
NAMES = {"ex": RDF}
BASE = str(RDF)[:-1]


def _bound(data):
    data.bind("ex", RDF, override=True, replace=True)
    return data.query(OF_LITERALS)


def _own_processor(data):
    processor = plugin.get("sparql", Processor)(getattr(data, "impl", data))
    return data.query(OF_LITERALS, processor, initNs=NAMES)


SEE_A_LITERAL = {
    "initNs": lambda data: data.query(OF_LITERALS, initNs=NAMES),
    "initNs by position": lambda data: data.query(OF_LITERALS, "sparql", "sparql", NAMES),
    "query by name": lambda data: data.query(query_object=OF_LITERALS, initNs=NAMES),
    "not by the store": lambda data: data.query(
        OF_LITERALS, initNs=NAMES, use_store_provided=False
    ),
    "a prefix of the data": _bound,
    "base": lambda data: data.query(RELATIVE, base=BASE),
    "BASE": lambda data: data.query(f"BASE <{BASE}> {RELATIVE}"),
    "a variable PATH": lambda data: data.query(
        "ASK { ?s $PATH ?c FILTER(isLiteral(?s)) }", initBindings={"PATH": RDF.type}
    ),
    "bound predicate": lambda data: data.query(
        "ASK { ?s ?p ?c FILTER(isLiteral(?s)) }", initBindings={"p": RDF.type}
    ),
    "bound subject by position": lambda data: data.query(
        "ASK { ?s a ?c }", "sparql", "sparql", None, {"s": Literal("x")}
    ),
    "bound class": lambda data: data.query(
        "ASK { ?s a ?c FILTER(isLiteral(?s)) }", initBindings={"c": RDFS.Resource}
    ),
    "prepared": lambda data: data.query(prepareQuery(OF_LITERALS, initNs=NAMES)),
    "prepared with a base": lambda data: data.query(prepareQuery(RELATIVE, base=BASE)),
    "own processor": _own_processor,
}
SEE_NONE = {
    "initNs": lambda data: data.query("ASK { ?s z:p ?o }", initNs={"z": "http://e/"}),
    "rdf in the shapes only": lambda data: data.query(
        "ASK { ?s rdf:p ?o }", initNs={"rdf": "http://e/"}
    ),
    "base": lambda data: data.query("ASK { ?s <p> ?o }", base="http://e/"),
    "bindings": lambda data: data.query(
        "ASK { ?s <http://e/p> ?o }", initBindings={"o": Literal("x")}
    ),
}


@pytest.fixture(autouse=True)
def _no_functions_left():
    yield
    for name in [name for name in _CUSTOM_FUNCTIONS if str(name).startswith("http://e/")]:
        del _CUSTOM_FUNCTIONS[name]


def _conforms(engine, query, shapes=SHAPES):
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    run = engine.Validator(
        wrapper.from_rdflib(Graph().parse(data=DATA, format="turtle")),
        shacl_graph=Graph().parse(data=shapes, format="turtle"),
        options={"advanced": True, "inference": "rdfs"},
    )
    run.shacl_graph.add_shacl_function(
        str(F), lambda data, _: Literal(bool(query(data).askAnswer)), (False,)
    )
    return run.run()[0]


@pytest.mark.parametrize("name", SEE_A_LITERAL)
def test_a_query_that_misses_a_class_of_a_literal_is_an_error(name):
    assert _conforms(pyshacl, SEE_A_LITERAL[name]) is True
    with pytest.raises(NotImplementedError, match="classes of literals"):
        _conforms(turbo, SEE_A_LITERAL[name])


@pytest.mark.parametrize("name", SEE_NONE)
def test_a_query_with_names_of_its_own_that_misses_nothing(name):
    assert _conforms(pyshacl, SEE_NONE[name]) is _conforms(turbo, SEE_NONE[name]) is True


def test_a_query_that_calls_a_function_of_the_shapes():
    shapes = SHAPES + (
        " ex:g a sh:SPARQLFunction ; sh:parameter [ sh:path ex:v ] ;"
        ' sh:returnType xsd:boolean ; sh:ask "ASK { $v a ?t }" .'
    )
    text = "ASK { <http://e/a> <http://e/p> ?o FILTER(<http://e/g>(?o)) }"
    assert _conforms(pyshacl, lambda data: data.query(text), shapes) is True
    with pytest.raises(NotImplementedError, match="classes of literals"):
        _conforms(turbo, lambda data: data.query(text), shapes)


def test_the_prefixes_of_the_shapes_are_not_those_of_a_function():
    watch = Watch(
        Readers(Graph().parse(data=PREFIXES, format="turtle"), {RDFS.Resource}), {RDFS.Resource}
    )
    data = WatchedData(Graph(), watch)
    data.query("ASK { ?s ex:p ?o }", initNs={"ex": "http://e/"})
    assert not watch.asked
    data.query(OF_LITERALS, initNs=NAMES)
    assert watch.asked


@pytest.mark.parametrize("first", [0, 1])
def test_a_prefix_with_two_meanings_in_the_shapes(first):
    meanings = [f"{RDF}", "http://e/"]
    declared = "".join(
        f'ex:P{i} sh:declare [ sh:prefix "z" ; sh:namespace "{meanings[i]}"^^xsd:anyURI ] .\n'
        for i in (first, 1 - first)
    )
    text = 'ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:prefixes ex:P0 ; sh:select """%s""" ] .'
    for query, sees in (
        ("SELECT $this WHERE { $this <http://e/p> ?v . ?v z:type ?t }", True),
        ("SELECT $this WHERE { $this z:other ?v }", False),
    ):
        shapes = Graph().parse(data=PREFIXES + declared + text % query, format="turtle")
        assert (Readers(shapes, {RDFS.Resource}).reason() is not None) is sees
