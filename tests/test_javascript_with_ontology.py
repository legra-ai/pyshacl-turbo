"""Validation that may call back into Python uses the ontology it was given."""

import importlib.util
import json
import subprocess
import sys

import pyshacl
import pyshacl_turbo
import pytest
from rdflib import RDF, RDFS, BNode, Dataset, Graph, Literal, Namespace, URIRef
from rdflib_turbo import Dataset as NativeDataset
from rdflib_turbo import Graph as NativeGraph

needs_javascript = pytest.mark.skipif(
    importlib.util.find_spec("pyduktape2") is None, reason="pyduktape2 runs the JavaScript"
)

EX = Namespace("http://example.org/")
PREFIXES = """
@prefix : <http://example.org/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = ":a a :Child ; :p 1, 2 . "
CLASSES = ":Child a owl:Class ; rdfs:subClassOf :Parent . :Parent a owl:Class ."
CORE = ":S a sh:NodeShape ; sh:targetClass :Parent ; sh:property [ sh:path :p ; sh:maxCount 1 ] ."
SCRIPT = """
function small($this, $value) { return $value.lex < 2; }
function mark($this) {
    return [[$this, new NamedNode("http://example.org/made"), new NamedNode("http://example.org/yes")]];
}
"""


def read(text, graph=Graph):
    result = graph()
    result.parse(data=PREFIXES + text, format="turtle")
    return result


@pytest.fixture
def shapes(tmp_path):
    script = tmp_path / "shapes.js"
    script.write_text(SCRIPT)
    library = f'sh:jsLibrary [ sh:jsLibraryURL "{script.as_uri()}"^^xsd:anyURI ]'
    return {
        "core": CORE,
        "constraint": f""":S a sh:NodeShape ; sh:targetClass :Parent ; sh:property [ sh:path :p ;
            sh:js [ a sh:JSConstraint ; {library} ; sh:jsFunctionName "small" ] ] .""",
        "rule": f""":S a sh:NodeShape ; sh:targetClass :Parent ;
            sh:rule [ a sh:JSRule ; {library} ; sh:jsFunctionName "mark" ] ;
            sh:property [ sh:path :made ; sh:maxCount 0 ] .""",
    }


def conforms(package, data, shapes, **options):
    return package.validate(data, shacl_graph=read(shapes), js=True, **options)[0]


@needs_javascript
@pytest.mark.parametrize("graph", [Graph, NativeGraph])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("name", ["core", "constraint", "rule"])
def test_validation_sees_the_ontology(name, ontology, inplace, graph, shapes):
    def run(package, graph):
        data = read(DATA if ontology else DATA + CLASSES, graph)
        before = len(data)
        options = {"ont_graph": read(CLASSES)} if ontology else {}
        answer = conforms(
            package,
            data,
            shapes[name],
            inplace=inplace,
            advanced=name == "rule",
            **options,
        )
        made = (EX.a, EX.made, EX.yes) in data
        parent = (EX.a, URIRef("http://www.w3.org/1999/02/22-rdf-syntax-ns#type"), EX.Parent)
        schema = (EX.Child, URIRef("http://www.w3.org/2000/01/rdf-schema#subClassOf"), EX.Parent)
        return answer, made, parent in data, schema in data, len(data) == before

    result = run(pyshacl_turbo, graph)
    assert result == run(pyshacl, Graph)
    assert result[0] is False


@needs_javascript
@pytest.mark.parametrize("graph", [Graph, NativeGraph, NativeDataset])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("ontology", [False, True])
def test_rules_in_javascript_see_it_too(ontology, inplace, graph, shapes):
    data = read(DATA if ontology else DATA + CLASSES, graph)
    options = {"ont_graph": read(CLASSES)} if ontology else {}
    expanded = pyshacl_turbo.shacl_rules(
        data,
        shacl_graph=read(shapes["rule"]),
        js=True,
        inplace=inplace,
        **options,
    )
    made = (EX.a, EX.made, EX.yes)
    assert any(quad[:3] == made for quad in expanded.quads((*made, None)))
    assert bool(list(data.triples(made))) is inplace


def triples(graph):
    return {
        tuple("_" if isinstance(term, BNode) else str(term) for term in triple) for triple in graph
    }


@needs_javascript
@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("call", ["validate", "shacl_rules"])
def test_in_place_the_graph_holds_the_same_triples(call, ontology, shapes):
    found = []
    for package, graph in ((pyshacl_turbo, NativeGraph), (pyshacl, Graph)):
        data = read(DATA if ontology else DATA + CLASSES, graph)
        options = {"ont_graph": read(CLASSES)} if ontology else {}
        if call == "validate":
            options["advanced"] = True
        result = getattr(package, call)(
            data,
            shacl_graph=read(shapes["rule"]),
            js=True,
            inplace=True,
            **options,
        )
        found.append(triples(data))
        if call == "shacl_rules":
            assert triples(result.impl) == found[-1]
    assert found[0] == found[1]


@needs_javascript
@pytest.mark.parametrize("dataset", [Dataset, NativeDataset])
def test_a_dataset_holds_the_ontology_in_a_graph_of_its_own(dataset, shapes):
    label = "one\u2028two\x85 ."
    ontology = CLASSES + f':Child rdfs:label "{label}" .'
    data = dataset(default_union=True)
    data.parse(data=PREFIXES + ":g { " + DATA + " }", format="trig")
    answer = conforms(
        pyshacl_turbo, data, shapes["constraint"], ont_graph=read(ontology), inplace=True
    )
    assert answer is False
    copied = data.graph(URIRef("urn:pyshacl:inoculation"))
    assert set(copied) == set(read(ontology))
    assert (EX.Child, RDFS.label, Literal(label)) in copied
    assert len(data.graph(EX.g)) == 3


@pytest.mark.parametrize("unused", ["", ":library a sh:JSLibrary ."])
@pytest.mark.parametrize("call", ["validate", "shacl_rules"])
@pytest.mark.parametrize("dataset", [Dataset, NativeDataset])
def test_equal_names_of_blank_nodes_in_a_dataset_and_the_ontology(dataset, call, unused):
    """`_:b0` in the data and `_:b0` in the ontology are two nodes."""
    shapes = f""":S a sh:NodeShape ; sh:targetClass :Child ;
        sh:property [ sh:path rdfs:label ; sh:maxCount 0 ] . {unused}"""

    def run(package, graph):
        data, ontology = graph(), Graph()
        data.add((BNode("b0"), RDF.type, EX.Child))
        ontology.add((BNode("b0"), RDFS.label, Literal("another node")))
        options = {"shacl_graph": read(shapes), "ont_graph": ontology, "inplace": True}
        if call == "validate":
            assert package.validate(data, **options)[0] is True
        else:
            package.shacl_rules(data, **options)
        return len({quad[0] for quad in data.quads((None, None, None, None))})

    assert run(pyshacl_turbo, dataset) == run(pyshacl, Dataset) == 2


@needs_javascript
@pytest.mark.parametrize("call", ["validate", "shacl_rules"])
def test_in_place_the_graph_gets_the_prefixes_of_the_ontology(call, shapes):
    ontology = read("@prefix more: <http://example.org/more/> . " + CLASSES)
    ontology.bind("ex", "http://example.org/other/")
    found = []
    for package, graph in ((pyshacl_turbo, NativeGraph), (pyshacl, Graph)):
        data = read(DATA, graph)
        data.bind("ex", EX)
        getattr(package, call)(
            data, shacl_graph=read(shapes["core"]), ont_graph=ontology, js=True, inplace=True
        )
        found.append({prefix: str(namespace) for prefix, namespace in data.namespaces()})
    assert found[0]["more"] == "http://example.org/more/"
    assert found[0] == found[1]


@needs_javascript
@pytest.mark.parametrize("meta_shacl", [False, True])
@pytest.mark.parametrize("imports", [False, True])
@pytest.mark.parametrize("form", ["graph", "path", "text"])
@pytest.mark.parametrize("name", ["core", "constraint"])
def test_every_form_of_ontology_arrives(name, form, imports, meta_shacl, tmp_path, shapes):
    classes = tmp_path / "classes.ttl"
    classes.write_text(PREFIXES + CLASSES)
    text = (
        f"<{(tmp_path / 'main.ttl').as_uri()}> a owl:Ontology ; owl:imports <{classes.as_uri()}> ."
    )
    main = tmp_path / "main.ttl"
    main.write_text(PREFIXES + (text if imports else CLASSES))
    ontology = {
        "graph": lambda: Graph().parse(main, format="turtle"),
        "path": lambda: str(main),
        "text": main.read_text,
    }[form]

    def run(package, graph, do_owl_imports):
        return conforms(
            package,
            read(DATA, graph),
            shapes[name],
            ont_graph=ontology(),
            ont_graph_format="turtle",
            do_owl_imports=do_owl_imports,
            meta_shacl=meta_shacl,
        )

    for do_owl_imports in (False, True):
        answer = run(pyshacl_turbo, NativeGraph, do_owl_imports)
        assert answer is run(pyshacl, Graph, do_owl_imports)
        # An import counts only when the caller asks for it.
        assert answer is (imports and not do_owl_imports)


@needs_javascript
def test_an_error_in_javascript_leaves_the_data_as_it_was(tmp_path, shapes):
    data = read(DATA + CLASSES, NativeGraph)
    before = set(data)
    broken = shapes["constraint"].replace('"small"', '"missing"')
    with pytest.raises(Exception):  # noqa: B017 - the kind of error is tested elsewhere
        conforms(pyshacl_turbo, data, broken, ont_graph=read(CLASSES), inplace=True)
    assert set(data) == before


@needs_javascript
@pytest.mark.parametrize("arguments", [["-i", "rdfs"], ["-i", "rdfs", "-e", "ONT"], ["-e", "ONT"]])
def test_the_command_line(arguments, tmp_path, shapes):
    ontology = "ONT" in arguments
    files = {"data": DATA if ontology else DATA + CLASSES, "ONT": CLASSES}
    for name, text in {**files, "shapes": shapes["constraint"]}.items():
        (tmp_path / f"{name}.ttl").write_text(PREFIXES + text)
    arguments = [str(tmp_path / "ONT.ttl") if a == "ONT" else a for a in arguments]
    outcome = []
    for package in ("pyshacl", "pyshacl_turbo"):
        run = subprocess.run(
            [sys.executable, "-m", package, "--js", *arguments, "-f", "json-ld"]
            + ["-s", str(tmp_path / "shapes.ttl"), str(tmp_path / "data.ttl")],
            capture_output=True,
            text=True,
            check=False,
        )
        json.loads(run.stdout)
        outcome.append(run.returncode)
    assert set(outcome) == {1}


# None of these runs: pySHACL ignores them with js=False. Only the constraint is in use, so
# only that one needs the route through Python.
UNUSED = {
    "library": ":library a sh:JSLibrary .",
    "function": """:f a sh:JSFunction ; sh:parameter [ sh:path :x ] ;
        sh:returnType xsd:integer ; sh:jsFunctionName "f" .""",
    "constraint": """:Other a sh:NodeShape ; sh:targetNode :other ;
        sh:js [ a sh:JSConstraint ; sh:jsFunctionName "f" ] .""",
    "deactivated": """:Other a sh:NodeShape ; sh:deactivated true ; sh:targetNode :other ;
        sh:js [ a sh:JSConstraint ; sh:jsFunctionName "f" ] .""",
    "validator": """:Component a sh:ConstraintComponent ; sh:parameter [ sh:path :q ] ;
        sh:validator [ a sh:JSValidator ; sh:jsFunctionName "f" ] .""",
    "target type": """:Type a sh:JSTargetType ; rdfs:subClassOf sh:Target ;
        sh:jsFunctionName "f" .""",
}


@pytest.mark.parametrize("advanced", [False, True])
@pytest.mark.parametrize("graph", [Graph, NativeGraph])
@pytest.mark.parametrize("unused", UNUSED)
def test_unused_javascript_does_not_hide_the_ontology(unused, graph, advanced):
    answers = [
        package.validate(
            read(DATA, kind),
            shacl_graph=read(CORE + UNUSED[unused]),
            ont_graph=read(CLASSES),
            advanced=advanced,
        )[0]
        for package, kind in ((pyshacl_turbo, graph), (pyshacl, Graph))
    ]
    assert answers == [False, False]


def test_shapes_in_the_data_graph_with_unused_javascript():
    data = read(DATA + CORE + UNUSED["library"], NativeGraph)
    assert pyshacl_turbo.validate(data, ont_graph=read(CLASSES))[0] is False


@pytest.mark.parametrize("inplace", [False, True])
def test_rules_with_unused_javascript_see_the_ontology(inplace):
    rule = """:S a sh:NodeShape ; sh:targetClass :Parent ; sh:rule [ a sh:TripleRule ;
        sh:subject sh:this ; sh:predicate :made ; sh:object :yes ] ."""
    data = read(DATA, NativeGraph)
    expanded = pyshacl_turbo.shacl_rules(
        data,
        shacl_graph=read(rule + UNUSED["library"]),
        ont_graph=read(CLASSES),
        inplace=inplace,
    )
    made = (EX.a, EX.made, EX.yes)
    assert made in expanded
    assert (made in data) is inplace


def test_a_function_registered_in_python_does_not_hide_the_ontology():
    shapes = pyshacl_turbo.shapes_graph.ShapesGraph(read(CORE))
    shapes.add_shacl_function(EX.f, lambda *_: 1, ())
    answer = pyshacl_turbo.validate(
        read(DATA, NativeGraph), shacl_graph=shapes, ont_graph=read(CLASSES)
    )[0]
    assert answer is False


INFERENCES = ["rdfs", "owlrl", "both"]
# RDFS infers that the literal "x" is a :Value. pySHACL reports it, as it is no IRI.
LITERAL = ':a :label "x" . '
RANGE = ":label rdfs:range :Value ."
VALUE = ":S a sh:NodeShape ; sh:targetClass :Value ; sh:nodeKind sh:IRI . "
MARK = """:S a sh:NodeShape ; sh:targetClass :Value ; sh:rule [ a sh:TripleRule ;
    sh:subject :a ; sh:predicate :found ; sh:object sh:this ] ."""


def registered(text=VALUE):
    shapes = pyshacl_turbo.shapes_graph.ShapesGraph(read(text))
    shapes.add_shacl_function(EX.f, lambda *_: 1, ())
    return shapes


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("graph", [NativeGraph, NativeDataset])
@pytest.mark.parametrize(
    "kind", ["ignored", "registered", pytest.param("js=True", marks=needs_javascript)]
)
def test_inference_works_when_nothing_is_called(kind, graph, inference, ontology, inplace):
    shapes = {
        "ignored": lambda: read(VALUE + UNUSED["constraint"]),
        "registered": registered,
        "js=True": lambda: read(VALUE),
    }[kind]()
    data = read(LITERAL if ontology else LITERAL + RANGE, graph)
    options = {"ont_graph": read(RANGE)} if ontology else {}
    outcome = pyshacl_turbo.validate(
        data,
        shacl_graph=shapes,
        inference=inference,
        inplace=inplace,
        js=kind == "js=True",
        **options,
    )
    assert outcome[0] is False


@needs_javascript
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("graph", [Graph, NativeGraph, NativeDataset])
@pytest.mark.parametrize("function", ["validate", "shacl_rules"])
def test_inference_is_refused_when_javascript_is_called(
    function, graph, inference, ontology, inplace
):
    data = read(LITERAL if ontology else LITERAL + RANGE, graph)
    before = set(data.quads()) if graph is NativeDataset else set(data)
    options = {"ont_graph": read(RANGE)} if ontology else {}
    # For shacl_rules, only a rule runs something.
    rule = ':S sh:rule [ a sh:JSRule ; sh:jsFunctionName "none" ] .'
    shapes = VALUE if function == "validate" else MARK + rule
    with pytest.raises(NotImplementedError, match="Take the JavaScript and the registered"):
        getattr(pyshacl_turbo, function)(
            data,
            shacl_graph=read(shapes + UNUSED["constraint"]),
            inference=inference,
            inplace=inplace,
            js=True,
            **options,
        )
    assert before == (set(data.quads()) if graph is NativeDataset else set(data))


@needs_javascript
@pytest.mark.parametrize("graph", [Graph, NativeGraph, NativeDataset])
def test_shacl_rules_without_a_rule_needs_no_javascript(graph):
    data = read(LITERAL + RANGE, graph)
    expanded = pyshacl_turbo.shacl_rules(
        data, shacl_graph=read(UNUSED["constraint"]), inference="rdfs", js=True
    )
    expanded = getattr(expanded, "impl", expanded)
    assert (EX.a, EX.label, Literal("x")) in {tuple(row)[:3] for row in expanded}


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
def test_rules_with_inference_ignore_javascript_that_is_not_run(inference, ontology):
    options = {"ont_graph": read(RANGE)} if ontology else {}
    expanded = pyshacl_turbo.shacl_rules(
        read(LITERAL if ontology else LITERAL + RANGE, NativeGraph),
        shacl_graph=read(MARK + UNUSED["constraint"]),
        inference=inference,
        **options,
    )
    assert (EX.a, EX.found, Literal("x")) in expanded


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
@pytest.mark.parametrize("graph", [NativeGraph, NativeDataset])
@pytest.mark.parametrize("unused", sorted(set(UNUSED) - {"constraint"}))
def test_inference_works_with_javascript_that_no_shape_uses(unused, graph, inference, ontology):
    options = {"inference": inference, **({"ont_graph": read(RANGE)} if ontology else {})}
    text = LITERAL if ontology else LITERAL + RANGE
    shapes = read(VALUE + UNUSED[unused])
    assert pyshacl_turbo.validate(read(text, graph), shacl_graph=shapes, **options)[0] is False
    expanded = pyshacl_turbo.shacl_rules(
        read(text, graph), shacl_graph=read(MARK + UNUSED[unused]), **options
    )
    found = (EX.a, EX.found, Literal("x"))
    assert any(quad[:3] == found for quad in expanded.quads((*found, None)))


@pytest.mark.parametrize("inference", INFERENCES)
def test_rules_with_inference_ignore_an_unused_registered_function(inference):
    expanded = pyshacl_turbo.shacl_rules(
        read(LITERAL + RANGE, NativeGraph), shacl_graph=registered(MARK), inference=inference
    )
    assert (EX.a, EX.found, Literal("x")) in expanded


def test_rules_with_inference_refuse_a_registered_function_that_they_use():
    rule = MARK.replace("sh:object sh:this", "sh:object [ :f ( sh:this ) ]")
    data = read(LITERAL + RANGE, NativeGraph)
    with pytest.raises(NotImplementedError, match="registered in Python as http://example.org/f"):
        pyshacl_turbo.shacl_rules(data, shacl_graph=registered(rule), inference="rdfs")


@pytest.mark.parametrize("js", [False, True])
@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("inference", INFERENCES)
def test_rules_without_javascript_keep_inferred_facts_about_literals(inference, ontology, js):
    options = {"ont_graph": read(RANGE)} if ontology else {}
    expanded = pyshacl_turbo.shacl_rules(
        read(LITERAL if ontology else LITERAL + RANGE, NativeGraph),
        shacl_graph=read(MARK),
        inference=inference,
        js=js,
        **options,
    )
    assert (EX.a, EX.found, Literal("x")) in expanded


@pytest.mark.parametrize("inference", INFERENCES)
def test_shapes_without_rules_still_return_the_inferred_data(inference):
    shapes = read(""":S a sh:NodeShape ; sh:targetClass :Value ;
        sh:js [ a sh:JSConstraint ; sh:jsFunctionName "f" ] .""")
    expanded = pyshacl_turbo.shacl_rules(
        read(LITERAL + RANGE, NativeGraph), shacl_graph=shapes, inference=inference
    )
    assert (EX.label, RDF.type, RDF.Property) in expanded or inference == "owlrl"
    # It is inferred, but RDF has no literal as subject.
    assert not any(isinstance(row[0], Literal) for row in expanded)
