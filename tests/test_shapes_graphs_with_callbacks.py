"""Inference beside JavaScript and Python, for each way to give the shapes and the data.

A shapes graph is not always a graph of RDFLib: a `Validator` without `shacl_graph` takes the
shapes from the data, and wraps that graph.
"""

import importlib.util

import pyoxigraph
import pyshacl
import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from pyshacl.graph_abstraction import DataGraph as ReferenceDataGraph
from pyshacl.rule_expand_runner import RuleExpandRunner as ReferenceRunner
from pyshacl_turbo._callbacks import (
    HiddenJavaScript,
    as_rdflib,
    calls_javascript,
    has_literals,
    mentions_javascript,
)
from pyshacl_turbo._literal_facts import Readers, lost_facts
from pyshacl_turbo._running import is_idle_rule, running_part
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo.rule_expand_runner import RuleExpandRunner
from rdflib import RDF, SH, Dataset, Graph, Literal, URIRef
from rdflib.compare import to_isomorphic
from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS

EX = "http://e/"
F, S, U, MADE = (URIRef(EX + name) for name in ("f", "S", "U", "made"))
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = {
    "no literal": "ex:a a ex:Low ; ex:p ex:o . ex:Low rdfs:subClassOf ex:C .\n",
    "literal": 'ex:a a ex:Low ; ex:p "x" . ex:Low rdfs:subClassOf ex:C .\n',
}
# Inference says that "x" is an ex:Val, for which no callback's data has a place.
TELLING = DATA["literal"] + "ex:p rdfs:range ex:Val .\n"
SHAPE = "ex:S a sh:NodeShape ; sh:targetClass ex:C ; "
RULE = "ex:R a sh:NodeShape ; sh:targetClass ex:C ; sh:rule [ %s ] .\n"
ON_MADE = "ex:S a sh:NodeShape ; sh:targetSubjectsOf ex:made ; sh:nodeKind sh:Literal .\n"
IN_PYTHON = {
    "function": SHAPE + "sh:expression [ ex:f ( [ sh:path ex:p ] ) ] . ex:f a ex:Function .",
    "rule": RULE
    % """a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ;
        sh:object [ ex:f ( sh:this ) ]"""
    + ON_MADE,
    "deactivated shape": SHAPE
    + """sh:nodeKind sh:Literal . ex:X a sh:NodeShape ; sh:targetClass ex:C ;
        sh:deactivated true ; sh:expression [ ex:f ( sh:this ) ] .""",
}
IN_JAVASCRIPT = {
    "constraint": SHAPE + 'sh:js [ a sh:JSConstraint ; sh:jsFunctionName "bad" ; LIBRARY ] .',
    "function": """ex:g a sh:JSFunction ; sh:parameter [ sh:path ex:v ] ;
        sh:returnType xsd:boolean ; sh:jsFunctionName "no" ; LIBRARY . """
    + SHAPE
    + "sh:expression [ ex:g ( sh:this ) ] .",
    "rule": RULE % 'a sh:JSRule ; sh:jsFunctionName "made" ; LIBRARY' + ON_MADE,
    "component": """ex:K a sh:ConstraintComponent ; sh:parameter [ sh:path ex:k ] ;
        sh:validator [ a sh:JSValidator ; sh:jsFunctionName "valid" ; LIBRARY ] . """
    + SHAPE
    + "ex:k 1 .",
}
SCRIPT = """
function no($v) { return false; }
function bad($this) { return [{ value: $this, message: "bad" }]; }
function valid($k, $value) { return false; }
function made($this) {
  return [[$this, TermFactory.namedNode("http://e/made"), TermFactory.namedNode("http://e/x")]];
}
"""


def _parsed(text, graph):
    return graph.parse(data=PREFIXES + text, format="turtle")


def _named(text, graph):
    _parsed(text, graph.graph(URIRef(EX + "graph")))
    return graph


def _native_store(text):
    return _parsed(text, rdflib_turbo.StoreDataset(rdflib_turbo.Store()))


GRAPHS = {
    "rdflib graph": lambda text: _parsed(text, Graph()),
    "rdflib dataset": lambda text: _parsed(text, Dataset(default_union=True)),
    "rdflib named graph": lambda text: _named(text, Dataset(default_union=True)),
    "native graph": lambda text: _parsed(text, rdflib_turbo.Graph()),
    "native dataset": lambda text: _parsed(text, rdflib_turbo.Dataset(default_union=True)),
    "native named graph": lambda text: _named(text, rdflib_turbo.Dataset(default_union=True)),
    "native store": _native_store,
}
WRAPPED = {
    **GRAPHS,
    **{
        f"wrapped {name}": lambda text, make=make: DataGraph.from_rdflib(make(text))
        for name, make in GRAPHS.items()
    },
    "copy of a wrapped graph": lambda text: DataGraph.from_rdflib(
        GRAPHS["rdflib graph"](text)
    ).clone(identifier="shacl"),
    "one graph of a wrapped dataset": lambda text: DataGraph.from_rdflib(
        GRAPHS["rdflib named graph"](text)
    ).with_locked_context(EX + "graph"),
}


def _store(text):
    store = pyoxigraph.Store()
    store.load((PREFIXES + text).encode(), format=pyoxigraph.RdfFormat.TURTLE)
    return store


@pytest.fixture
def library(tmp_path):
    file = tmp_path / "functions.js"
    file.write_text(SCRIPT)
    return f'sh:jsLibrary [ sh:jsLibraryURL "{file.as_uri()}"^^xsd:anyURI ]'


@pytest.fixture(autouse=True)
def _no_functions_left():
    yield
    _CUSTOM_FUNCTIONS.pop(F, None)


def _false(data, *_):
    return Literal(False)


def _results(outcome):
    conforms, report, _ = outcome
    terms = (SH.focusNode, SH.value, SH.sourceConstraintComponent)
    nodes = report.subjects(RDF.type, SH.ValidationResult)
    return conforms, sorted(
        tuple(str(report.value(node, term)) for term in terms) for node in nodes
    )


def _made(result):
    result = getattr(result, "impl", result)
    rows = result.quads() if result.context_aware else result
    return {str(row[2]) for row in rows if row[1] == MADE}


def _run(engine, runner, data, shapes, **options):
    """A run with an object of the class, whose `shacl_graph` gets the function."""
    wrapper = ReferenceDataGraph if engine is pyshacl else DataGraph
    options = {"advanced": True, "use_js": bool(importlib.util.find_spec("pyduktape2")), **options}
    run = runner(wrapper.from_rdflib(data), shacl_graph=shapes, options=options)
    run.shacl_graph.add_shacl_function(str(F), _false, (False,))
    return run.run()


def _reference(data, shapes, inference, runner=pyshacl.Validator):
    make = GRAPHS["rdflib graph"]
    given = (make(data + shapes), None) if shapes is None else (make(data), make(shapes))
    outcome = _run(pyshacl, runner, *given, inference=inference)
    return _results(outcome) if runner is pyshacl.Validator else _made(outcome)


READERS = {
    "what runs": lambda graph: to_isomorphic(running_part(graph)).graph_digest(),
    "what rules run": lambda graph: to_isomorphic(running_part(graph, rules=True)).graph_digest(),
    "what one shape runs": lambda graph: to_isomorphic(running_part(graph, [U])).graph_digest(),
    "without javascript": lambda graph: len(HiddenJavaScript(graph).graph),
    "mentions javascript": mentions_javascript,
    "calls javascript": calls_javascript,
    "has literals": has_literals,
    "as rdflib": lambda graph: len(as_rdflib(graph)),
    "classes of literals": lambda graph: lost_facts(graph, "", "rdfs"),
    "what sees them": lambda graph: Readers(graph, {SH.NodeShape}).reason(),
    "rules that never run": lambda graph: sum(
        is_idle_rule(graph, rule) for rule in graph.objects(S, SH.rule)
    ),
    "names in use": lambda graph: _with_function(graph)._registered_in_use(),
}
EVERYTHING = """ex:S a sh:NodeShape ; sh:targetClass ex:C ; sh:nodeKind sh:IRI ;
    sh:expression [ ex:f ( [ sh:path ex:p ] ) ] ;
    sh:js [ a sh:JSConstraint ; sh:deactivated true ; sh:jsFunctionName "n" ] ;
    sh:rule [ a sh:JSRule ; sh:deactivated true ; sh:jsFunctionName "m" ] ,
      [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:q ; sh:object "x" ] ;
    sh:property [ sh:path ex:p ; sh:minCount 1 ] .
  ex:f a sh:JSFunction ; sh:jsFunctionName "f" ; sh:parameter [ sh:path ex:v ] .
  ex:U a sh:NodeShape ; sh:deactivated true ; sh:property ex:P . ex:P sh:path ex:z .
  ex:a a ex:C ; ex:p ex:o , "y" ."""


def _with_function(graph):
    shapes = turbo.ShapesGraph._of(graph)
    shapes.add_shacl_function(str(F), _false, (False,))
    return shapes


@pytest.mark.parametrize("kind", WRAPPED)
@pytest.mark.parametrize("reader", READERS)
def test_every_kind_of_graph_reads_the_same(reader, kind):
    expected = READERS[reader](GRAPHS["rdflib graph"](EVERYTHING))
    assert READERS[reader](WRAPPED[kind](EVERYTHING)) == expected


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("inference", ["rdfs", "both"])
@pytest.mark.parametrize("data", DATA)
@pytest.mark.parametrize("name", IN_PYTHON)
@pytest.mark.parametrize("kind", ["rdflib graph", "rdflib dataset", "native dataset"])
def test_shapes_in_the_data_of_a_validator(kind, name, data, inference, inplace):
    text = DATA[data] + IN_PYTHON[name]
    graph = GRAPHS[kind](text)
    outcome = _run(turbo, turbo.Validator, graph, None, inference=inference, inplace=inplace)
    reference = _run(
        pyshacl, pyshacl.Validator, GRAPHS["rdflib graph"](text), None, inference=inference
    )
    assert _results(outcome) == _results(reference)
    assert outcome[0] is False


@pytest.mark.parametrize("data", DATA)
@pytest.mark.parametrize("kind", ["rdflib graph", "rdflib dataset", "native dataset"])
def test_rules_in_the_data_of_a_runner(kind, data):
    text = DATA[data] + IN_PYTHON["rule"]
    options = {"inference": "rdfs"}
    outcome = _run(turbo, RuleExpandRunner, GRAPHS[kind](text), None, **options)
    reference = _run(pyshacl, ReferenceRunner, GRAPHS["rdflib graph"](text), None, **options)
    assert _made(outcome) == _made(reference) == {"false"}


@pytest.mark.parametrize("data", DATA)
@pytest.mark.parametrize("name", IN_PYTHON)
@pytest.mark.parametrize("kind", GRAPHS)
def test_shapes_in_a_graph_of_their_own(kind, name, data):
    expected = _reference(DATA[data], IN_PYTHON[name], "rdfs")
    options = {"inference": "rdfs", "advanced": True}
    outcome = turbo.validate(
        GRAPHS["rdflib graph"](DATA[data]),
        shacl_graph=_with_function(GRAPHS[kind](IN_PYTHON[name])),
        **options,
    )
    assert _results(outcome) == expected
    outcome = _run(
        turbo,
        turbo.Validator,
        GRAPHS["rdflib graph"](DATA[data]),
        GRAPHS[kind](IN_PYTHON[name]),
        inference="rdfs",
    )
    assert _results(outcome) == expected


def _in_file(text, folder):
    file = folder / "shapes.ttl"
    file.write_text(PREFIXES + text)
    return file


FORMS = {
    **{name: lambda text, _, make=make: make(text) for name, make in GRAPHS.items()},
    "text": lambda text, _: PREFIXES + text,
    "file": _in_file,
    "pyoxigraph": lambda text, _: _store(text),
}


@pytest.mark.skipif(not importlib.util.find_spec("pyduktape2"), reason="needs pyduktape2")
@pytest.mark.parametrize("data", DATA)
@pytest.mark.parametrize("name", IN_JAVASCRIPT)
@pytest.mark.parametrize("form", FORMS)
def test_shapes_with_javascript(form, name, data, library, tmp_path):
    shapes = IN_JAVASCRIPT[name].replace("LIBRARY", library)
    make = FORMS[form]
    options = {"inference": "rdfs", "advanced": True, "js": True}
    graph = GRAPHS["rdflib graph"]
    expected = _results(pyshacl.validate(graph(DATA[data]), shacl_graph=graph(shapes), **options))
    assert expected[0] is False
    apart = turbo.validate(graph(DATA[data]), shacl_graph=make(shapes, tmp_path), **options)
    assert _results(apart) == expected
    together = turbo.validate(make(DATA[data] + shapes, tmp_path), **options)
    assert _results(together) == _results(pyshacl.validate(graph(DATA[data] + shapes), **options))


@pytest.mark.parametrize("together", [False, True])
@pytest.mark.parametrize("name", ["function", "rule"])
def test_a_statement_that_a_function_would_miss_is_an_error_everywhere(name, together):
    graph = GRAPHS["rdflib graph"]
    shapes = IN_PYTHON[name]
    outcome = _run(turbo, turbo.Validator, graph(TELLING), graph(shapes), inference="rdfs")
    assert _results(outcome) == _reference(TELLING, shapes, "rdfs")
    shapes += "ex:V a sh:NodeShape ; sh:targetClass ex:Val ; sh:nodeKind sh:IRI ."
    given = (graph(TELLING + shapes), None) if together else (graph(TELLING), graph(shapes))
    with pytest.raises(NotImplementedError, match="ex:Val|http://e/Val"):
        _run(turbo, turbo.Validator, *given, inference="rdfs")


@pytest.mark.parametrize("called", ["", "; sh:expression [ ex:f ( sh:this ) ]"])
@pytest.mark.parametrize(
    "rule",
    [
        "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; sh:object 1",
        "a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:n ; sh:object [ ex:f ( sh:this ) ]",
        "a sh:SPARQLRule ; sh:construct 'CONSTRUCT { $this <http://e/made> 1 } WHERE { }'",
    ],
)
def test_a_deactivated_rule_does_not_stop_inference(rule, called):
    prefixes = "@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> . "
    text = f"{prefixes} ex:S a sh:NodeShape ; sh:targetNode ex:a {called} ; "
    text += f"sh:rule [ sh:deactivated true ; {rule} ] ."
    shapes = turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    shapes.add_shacl_function(URIRef("http://e/f"), lambda data, node: Literal(True), (False,))
    data = Graph().parse(data=prefixes + "ex:a ex:p ex:b .", format="turtle")
    options = {"advanced": True, "inference": "rdfs", "inplace": True}
    assert turbo.validate(data, shacl_graph=shapes, **options)[0] is True
    assert not {URIRef("http://e/made"), URIRef("http://e/n")} & set(data.predicates())
