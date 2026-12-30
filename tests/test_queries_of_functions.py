"""What a query of a function can see is judged with the names that the query has.

Inference says that the literals have a class, which the data of a function can't hold.
"""

import re

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl_turbo import _literal_facts
from pyshacl_turbo._literal_facts import Readers, Watch, WatchedData
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import RDF, RDFS, BNode, Graph, Literal, URIRef, plugin
from rdflib.plugins.sparql import prepareQuery
from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS
from rdflib.plugins.sparql.parser import parseQuery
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


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("name", SEE_A_LITERAL)
def test_a_query_that_misses_a_class_of_a_literal_is_an_error(name):
    assert _conforms(pyshacl, SEE_A_LITERAL[name]) is True
    with pytest.raises(NotImplementedError, match="classes of literals"):
        _conforms(turbo, SEE_A_LITERAL[name])


@pytest.mark.parametrize("name", SEE_NONE)
def test_a_query_with_names_of_its_own_that_misses_nothing(name):
    assert _conforms(pyshacl, SEE_NONE[name]) is _conforms(turbo, SEE_NONE[name]) is True


@pytest.mark.needs_original(reason="compares with pySHACL itself")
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


@pytest.mark.parametrize(("prefixes", "judged"), [(4, True), (5, False)])
def test_a_query_whose_prefixes_can_mean_too_much(prefixes, judged):
    declared = "".join(
        f'ex:P{i} sh:declare [ sh:prefix "z{n}" ; sh:namespace "http://e/{n}/{i}/"^^xsd:anyURI ] .\n'
        for n in range(prefixes)
        for i in range(2)
    )
    pattern = " . ".join(f"$this z{n}:p ?v{n}" for n in range(prefixes))
    text = (
        f"ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:prefixes ex:P0 ; "
        f'sh:select "SELECT $this WHERE {{ {pattern} }}" ] .'
    )
    shapes = Graph().parse(data=PREFIXES + declared + text, format="turtle")
    reason = Readers(shapes, {RDFS.Resource}).reason()
    assert reason == (None if judged else "a query cannot be read beforehand")


HAS = "?s <http://e/p> ?o"
TYPE = "?s a ?t"


@pytest.mark.parametrize(
    ("where", "sees"),
    [
        # Only the rows in which ?s has a property count, and then it is no literal.
        (f"{HAS} OPTIONAL {{ {TYPE} }}", False),
        (f"{HAS} OPTIONAL {{ {TYPE} FILTER(?t != <http://e/D>) }}", False),
        (f"{{ {HAS} }} {{ {TYPE} }}", False),
        (f"{{ {TYPE} }} {{ {HAS} }}", False),
        (f"{HAS} MINUS {{ {TYPE} }}", False),
        (f"{HAS} FILTER NOT EXISTS {{ {TYPE} }}", False),
        (f"{HAS} BIND(EXISTS {{ {TYPE} }} AS ?e)", False),
        (f"{HAS} BIND(1 AS ?n) OPTIONAL {{ {TYPE} }}", False),
        (f"{HAS} OPTIONAL {{ ?s <http://e/q> ?v }} OPTIONAL {{ {TYPE} }}", False),
        (f"{HAS} MINUS {{ ?s <http://e/q> 1 }} OPTIONAL {{ {TYPE} }}", False),
        (f"GRAPH ?g {{ {HAS} }} OPTIONAL {{ {TYPE} }}", False),
        (f"{{ {HAS} }} UNION {{ ?s <http://e/q> ?v }} OPTIONAL {{ {TYPE} }}", False),
        # In some of these rows it can be one.
        (f"{{ {HAS} }} UNION {{ ?v <http://e/q> ?s }} OPTIONAL {{ {TYPE} }}", True),
        (f"?o <http://e/p> ?s OPTIONAL {{ {TYPE} }}", True),
        (f"{HAS} OPTIONAL {{ ?o a ?t }}", True),
        (f"{TYPE} OPTIONAL {{ {HAS} }}", True),
        (f"{TYPE} MINUS {{ {HAS} }}", True),
        (f"?v <http://e/p> ?o OPTIONAL {{ {HAS} }} OPTIONAL {{ {TYPE} }}", True),
        (f"{TYPE} FILTER EXISTS {{ {HAS} }}", True),
        # These are done before the last pattern, so one row for a literal changes the others.
        (f"MINUS {{ {TYPE} }} {HAS}", True),
        (f"OPTIONAL {{ {TYPE} }} {HAS}", True),
        (f"OPTIONAL {{ ?x <http://e/q> 1 FILTER EXISTS {{ {TYPE} }} }} {HAS}", True),
        (f"BIND(EXISTS {{ {TYPE} }} AS ?e) {HAS}", True),
        (f"{{ FILTER EXISTS {{ {TYPE} }} }} {HAS}", True),
        (f"{{ ?v <http://e/q> 1 MINUS {{ {TYPE} }} }} {{ {HAS} }}", True),
        # An EXISTS knows the row that it is asked for.
        (f"{HAS} FILTER EXISTS {{ ?s <http://e/q> ?v MINUS {{ {TYPE} }} }}", False),
        (f"{HAS} FILTER EXISTS {{ OPTIONAL {{ {TYPE} }} }}", True),
        (f"{HAS} FILTER EXISTS {{ FILTER NOT EXISTS {{ {TYPE} }} }}", False),
        # RDFLib hides from these conditions the values that the row outside already had.
        (
            (
                f"{HAS} FILTER EXISTS {{ ?s <http://e/q> ?v {{ ?s <http://e/p> ?w "
                f"FILTER EXISTS {{ {TYPE} }} }} }}"
            ),
            True,
        ),
        (f"{HAS} FILTER EXISTS {{ {HAS} BIND(EXISTS {{ {TYPE} }} AS ?e) FILTER(?e) }}", True),
        (
            (
                f"{HAS} OPTIONAL {{ ?s <http://e/q> ?v OPTIONAL {{ ?s <http://e/r> ?w "
                f"FILTER EXISTS {{ {TYPE} }} }} }}"
            ),
            True,
        ),
        (
            f"{HAS} OPTIONAL {{ ?s <http://e/q> ?v FILTER EXISTS {{ {TYPE} }} }}",
            False,
        ),
        # The subquery counts its own rows.
        (f"{HAS} {{ SELECT (COUNT(*) AS ?n) {{ {TYPE} }} }}", True),
        (f"{HAS} {{ SELECT ?s {{ {TYPE} }} LIMIT 1 }}", True),
        (f"{HAS} FILTER EXISTS {{ SELECT ?s {{ {TYPE} }} LIMIT 1 }}", True),
        (f"VALUES ?s {{ 1 }} OPTIONAL {{ {TYPE} }}", True),
    ],
)
def test_a_type_that_only_counts_for_what_is_no_literal(where, sees):
    shapes = Graph().parse(data=PREFIXES, format="turtle")
    look = Readers(shapes, {RDFS.Resource}).look
    assert look(f"SELECT * {{ {where} }}", {})[0] is sees


@pytest.mark.parametrize(
    ("value", "sees"), [(URIRef("http://e/a"), False), (BNode("b"), False), (Literal(1), True)]
)
@pytest.mark.parametrize("position", [False, True])
def test_a_given_value_that_is_no_literal(value, sees, position):
    shapes = Graph().parse(data=PREFIXES, format="turtle")
    watch = Watch(Readers(shapes, {RDFS.Resource}), {RDFS.Resource})
    data = WatchedData(Graph(), watch)
    for query in ("SELECT * { ?s a ?t }", "SELECT * { ?s a ?t }"):
        if position:
            data.query(query, "sparql", "sparql", None, {"s": value})
        else:
            data.query(query, initBindings={"s": value})
        assert watch.asked is sees
    data.query("SELECT * { { SELECT ?s { ?s a ?t } LIMIT 1 } }", initBindings={"s": value})
    assert watch.asked


@pytest.mark.needs_original(reason="counts what RDFLib's own query engine reads")
def test_a_query_is_read_once_and_remembered(monkeypatch):
    read = []

    def counted(text):
        read.append(text)
        return parseQuery(text)

    for module in ("parser", "processor"):
        monkeypatch.setattr(f"rdflib.plugins.sparql.{module}.parseQuery", counted)
    monkeypatch.setattr(_literal_facts, "_MOST_REMEMBERED", 3)
    readers = Readers(Graph().parse(data=PREFIXES, format="turtle"), {RDFS.Resource})
    data = WatchedData(Graph(), Watch(readers, {RDFS.Resource}))
    looks = []
    monkeypatch.setattr(readers, "_judged", lambda *_: looks.append(1))
    text = "ASK { ?s ex:p ?o }"
    for _ in range(3):
        data.query(text, initNs={"ex": "http://e/"})
    # The first look and run share one reading. After that, only RDFLib reads it.
    assert (len(read), len(looks)) == (3, 1)
    data.query(text, initNs={"ex": "http://f/"})
    data.query(text, initNs={"ex": "http://e/"}, base="http://g/")
    data.query(text, initNs={"ex": "http://e/"}, initBindings={"s": URIRef("http://e/a")})
    assert (len(read), len(looks)) == (6, 4)
    assert len(readers._looked_at) == 1


def test_a_query_that_cannot_be_read_gives_the_error_of_rdflib():
    data = WatchedData(Graph(), Watch(Readers(Graph(), {RDFS.Resource}), {RDFS.Resource}))
    for query in ("ASK { ?s none:p ?o }", "ASK {"):
        with pytest.raises(Exception) as expected:
            Graph().query(query)
        with pytest.raises(type(expected.value), match=re.escape(str(expected.value))):
            data.query(query)
