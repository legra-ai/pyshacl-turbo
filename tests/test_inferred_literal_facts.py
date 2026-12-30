"""Validation and rules use what inference says about literals, for every kind of data.

With ``ex:p rdfs:range ex:Val`` the value ``"x"`` of ``ex:p`` is an ``ex:Val``. RDF has no
statement with a literal as subject, so such facts were lost for text, files and graphs of
RDFLib, and violations were missed. pySHACL keeps them; the expected results come from it.
"""

import subprocess
import sys

import pyoxigraph
import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import SH, BNode, Dataset, Graph, Literal, URIRef
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

INFERENCES = ["rdfs", "owlrl", "both"]
GRAPHS = {
    "rdflib-graph": Graph,
    "rdflib-dataset": Dataset,
    "native-graph": NativeGraph,
    "native-dataset": NativeDataset,
}
KINDS = ["text", "bytes", "file", "pyoxigraph", *GRAPHS]
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
FACTS = PREFIXES + 'ex:a ex:p "x", _:b . _:b ex:q 1 .\n'
ONTOLOGY = PREFIXES + "ex:p rdfs:range ex:Val .\n"
DATA = FACTS + ONTOLOGY
SHAPES = {
    "target": "ex:S a sh:NodeShape ; sh:targetClass ex:Val ; sh:nodeKind sh:IRI .",
    "class": """ex:S a sh:NodeShape ; sh:targetNode ex:a ;
      sh:property [ sh:path ex:p ; sh:class ex:Val ] .""",
    "path": """ex:S a sh:NodeShape ; sh:targetNode ex:a ;
      sh:property [ sh:path ( ex:p <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ) ;
        sh:disjoint ex:none ; sh:maxCount 0 ] .""",
    "sparql": """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:sparql [ sh:select
      "SELECT $this ?value WHERE { $this <http://e/p> ?value . ?value a <http://e/Val> }" ] .""",
    "conforming": "ex:S a sh:NodeShape ; sh:targetClass ex:Val ; sh:not [ sh:datatype ex:none ] .",
}
FOUND = URIRef("http://e/found")
RULES = """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:rule [ a sh:SPARQLRule ; sh:construct
  "CONSTRUCT { $this <http://e/found> ?v } WHERE { $this <http://e/p> ?v . ?v a <http://e/Val> }"
] ."""


def _data(kind, tmp_path, text=DATA):
    if kind == "text":
        return text
    if kind == "bytes":
        return text.encode()
    if kind == "file":
        path = tmp_path / "data.ttl"
        path.write_text(text)
        return str(path)
    if kind == "pyoxigraph":
        store = pyoxigraph.Store()
        store.load(text.encode(), format=pyoxigraph.RdfFormat.TURTLE)
        return store
    return GRAPHS[kind]().parse(data=text, format="turtle")


def _kind(term):
    return "blank node" if isinstance(term, BNode) else term


def _results(outcome):
    conforms, report, _ = outcome
    found = [
        (str(_kind(report.value(node, SH.focusNode))), str(_kind(report.value(node, SH.value))))
        for node in report.objects(None, SH.result)
    ]
    return conforms, sorted(found)


def _expected(name, **options):
    return _results(pyshacl.validate(DATA, shacl_graph=PREFIXES + SHAPES[name], **options))


def _literal_subjects(graph):
    return [s for s in graph.subjects() if isinstance(s, Literal)]


def _found(graph):
    graph = getattr(graph, "impl", graph)
    quads = graph.quads() if graph.context_aware else graph
    return sorted(str(_kind(row[2])) for row in quads if row[1] == FOUND)


@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("name", SHAPES)
@pytest.mark.parametrize("kind", KINDS)
def test_validation_uses_inferred_facts_about_literals(kind, name, inference, tmp_path):
    shapes = PREFIXES + SHAPES[name]
    outcome = turbo.validate(_data(kind, tmp_path), shacl_graph=shapes, inference=inference)
    expected = _expected(name, inference=inference)
    assert expected[0] is (name == "conforming")
    assert _results(outcome) == expected


@pytest.mark.parametrize("options", [{"js": True}, {"advanced": True}, {"inplace": True}], ids=str)
@pytest.mark.parametrize("kind", KINDS)
def test_options_do_not_lose_the_facts(kind, options, tmp_path):
    shapes = PREFIXES + SHAPES["target"]
    data = _data(kind, tmp_path)
    outcome = turbo.validate(data, shacl_graph=shapes, inference="rdfs", **options)
    assert _results(outcome) == _expected("target", inference="rdfs")


@pytest.mark.parametrize("kind", KINDS)
def test_shapes_and_data_in_one_document(kind, tmp_path):
    text = DATA + SHAPES["target"]
    outcome = turbo.validate(_data(kind, tmp_path, text), inference="rdfs")
    assert _results(outcome) == _results(pyshacl.validate(text, inference="rdfs"))
    assert outcome[0] is False


@pytest.mark.parametrize("kind", KINDS)
def test_an_ontology_says_something_about_literals(kind, tmp_path):
    options = {"shacl_graph": PREFIXES + SHAPES["target"], "ont_graph": ONTOLOGY}
    outcome = turbo.validate(_data(kind, tmp_path, FACTS), inference="rdfs", **options)
    assert _results(outcome) == _expected("target", inference="rdfs")


@pytest.mark.parametrize("kind", KINDS)
def test_rules_with_an_ontology(kind, tmp_path):
    options = {"shacl_graph": PREFIXES + RULES, "ont_graph": ONTOLOGY, "inference": "rdfs"}
    result = turbo.shacl_rules(_data(kind, tmp_path, FACTS), **options)
    assert _found(result) == ["blank node", "x"]


@pytest.mark.parametrize("kind", KINDS)
def test_an_ontology_without_inference(kind, tmp_path):
    text = DATA + SHAPES["class"]
    ontology = PREFIXES + 'ex:a ex:p ex:b . ex:b a ex:Val . ex:a ex:q "y" .'
    outcome = turbo.validate(_data(kind, tmp_path, text), ont_graph=ontology)
    assert _results(outcome) == _results(pyshacl.validate(text, ont_graph=ontology))
    assert len(_results(outcome)[1]) == 2


@pytest.mark.parametrize("operation", ["validate", "shacl_rules"])
@pytest.mark.parametrize("kind", ["rdflib-graph", "rdflib-dataset"])
def test_a_wrapped_graph(kind, operation, tmp_path):
    data = DataGraph.from_rdflib(_data(kind, tmp_path))
    if operation == "validate":
        shapes = PREFIXES + SHAPES["target"]
        outcome = turbo.validate(data, shacl_graph=shapes, inference="rdfs")
        assert _results(outcome) == _expected("target", inference="rdfs")
    else:
        result = turbo.shacl_rules(data, shacl_graph=PREFIXES + RULES, inference="rdfs")
        assert _found(result) == ["blank node", "x"]


@pytest.mark.parametrize("node", ["ex:a", "http://e/a", "other:a"])
@pytest.mark.parametrize("kind", KINDS)
def test_prefixed_focus_nodes(kind, node, tmp_path):
    options = {"shacl_graph": PREFIXES + SHAPES["class"], "focus_nodes": [node]}
    outcome = turbo.validate(_data(kind, tmp_path), inference="rdfs", **options)
    expected = _results(pyshacl.validate(DATA, inference="rdfs", **options))
    assert _results(outcome) == expected


@pytest.mark.needs_original(reason="rdflib-turbo graphs do not support this yet")
@pytest.mark.parametrize("value", ["x", "wrong"])
@pytest.mark.parametrize("kind", [kind for kind in KINDS if not kind.startswith("native")])
def test_a_dash_test_case(kind, value, tmp_path):
    text = f"""@prefix dash: <http://datashapes.org/dash#> . {ONTOLOGY} {SHAPES["target"]}
      ex:a ex:p "x" .
      ex:test a dash:GraphValidationTestCase ; dash:expectedResult [ a sh:ValidationReport ;
        sh:conforms false ; sh:result [ a sh:ValidationResult ; sh:focusNode "{value}" ;
          sh:value "{value}" ; sh:sourceShape ex:S ; sh:resultSeverity sh:Violation ;
          sh:sourceConstraintComponent sh:NodeKindConstraintComponent ] ] ."""
    options = {"inference": "rdfs", "check_dash_result": True}
    outcome = turbo.validate(_data(kind, tmp_path, text), **options)
    assert outcome[0] is pyshacl.validate(text, **options)[0] is (value == "x")


@pytest.mark.parametrize("operation", ["validate", "shacl_rules"])
@pytest.mark.parametrize("kind", ["rdflib-graph", "rdflib-dataset"])
def test_a_function_in_python_that_no_shape_calls(kind, operation, tmp_path):
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + RULES, format="turtle"))
    shapes.add_shacl_function("http://e/f", print, ())
    options = {"shacl_graph": shapes, "inference": "rdfs", "advanced": True, "inplace": True}
    data = _data(kind, tmp_path)
    getattr(turbo, operation)(data, **options)
    assert _found(data) == ["blank node", "x"]


@pytest.mark.parametrize("kind", ["text", "file", "rdflib-graph", "native-graph"])
def test_a_list_of_data_graphs(kind, tmp_path):
    options = {"shacl_graph": PREFIXES + SHAPES["target"], "inference": "rdfs"}
    data = [_data(kind, tmp_path), PREFIXES + "ex:other ex:q ex:c ."]
    assert turbo.validate(data, **options)[0] is False
    each = turbo.validate_each(data, **options)
    assert [outcome[0] for outcome in each.values()] == [False, True]


@pytest.mark.parametrize("inference", INFERENCES)
def test_the_command_line(inference, tmp_path):
    data, shapes = _data("file", tmp_path), tmp_path / "shapes.ttl"
    shapes.write_text(PREFIXES + SHAPES["target"])
    command = [sys.executable, "-m", "pyshacl_turbo", "-s", str(shapes), "-i", inference, data]
    done = subprocess.run(command, capture_output=True, text=True, check=False)
    assert done.returncode == 1, done.stderr
    assert 'Literal("x")' in done.stdout


@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("kind", KINDS)
def test_rules_use_inferred_facts_about_literals(kind, inplace, inference, tmp_path):
    options = {"shacl_graph": PREFIXES + RULES, "inference": inference}
    result = turbo.shacl_rules(_data(kind, tmp_path), inplace=inplace, **options)
    if kind == "pyoxigraph":
        result = result if isinstance(result, Graph) else getattr(result, "impl", result)
    assert _found(result) == _found(pyshacl.shacl_rules(DATA, **options)) == ["blank node", "x"]


@pytest.mark.parametrize("operation", ["validate", "shacl_rules"])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("kind", ["rdflib-graph", "rdflib-dataset"])
def test_a_graph_of_rdflib_gets_only_rdf(kind, inplace, operation, tmp_path):
    data = _data(kind, tmp_path)
    before = set(data)
    options = {"shacl_graph": PREFIXES + RULES, "inference": "rdfs", "advanced": True}
    result = getattr(turbo, operation)(data, inplace=inplace, **options)
    assert (set(data) == before) is not inplace
    assert before <= set(data)
    assert not _literal_subjects(data)
    if inplace:
        assert _found(data) == ["blank node", "x"]
    if operation == "shacl_rules":
        assert not _literal_subjects(getattr(result, "impl", result))


@pytest.mark.parametrize("inplace", [False, True])
def test_a_pyoxigraph_store_gets_only_new_quads_in_place(inplace, tmp_path):
    data = _data("pyoxigraph", tmp_path)
    before = set(data)
    shapes = PREFIXES + RULES
    turbo.validate(data, shacl_graph=shapes, inference="rdfs", advanced=True, inplace=inplace)
    new = set(data) - before
    assert before <= set(data)
    assert bool(new) is inplace
    found = {str(quad.object) for quad in new if quad.predicate.value == str(FOUND)}
    assert ('"x"' in found) is inplace


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("kind", GRAPHS)
def test_a_validator_uses_the_facts(kind, inference, inplace, ontology, tmp_path):
    data = _data(kind, tmp_path, FACTS if ontology else DATA)
    shapes = Graph().parse(data=PREFIXES + SHAPES["target"], format="turtle")
    schema = Graph().parse(data=ONTOLOGY, format="turtle") if ontology else None
    validator = turbo.Validator(
        DataGraph.from_rdflib(data),
        shacl_graph=shapes,
        ont_graph=schema,
        options={"inference": inference, "inplace": inplace},
    )
    expected = _expected("target", inference=inference)
    assert _results(validator.run()) == expected
    assert _results(validator.run()) == expected


@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("kind", GRAPHS)
def test_a_rule_runner_uses_the_facts(kind, inference, tmp_path):
    shapes = Graph().parse(data=PREFIXES + RULES, format="turtle")
    runner = turbo.RuleExpandRunner(
        DataGraph.from_rdflib(_data(kind, tmp_path)),
        shacl_graph=shapes,
        options={"inference": inference},
    )
    assert _found(runner.run()) == ["blank node", "x"]


@pytest.mark.parametrize("value", ["<<( ex:a ex:b 'c'@en )>>", '"x"@ar--rtl', '"x"@en'])
def test_rdf_1_2_terms_of_a_pyoxigraph_store_are_kept(value):
    text = f"""{DATA} ex:p rdfs:subPropertyOf ex:q . ex:a ex:p {value} ."""
    store = pyoxigraph.Store()
    store.load(text.encode(), format=pyoxigraph.RdfFormat.TURTLE)
    before = set(store)
    [term] = pyoxigraph.parse(
        f"{PREFIXES} ex:a ex:p {value} .".encode(), format=pyoxigraph.RdfFormat.TURTLE
    )
    shapes = PREFIXES + SHAPES["conforming"]
    outcome = turbo.validate(store, shacl_graph=shapes, inference="rdfs", inplace=True)
    assert outcome[0] is True
    assert before <= set(store)
    node, name = pyoxigraph.NamedNode("http://e/a"), pyoxigraph.NamedNode("http://e/q")
    assert term.object in {quad.object for quad in store.quads_for_pattern(node, name, None)}


MORE_FACTS = {
    "subproperty": "ex:p rdfs:subPropertyOf ex:pp . ex:pp rdfs:range ex:Val .",
    "all-values": """ex:a a ex:R . ex:R a owl:Restriction ; owl:onProperty ex:p ;
      owl:allValuesFrom ex:Val .""",
    "inverse": "ex:inverse owl:inverseOf ex:p . ex:inverse rdfs:domain ex:Val .",
}
MORE_SHAPES = {
    "implicit-class": "ex:Val a sh:NodeShape , rdfs:Class ; sh:nodeKind sh:IRI .",
    "inverse-path": """ex:S a sh:NodeShape ; sh:targetNode ex:Val ;
      sh:property [ sh:path [ sh:inversePath rdf:type ] ; sh:maxCount 0 ] .""",
    "sparql-target": """ex:S a sh:NodeShape ; sh:nodeKind sh:IRI ; sh:target [ a sh:SPARQLTarget ;
      sh:select "SELECT ?this WHERE { ?this a <http://e/Val> }" ] .""",
    "rule": """ex:S a sh:NodeShape ; sh:targetClass ex:Val ; sh:rule [ a sh:TripleRule ;
        sh:subject ex:a ; sh:predicate ex:bad ; sh:object ex:o ] .
      ex:T a sh:NodeShape ; sh:targetNode ex:a ;
        sh:property [ sh:path ex:bad ; sh:maxCount 0 ] .""",
}


def _own_graph(text):
    return Graph().parse(data=text, format="turtle")


def _named(text):
    data = Dataset(default_union=True)
    data.graph(URIRef("http://e/g")).parse(data=text, format="turtle")
    return data


@pytest.mark.parametrize("make", [str, _own_graph, _named])
@pytest.mark.parametrize("value", ['"x"', '"x"@en', "5", '"x"^^ex:dt'])
@pytest.mark.parametrize("name", MORE_SHAPES)
@pytest.mark.parametrize("fact", MORE_FACTS)
def test_every_kind_of_fact_reaches_every_kind_of_shape(fact, name, value, make):
    """``conftest.py`` turns the aliases off, so RDFLib's own graphs hold this data."""
    prefixes = PREFIXES + (
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
        "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .\n"
    )
    data = prefixes + f"ex:a ex:p {value} .\n" + MORE_FACTS[fact]
    options = {
        "shacl_graph": prefixes + MORE_SHAPES[name],
        "inference": "rdfs" if fact == "subproperty" else "owlrl",
        "advanced": True,
    }
    expected = _results(pyshacl.validate(data, **options))
    assert expected[0] is False
    assert _results(turbo.validate(make(data), **options)) == expected
