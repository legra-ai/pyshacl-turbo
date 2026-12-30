"""JavaScript and Python don't get what inference says about literals: answer, warning or error."""

import importlib.util
import io
import logging
from functools import partial

import pyoxigraph
import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl_turbo._literal_facts import Readers, Watch, WatchedData, lost_facts
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import OWL, RDF, RDFS, SH, XSD, Dataset, Graph, Literal, Namespace, URIRef
from rdflib.compare import isomorphic
from rdflib.plugins.sparql import prepareQuery
from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = (
    PREFIXES
    + """ex:a a ex:Low ; ex:p "x" ; ex:n 5 ; ex:k ex:b ; rdfs:label "a"@en .
ex:b ex:p "y" ; ex:m 6 . ex:Low rdfs:subClassOf ex:C .\n"""
)
F = "http://e/f"
EX = Namespace("http://e/")
CALL = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:expression [ ex:f ( sh:this ) ] .\n"
RULE = """ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ a sh:TripleRule ;
  sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] .\n"""
ON_C = "ex:T a sh:NodeShape ; sh:targetClass ex:C ; "
SELECT = ON_C + 'sh:sparql [ sh:select """SELECT $this WHERE { %s }""" ] .'
RESOURCE = "<http://www.w3.org/2000/01/rdf-schema#Resource>"
SAME = "<http://www.w3.org/2002/07/owl#sameAs>"

# What inference says is new for a literal, so no shape has to look at it.
NEW_CLASSES = {
    "range": "ex:p rdfs:range ex:Val .",
    "class of a datatype": "xsd:integer rdfs:subClassOf ex:Number .",
    "wrong datatype": "ex:n rdfs:range xsd:string .",
}
TELLING = {
    "inverse": "ex:p owl:inverseOf ex:q .",
    "symmetric": "ex:p a owl:SymmetricProperty .",
    "equal literals": "ex:n a owl:FunctionalProperty . ex:a ex:n 7 .",
}
SEEN = {
    "target class of numbers": """ex:T a sh:NodeShape ; sh:targetClass xsd:decimal ;
        sh:nodeKind sh:IRI .""",
    "target class": "ex:T a sh:NodeShape ; sh:targetClass rdfs:Resource ; sh:nodeKind sh:IRI .",
    "implicit class": "rdfs:Resource a sh:NodeShape , rdfs:Class ; sh:nodeKind sh:IRI .",
    "objects of type": """ex:T a sh:NodeShape ; sh:targetSubjectsOf rdf:type ;
        sh:nodeKind sh:IRI .""",
    "path from a literal": ON_C
    + "sh:property [ sh:path ( ex:p rdf:type ) ; sh:minCount 1 ; sh:maxCount 1 ] .",
    "nested path": ON_C
    + "sh:property [ sh:path ex:p ; sh:property [ sh:path rdf:type ; sh:minCount 3 ] ] .",
    "inverse path": ON_C + "sh:property [ sh:path [ sh:inversePath rdf:type ] ; sh:maxCount 1 ] .",
    "path in a node": ON_C
    + "sh:property [ sh:path ex:p ; sh:node [ sh:property [ sh:path rdf:type ; sh:minCount 3 ] ] ]"
    + " .",
    "same as itself": ON_C + "sh:property [ sh:path ex:p ; sh:node [ sh:equals owl:sameAs ] ] .",
    "nodes of a datatype": """ex:T a sh:NodeShape ; sh:targetNode xsd:integer ;
        sh:property [ sh:path [ sh:inversePath rdf:type ] ; sh:maxCount 0 ] .""",
    "closed": "ex:T a sh:NodeShape ; sh:targetObjectsOf ex:p ; sh:closed true .",
    "closed values": ON_C + "sh:property [ sh:path ex:p ; sh:closed true ] .",
    "literal target": 'ex:T a sh:NodeShape ; sh:targetNode "x" ; sh:equals rdf:type .',
    "equals": ON_C + "sh:property [ sh:path ex:p ; sh:node [ sh:equals rdf:type ] ] .",
    "disjoint": ON_C + "sh:property [ sh:path ex:p ; sh:node [ sh:disjoint rdf:type ] ] .",
    "expression": ON_C + "sh:expression [ sh:path ( ex:p rdf:type ) ] .",
    "query": SELECT % f"$this <http://e/p> ?v . ?v a {RESOURCE}",
    "query for types": SELECT % "$this <http://e/p> ?v . ?v a ?t",
    "query for all": SELECT % "?s ?p ?o",
    "query for counts": SELECT
    % "{ SELECT $this (COUNT(*) AS ?n) WHERE { $this a ?t . ?s ?p ?o } GROUP BY $this }",
    "query for itself": SELECT % f"$this <http://e/n> ?v . ?v {SAME} ?w",
    "query in exists": SELECT % f"$this <http://e/p> ?v . FILTER NOT EXISTS {{ ?v a {RESOURCE} }}",
    "query with a calculated name": SELECT
    % """$this <http://e/p> ?v . ?v ?p ?t . FILTER(?p = IRI(CONCAT(
        'http://www.w3.org/1999/02/22-rdf-syntax-ns#', 'type')))""",
    "query with a bound name": SELECT
    % "BIND(IRI('http://www.w3.org/2002/07/owl#sameAs') AS ?p) $this <http://e/p> ?v . ?v ?p ?v",
    "query with an escaped name": SELECT
    % "$this <http://e/p> ?v . ?v <http://www.w3.org/1999/02/22-rdf-syntax-ns#t\\u0079pe> ?t",
    "query with another prefix": """ex:P sh:declare [ sh:prefix "z" ;
        sh:namespace "http://www.w3.org/1999/02/22-rdf-syntax-ns#"^^xsd:anyURI ] .
        ex:T a sh:NodeShape ; sh:targetClass ex:C ; sh:sparql [ sh:prefixes ex:P ;
        sh:select "SELECT $this WHERE { $this <http://e/p> ?v . ?v z:type ?t }" ] .""",
    "query path": SELECT % "$this <http://e/p>/a ?t",
    "query inverse path": SELECT % "$this a ?t . ?t ^a ?v . FILTER(isLiteral(?v))",
    "query negated path": SELECT % "$this <http://e/p> ?v . ?v !<http://e/p> ?t",
    "query optional path": SELECT % "$this <http://e/p>/a? ?t",
    "query target": """ex:T a sh:NodeShape ; sh:nodeKind sh:IRI ; sh:target [ a sh:SPARQLTarget ;
        sh:select "SELECT ?this WHERE { ?this a ?t }" ] .""",
    "query function": """ex:g a sh:SPARQLFunction ; sh:parameter [ sh:path ex:v ] ;
        sh:returnType xsd:boolean ; sh:ask "ASK { $v a ?t }" . """
    + ON_C
    + "sh:property [ sh:path ex:p ; sh:expression [ ex:g ( sh:this ) ] ] .",
    "component on types": """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:max ] ;
        sh:propertyValidator [ a sh:SPARQLSelectValidator ;
          sh:select "SELECT DISTINCT $this ?value WHERE { $this $PATH ?value }" ] . """
    + ON_C
    + "sh:property [ sh:path ex:p ; sh:property [ sh:path rdf:type ; ex:max 0 ] ] .",
    "rule": ON_C
    + """sh:closed false ; sh:rule [ a sh:SPARQLRule ; sh:construct
        "CONSTRUCT { $this <http://e/made> ?t } WHERE { $this <http://e/p> ?v . ?v a ?t }" ] .""",
}
UNSEEN = {
    "nothing else": "",
    "component": """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:max ] ;
        sh:propertyValidator [ a sh:SPARQLSelectValidator ;
          sh:select "SELECT DISTINCT $this ?value WHERE { $this $PATH ?value }" ] . """
    + ON_C
    + "sh:property [ sh:path ex:p ; ex:max 0 ] .",
    "classes of all": ON_C + "sh:property [ sh:path ex:p ; sh:class rdfs:Resource ] .",
    "not a literal": ON_C
    + "sh:property [ sh:path ex:n ; sh:not [ sh:class xsd:integer ] ; sh:maxCount 0 ] .",
    "count": ON_C
    + """sh:property [ sh:path ex:p ; sh:qualifiedMinCount 1 ;
        sh:qualifiedValueShape [ sh:class rdfs:Literal ] ] .""",
    "class of nodes": ON_C + "sh:property [ sh:path ex:k ; sh:class ex:C ] .",
    "class of literals": ON_C + "sh:property [ sh:path ex:p ; sh:class ex:C ] .",
    "datatype": ON_C + "sh:property [ sh:path ex:p ; sh:datatype xsd:string ; sh:maxCount 0 ] .",
    "type of the focus": ON_C + "sh:property [ sh:path rdf:type ; sh:maxCount 1 ] .",
    "closed": ON_C + "sh:closed true ; sh:ignoredProperties ( rdf:type ) .",
    "objects": "ex:T a sh:NodeShape ; sh:targetObjectsOf ex:p ; sh:nodeKind sh:IRI .",
    "subjects": "ex:T a sh:NodeShape ; sh:targetSubjectsOf ex:p ; sh:maxLength 3 .",
    "inverse": ON_C + "sh:property [ sh:path ( ex:p [ sh:inversePath ex:p ] ) ; sh:maxCount 0 ] .",
    "less than": ON_C + "sh:property [ sh:path ex:n ; sh:lessThan ex:p ] .",
    "query": SELECT % "$this a <http://e/C> ; <http://e/p> ?v . FILTER(isLiteral(?v))",
    "query for a class": SELECT
    % "$this a/<http://www.w3.org/2000/01/rdf-schema#subClassOf>* <http://e/C>",
    "query without the class": SELECT
    % "$this <http://e/p> ?v . FILTER NOT EXISTS { ?v a <http://e/C> }",
    "query with other subject": SELECT % "?x <http://e/p> ?v ; a ?t . FILTER($this = ?x)",
}
EX = Namespace("http://e/")


def _read_path(read, data, node):
    """Whether it finds an odd number, so that one statement less changes the answer."""
    found = read(data, node)
    if not isinstance(found, bool):
        found = len(list(found)) if hasattr(found, "__iter__") else bool(found)
    return Literal(found % 2 == 1)


READS = {
    "arguments": (lambda data, node: Literal(isinstance(node, Literal)), "answer"),
    "properties": (lambda data, node: Literal(bool(data.value(node, RDFS.label))), "answer"),
    "class of a node": (lambda data, node: Literal((node, RDF.type, RDFS.Class) in data), "answer"),
    "query": (
        lambda data, node: Literal(data.query("ASK { ?s <http://e/none> ?o }").askAnswer),
        "answer",
    ),
    "size": (lambda data, node: Literal(len(data) == 0), "warning"),
    "loop": (lambda data, node: Literal(not list(data)), "warning"),
    "copy": (lambda data, node: Literal(not list(data.clone())), "warning"),
    "statements of a node": (
        lambda data, node: Literal(not list(data.predicate_objects(node))),
        "answer",
    ),
    "values of a property": (
        lambda data, node: Literal(not list(data.subject_objects(RDFS.label))),
        "answer",
    ),
    "all types": (
        lambda data, node: Literal(not list(data.triples((None, RDF.type, None)))),
        "error",
    ),
    "types of a value": (
        lambda data, node: Literal(not list(data.objects(Literal("x"), RDF.type))),
        "error",
    ),
    **{
        f"path {name}": (partial(_read_path, read), outcome)
        for name, read, outcome in [
            # From a node to the classes of its values, some of which are literals.
            ("objects", lambda data, node: data.objects(node, EX.p / RDF.type), "error"),
            ("triples", lambda data, node: data.triples((node, EX.p / RDF.type, None)), "error"),
            ("slice", lambda data, node: data[node : EX.p / RDF.type], "error"),
            ("in", lambda data, node: (node, EX.p / RDF.type, RDFS.Resource) in data, "error"),
            ("value", lambda data, node: data.value(node, EX.p / RDF.type), "error"),
            ("star", lambda data, node: data.objects(node, (EX.p | RDF.type) * "*"), "error"),
            ("of a class", lambda data, _: data.objects(RDFS.Resource, ~RDF.type), "error"),
            ("subjects", lambda data, _: data.subjects(~RDF.type, RDFS.Resource), "answer"),
            ("to literals", lambda data, node: data.subjects(~EX.p / ~RDF.type, node), "error"),
            # No literal comes by.
            ("properties", lambda data, node: data.objects(node, EX.k / EX.p), "answer"),
            (
                "superclasses",
                lambda data, node: data.objects(node, RDF.type / (RDFS.subClassOf * "*")),
                "answer",
            ),
            (
                "of superclasses",
                lambda data, _: data.objects(EX.Low, (RDFS.subClassOf * "*")),
                "answer",
            ),
            ("back", lambda data, _: (EX.C, ~RDF.type / RDF.type, EX.C) in data, "answer"),
            ("instances", lambda data, _: data.objects(EX.C, ~RDF.type), "answer"),
            ("of instances", lambda data, _: data.objects(EX.C, ~RDF.type / EX.p), "answer"),
            ("to a class", lambda data, node: (node, EX.k / RDF.type, EX.C) in data, "answer"),
            (
                "to a superclass",
                lambda data, node: (node, EX.k / RDF.type / (RDFS.subClassOf * "*"), EX.C) in data,
                "answer",
            ),
        ]
    },
    "query for types": (
        lambda data, node: Literal(not data.query("ASK { ?s a ?t }").askAnswer),
        "error",
    ),
}


@pytest.fixture(autouse=True)
def _no_functions_left():
    yield
    _CUSTOM_FUNCTIONS.pop(URIRef(F), None)


@pytest.fixture
def messages():
    """The warnings of validation; its logger doesn't pass them on to pytest."""
    found = []
    handler = logging.Handler()
    handler.emit = lambda record: found.append(record.getMessage())
    logger = logging.getLogger("rdflib_turbo.shacl")
    logger.addHandler(handler)
    yield found
    logger.removeHandler(handler)


def _fails(data, node):
    return Literal(False)


def _reference(data, shapes, inference, function=_fails):
    options = {"inference": inference, "advanced": True}
    graph = ReferenceDataGraph.from_rdflib(Graph().parse(data=data, format="turtle"))
    shapes = Graph().parse(data=PREFIXES + shapes, format="turtle")
    validator = pyshacl.Validator(graph, shacl_graph=shapes, options=options)
    validator.shacl_graph.add_shacl_function(F, function, (False,))
    outcome = validator.run()
    _CUSTOM_FUNCTIONS.pop(URIRef(F), None)
    return outcome


def _ours(kind, data, shapes, inference, function=_fails, **options):
    graph = turbo.ShapesGraph(Graph().parse(data=PREFIXES + shapes, format="turtle"))
    graph.add_shacl_function(F, function, (False,))
    if kind != "text":
        data = {"graph": Graph, "native": NativeGraph}[kind]().parse(data=data, format="turtle")
    return turbo.validate(data, shacl_graph=graph, inference=inference, advanced=True, **options)


@pytest.mark.parametrize("name", TELLING)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_something_new_about_a_literal_is_an_error(kind, name):
    with pytest.raises(NotImplementedError, match=r"it has no place for \"") as caught:
        _ours(kind, DATA + TELLING[name], CALL, "both")
    assert "registered in Python as http://e/f and the data has literals" in str(caught.value)


ANSWERED = {
    "argument": lambda data, node: Literal(isinstance(node, Literal)),
    "type of a node": lambda data, node: Literal((node, RDF.type, RDFS.Class) in data),
    "count of a property": lambda data, node: Literal(len(set(data.subject_objects(EX.p))) == 0),
}
NOT_ANSWERED = {
    "types of a value": lambda data, node: Literal(not list(data.objects(Literal("x"), RDF.type))),
    "size": lambda data, node: Literal(len(data) == 0),
}


@pytest.mark.parametrize("function", ANSWERED)
@pytest.mark.parametrize("name", NEW_CLASSES)
@pytest.mark.parametrize("inference", ["rdfs", "owlrl", "both"])
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_a_function_that_does_not_see_a_new_class(kind, inference, name, function, messages):
    data, function = DATA + NEW_CLASSES[name], ANSWERED[function]
    expected = _reference(data, CALL, inference, function)
    outcome = _ours(kind, data, CALL, inference, function)
    assert outcome[0] is expected[0] is False
    assert isomorphic(outcome[1], expected[1])
    assert not [message for message in messages if "Inference" in message]


@pytest.mark.parametrize("function", NOT_ANSWERED)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_a_function_that_could_see_a_new_class_is_an_error(kind, function):
    data = DATA + NEW_CLASSES["range"]
    with pytest.raises(NotImplementedError, match="it was (asked for|read as a whole)"):
        _ours(kind, data, CALL, "rdfs", NOT_ANSWERED[function])


@pytest.mark.parametrize("name", SEEN)
def test_a_shape_that_could_see_the_difference_is_an_error(name):
    inference = "both" if name == "query for itself" else "rdfs"
    data = DATA
    if name == "target class of numbers":
        inference = "owlrl"
    with pytest.raises(NotImplementedError, match="the inferred data would be incomplete"):
        _ours("graph", data, CALL + SEEN[name], inference)


@pytest.mark.parametrize("name", UNSEEN)
@pytest.mark.parametrize("inference", ["rdfs", "owlrl", "both"])
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_shapes_that_cannot_see_the_difference_get_the_answer(kind, inference, name, messages):
    expected = _reference(DATA, CALL + UNSEEN[name], inference)
    outcome = _ours(kind, DATA, CALL + UNSEEN[name], inference)
    assert outcome[0] is expected[0] is False
    assert isomorphic(outcome[1], expected[1])
    assert not [message for message in messages if "Inference" in message]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("name", READS)
@pytest.mark.parametrize("kind", ["text", "graph", "native"])
def test_what_a_function_reads(kind, name, messages):
    function, outcome = READS[name]
    if outcome == "error":
        with pytest.raises(NotImplementedError, match="it was asked for the classes of literals"):
            _ours(kind, DATA, CALL, "rdfs", function)
        return
    conforms = _ours(kind, DATA, CALL, "rdfs", function)[0]
    assert conforms is _reference(DATA, CALL, "rdfs", function)[0]
    found = [message for message in messages if "read the whole data graph" in message]
    assert len(found) == (outcome == "warning")
    if found:
        assert "registered in Python as http://e/f read" in found[0]


@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize("kind", [Graph, Dataset, NativeGraph, NativeDataset, "pyoxigraph"])
def test_an_error_after_validation_leaves_the_data_unchanged(kind, function):
    if kind == "pyoxigraph":
        data = pyoxigraph.Store()
        data.load(DATA.encode(), format=pyoxigraph.RdfFormat.TURTLE)
    else:
        data = kind().parse(data=DATA, format="turtle")
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALL + RULE, format="turtle"))
    shapes.add_shacl_function(F, READS["all types"][0], (False,))
    before = {str(row) for row in data}
    with pytest.raises(NotImplementedError, match="it was asked for"):
        getattr(turbo, function)(
            data, shacl_graph=shapes, inference="rdfs", advanced=True, inplace=True
        )
    assert {str(row) for row in data} == before


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize("text", [False, True])
def test_a_function_can_have_the_graph_of_the_caller(function, inplace, text, messages):
    """Only with inplace=True does pySHACL add inferred facts to it, and before validation."""
    seen = []
    data = Graph().parse(data=DATA, format="turtle")
    ex = "http://e/"

    def reads(_, node):
        seen.append((node, RDF.type, URIRef(ex + "C")) in data)
        return Literal(True)

    options = {"inference": "rdfs", "advanced": True, "inplace": inplace}
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALL + RULE, format="turtle"))
    shapes.add_shacl_function(F, reads, (False,))
    getattr(turbo, function)(DATA if text else data, shacl_graph=shapes, **options)
    assert set(seen) == {False}
    found = [message for message in messages if "added to your graph after" in message]
    assert len(found) == (inplace and not text)
    if inplace:
        seen.clear()
        data = Graph().parse(data=DATA, format="turtle")
        validator = pyshacl.Validator(
            ReferenceDataGraph.from_rdflib(data), shacl_graph=shapes.graph, options=options
        )
        validator.shacl_graph.add_shacl_function(F, reads, (False,))
        validator.run()
        assert set(seen) == {True}


@pytest.mark.parametrize("reads", [False, True])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("graph", [Graph, NativeGraph])
@pytest.mark.parametrize("runner", [turbo.Validator, RuleExpandRunner])
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_function_that_reads_the_target_graph(runner, graph, inplace, reads, inference, messages):
    """The graph of a runner has the inferred facts only when it is done."""
    called = []

    def function(_, node):
        called.append(node)
        if reads:
            assert validator.target_graph is not None
        return Literal(True)

    validator = runner(
        DataGraph.from_rdflib(graph().parse(data=DATA, format="turtle")),
        shacl_graph=Graph().parse(data=PREFIXES + CALL + RULE, format="turtle"),
        options={"inference": inference, "advanced": True, "inplace": inplace},
    )
    validator.shacl_graph.add_shacl_function(F, function, (False,))
    validator.run()
    assert validator.target_graph is not None
    infers = inference != "none" and bool(called)
    assert sum("read target_graph of" in text for text in messages) == (
        infers and reads and not inplace
    )
    assert sum("added to your graph after" in text for text in messages) == (
        inference != "none" and inplace
    )


@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
@pytest.mark.parametrize(
    ("make", "warns"),
    [
        (lambda: DATA, False),
        (lambda: io.BytesIO(DATA.encode()), False),
        (lambda: [DATA, DATA], False),
        (lambda: [io.BytesIO(DATA.encode())], False),
        (lambda: Graph().parse(data=DATA, format="turtle"), True),
        (lambda: [DATA, Graph().parse(data=DATA, format="turtle")], False),
    ],
    ids=["text", "stream", "texts", "streams", "graph", "text and graph"],
)
def test_only_a_graph_can_be_read_by_its_owner(function, make, warns, messages):
    data = make()
    if function == "shacl_rules" and isinstance(data, list):
        pytest.skip("shacl_rules takes no list")
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALL + RULE, format="turtle"))
    shapes.add_shacl_function(F, lambda _, node: Literal(True), (False,))
    options = {"inference": "rdfs", "advanced": True, "inplace": True}
    getattr(turbo, function)(data, shacl_graph=shapes, **options)
    assert any("added to your graph after" in text for text in messages) == warns


def test_nothing_is_left_of_a_call_that_stopped(messages):
    """The same shapes, compiled once: each call has the outcome of its own function."""
    asks = [True]

    def function(data, node):
        if asks[0]:
            list(data.objects(Literal("x"), RDF.type))
        return Literal(False)

    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + CALL, format="turtle"))
    shapes.add_shacl_function(F, function, (False,))
    data = Graph().parse(data=DATA, format="turtle")
    for asked in [True, False, True]:
        asks[0] = asked
        options = {"shacl_graph": shapes, "inference": "rdfs", "advanced": True}
        if asked:
            with pytest.raises(NotImplementedError, match="it was asked for"):
                turbo.validate(data, **options)
        else:
            assert turbo.validate(data, **options)[0] is False
    assert turbo.validate(data, shacl_graph=shapes, advanced=True)[0] is False
    assert not messages


def test_a_literal_as_focus_of_the_call_counts():
    shapes = CALL + "ex:T a sh:NodeShape ; sh:closed true ; sh:targetNode ex:a ."
    assert _ours("graph", DATA, shapes, "rdfs")[0] is False
    readers = Readers(Graph().parse(data=PREFIXES + shapes), {RDFS.Resource}, literal_focus=True)
    assert readers.reason() == "a closed shape can apply to a literal"


@pytest.mark.skipif(importlib.util.find_spec("pyduktape2") is None, reason="needs pyduktape2")
@pytest.mark.parametrize(
    ("body", "warned"),
    [
        ("return false;", False),
        ('return !$data.find($this, TermFactory.namedNode("http://e/p"), null).next();', False),
        ("return !$data.find(null, null, null).next();", True),
    ],
)
def test_javascript_that_could_see_the_difference_gives_a_warning(body, warned, messages, tmp_path):
    script = tmp_path / "check.js"
    script.write_text(f"function check($this) {{\n{body}\n}}\n")
    shapes = f"""{PREFIXES}ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:js [
      a sh:JSConstraint ; sh:jsFunctionName "check" ;
      sh:jsLibrary [ sh:jsLibraryURL "{script.as_uri()}"^^xsd:anyURI ] ] ."""
    outcome = turbo.validate(DATA, shacl_graph=shapes, inference="rdfs", js=True)
    assert outcome[0] is False
    assert len([m for m in messages if "JavaScript read the whole data graph" in m]) == warned


@pytest.mark.skipif(importlib.util.find_spec("pyduktape2") is None, reason="needs pyduktape2")
def test_javascript_that_asks_for_every_class_gives_an_error(tmp_path):
    script = tmp_path / "check.js"
    script.write_text(
        "function check($this) {\n"
        f"return !$data.find(null, TermFactory.namedNode('{RDF.type}'), null).next();\n}}\n"
    )
    shapes = f"""{PREFIXES}ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:js [
      a sh:JSConstraint ; sh:jsFunctionName "check" ;
      sh:jsLibrary [ sh:jsLibraryURL "{script.as_uri()}"^^xsd:anyURI ] ] ."""
    with pytest.raises(NotImplementedError, match="classes of literals"):
        turbo.validate(DATA, shacl_graph=shapes, inference="rdfs", js=True)


def test_the_facts_that_say_nothing_new():
    data = Graph().parse(data=DATA, format="turtle")
    assert lost_facts(data, "", "rdfs") == ({RDFS.Resource}, None, None)
    classes, new, telling = lost_facts(data, "", "both")
    assert new is telling is None
    assert {RDFS.Resource, RDFS.Literal, OWL.sameAs, XSD.integer, XSD.decimal} <= classes
    in_v = f"<http://e/p> <{RDFS.range}> <http://e/V> ."
    classes, new, telling = lost_facts(data, in_v, "rdfs")
    assert telling is None
    assert new[1:] == (RDF.type, URIRef("http://e/V"))
    assert classes == {RDFS.Resource, URIRef("http://e/V")}
    # An inverse makes a literal the subject of another property.
    inverse = f"<http://e/p> <{OWL.inverseOf}> <http://e/of> ."
    assert lost_facts(data, inverse, "owlrl")[2][1] == URIRef("http://e/of")


def _watched(text="ex:a a ex:C ; ex:p ex:b ."):
    watch = Watch(Readers(Graph(), {RDFS.Resource}), {RDFS.Resource})
    return WatchedData(Graph().parse(data=PREFIXES + text, format="turtle"), watch), watch


def test_the_watch_notes_what_could_show_a_missing_statement():
    a, p, b = (URIRef(f"http://e/{name}") for name in "apb")
    data, watch = _watched()
    assert (a, p, b) in data
    assert (a, p, a) not in data
    assert list(data.objects(a, p)) == list(data.objects([a], p)) == [b]
    assert list(data.subjects(p, b)) == list(data.subjects(p, [b])) == [a]
    assert data.value(a, p) == b
    assert data.query("ASK { ?s <http://e/p> ?o }").askAnswer
    assert list(data.namespaces())
    assert not watch.seen
    assert not watch.asked
    for read in (
        lambda data: list(data.triples((Literal("x"), None, None))),
        lambda data: data.value(Literal("x"), RDF.type),
        lambda data: list(data.subjects(RDF.type, RDFS.Resource)),
        lambda data: data.query("ASK { ?s a ?o }"),
        lambda data: data.query(prepareQuery("ASK { ?s <http://e/p> ?o }")),
    ):
        data, watch = _watched()
        read(data)
        assert watch.asked
    for read in (
        lambda data: list(data.triples((None, None, None))),
        lambda data: data.impl,
        lambda data: data.clone(),
        lambda data: list(data.subject_predicates(a)),
        lambda data: len(data),
        lambda data: list(iter(data)),
    ):
        data, watch = _watched()
        read(data)
        assert watch.seen
        assert not watch.asked
    data, watch = _watched()
    list(data.subjects(RDF.type, SH.NodeShape))
    assert not watch.asked


@pytest.mark.parametrize(
    ("query", "sees"),
    [
        ("SELECT ?x WHERE { ?x <http://e/p> ?v }", False),
        ("SELECT ?x WHERE { ?x a <http://e/C> }", False),
        ("SELECT ?x WHERE { ?v a ?type }", True),
        ("SELECT ?x WHERE { ?v <http://e/p>* ?x }", True),
        ("SELECT ?x WHERE { ?v <http://e/p>* <http://e/a> }", False),
        ("SELECT ?x WHERE { ?v (<http://e/p>|a) ?x }", True),
        ("SELECT ?x WHERE { ?v !<http://e/p> ?x }", True),
        ("SELECT ?x WHERE { ?x ^a ?v }", True),
        ("SELECT ?x WHERE { ?v (!<http://e/p>)/<http://e/q> ?x }", True),
        ("SELECT ?x WHERE { ?v a/rdfs:subClassOf* <http://e/C> }", False),
        ("SELECT ?x WHERE { ?v a/rdfs:subClassOf* rdfs:Resource }", True),
        ("SELECT ?x WHERE { ?v a/rdfs:label ?x }", True),
        ("SELECT ?x WHERE { ?v a/a <http://e/C> }", True),
        ("SELECT ?x WHERE { VALUES ?v { 1 2 } ?x <http://e/p> ?v }", False),
        ("SELECT ?x WHERE { VALUES ?v { 1 2 } ?v a ?x }", True),
        ("DESCRIBE <http://e/a>", True),
        ("SELECT ?x WHERE { SERVICE <http://e/s> { ?x <http://e/p> ?v } }", True),
        ("SELECT nonsense", True),
    ],
)
def test_a_query_that_can_see_the_class_of_a_literal(query, sees):
    readers = Readers(Graph(), {RDFS.Resource})
    assert readers.look(query, {"rdfs": str(RDFS)})[0] is sees


@pytest.mark.parametrize(
    ("shapes", "reason"),
    [
        ("ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:nodeKind sh:IRI .", None),
        ("ex:S a sh:NodeShape ; sh:targetWhere [ sh:nodeKind sh:IRI ] .", "sh:targetWhere"),
        (ON_C + 'sh:expression [ sh:sparqlExpr "1 < 2" ] .', "sh:sparqlExpr"),
        # A shape without a name counts with the shape that refers to it.
        (ON_C + "sh:node [ a sh:NodeShape ; sh:nodeKind sh:IRI ] .", None),
        (ON_C + "sh:node [ a sh:NodeShape ; sh:hasValue rdfs:Resource ] .", "uses"),
        # The query of a target type.
        (
            """ex:S a sh:NodeShape ; sh:target [ a ex:Type ] .
            ex:Type a sh:SPARQLTargetType ; sh:select "SELECT ?this WHERE { ?this a ?type }" .""",
            "a query can match",
        ),
        # A function that a function calls.
        (
            ON_C
            + """sh:expression [ ex:outer ( sh:this ) ] .
            ex:outer a sh:SPARQLFunction ; sh:select "SELECT (<http://e/inner>(1) AS ?x) {}" .
            ex:inner a sh:SPARQLFunction ; sh:ask "ASK { ?v a ?type }" .""",
            "a query can match",
        ),
        # $PATH can be rdf:type here, but not in the next one.
        (
            """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] ;
              sh:propertyValidator [ a sh:SPARQLSelectValidator ;
                sh:select "SELECT $this ?value WHERE { $this $PATH ?value }" ] .
            ex:S a sh:NodeShape ; sh:targetObjectsOf ex:p ;
              sh:property [ sh:path rdf:type ; ex:k 1 ] .""",
            "",
        ),
        (
            """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] ;
              sh:propertyValidator [ a sh:SPARQLSelectValidator ;
                sh:select "SELECT $this ?value WHERE { $this $PATH ?value }" ] .
            ex:S a sh:NodeShape ; sh:targetObjectsOf ex:p ;
              sh:property [ sh:path ex:q ; ex:k 1 ] .""",
            None,
        ),
    ],
)
def test_what_in_a_shape_can_see_the_class_of_a_literal(shapes, reason):
    found = Readers(
        Graph().parse(data=PREFIXES + shapes, format="turtle"), {RDFS.Resource}
    ).reason()
    assert found is None if reason is None else reason in found


def test_what_nothing_can_run_is_no_silent_answer():
    """The component has no validator, and that only shows when a shape has focus nodes."""
    shapes = """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] .
      ex:S a sh:NodeShape ; sh:targetClass %s ; ex:k 1 .
      ex:R a sh:NodeShape ; sh:targetClass rdfs:Resource ; sh:nodeKind sh:IRI ."""
    for target in ("ex:C", "ex:Nobody"):
        with pytest.raises((turbo.ReportableRuntimeError, NotImplementedError)):
            turbo.validate(
                DATA, shacl_graph=PREFIXES + shapes % target, inference="rdfs", advanced=True
            )


@pytest.mark.parametrize(("path", "sees"), [("rdf:type", True), ("ex:q", False)])
def test_the_path_of_a_shape_in_a_query(path, sees):
    text = f"""ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] ;
          sh:propertyValidator [ a sh:SPARQLSelectValidator ;
            sh:select "SELECT $this ?value WHERE {{ $this $PATH ?value }}" ] .
        ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:property ex:P .
        ex:P sh:path {path} ; ex:k 1 ."""
    shapes = Graph().parse(data=PREFIXES + text, format="turtle")
    assert (Readers(shapes, {RDFS.Resource}).reason() is not None) is sees


@pytest.mark.parametrize("keep", [lambda data: data.objects, lambda data: data])
def test_data_that_a_function_keeps_for_the_next_call(keep, messages):
    kept = []

    def function(data, _):
        kept.append(keep(data))
        return Literal(True)

    assert _ours("graph", DATA, CALL, "rdfs", function)[0]
    assert not messages
    read = kept[0] if callable(kept[0]) else kept[0].objects
    assert not list(read(EX.b, EX.none))
    assert not messages
    list(read(EX.a, EX.p / RDF.type))
    assert len(messages) == 1
    assert "read the data of an earlier call" in messages[0]
