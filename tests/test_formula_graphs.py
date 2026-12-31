"""Graphs with N3 formulas and variables: of RDFLib, and of rdflib-turbo in RDFLib's Memory."""

import pyoxigraph
import pyshacl
import pyshacl_turbo
import pytest
import rdflib
import rdflib.graph
import rdflib_turbo
from pyshacl_turbo import ReportableRuntimeError, compile_shapes
from pyshacl_turbo.graph_abstraction import DataGraph
from rdflib import Literal, Namespace, URIRef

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
GRAPHS = pytest.mark.parametrize(
    "graph", [rdflib_turbo.Graph, rdflib.graph.Graph], ids=["rdflib-turbo", "rdflib"]
)
DATASETS = pytest.mark.parametrize(
    "dataset", [rdflib_turbo.Dataset, rdflib.graph.Dataset], ids=["rdflib-turbo", "rdflib"]
)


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
@GRAPHS
def test_a_graph_gives_the_answer_of_pyshacl(graph, name, shape, inference):
    text = DOCUMENTS[name]
    options = {"shacl_graph": shapes(shape), "inference": inference}
    expected = results(pyshacl.validate(read(rdflib.Graph, text), **options))
    assert results(pyshacl_turbo.validate(read(graph, text), **options)) == expected


@pytest.mark.parametrize("inference", ("none", "rdfs", "owlrl"))
@pytest.mark.parametrize("name", DOCUMENTS)
@DATASETS
def test_no_statement_of_a_formula_is_a_fact_in_a_dataset(dataset, name, inference):
    # pySHACL takes them as facts when it infers on a Dataset. A Graph is right.
    options = {"shacl_graph": shapes("count"), "inference": inference}
    expected = results(pyshacl.validate(read(rdflib.Graph, DOCUMENTS[name]), **options))
    data = read(dataset, DOCUMENTS[name])
    assert results(pyshacl_turbo.validate(data, **options)) == expected


@GRAPHS
def test_a_compiled_program_validates_a_graph_with_formulas(graph):
    program = compile_shapes(shapes("count"))
    assert program.validate(read(graph, DOCUMENTS["a rule"]))[0] is False
    assert program.validate(read(graph, ":a a :T ; :v {} ."))[0] is True


@GRAPHS
def test_inference_in_place_adds_facts_and_keeps_the_formula(graph):
    data = read(graph, DOCUMENTS["a class is in a formula"])
    size = len(data)
    pyshacl_turbo.validate(data, shacl_graph=shapes("count"), inference="rdfs")
    assert len(data) == size
    pyshacl_turbo.validate(data, shacl_graph=shapes("count"), inference="rdfs", inplace=True)
    assert (E.a, rdflib.RDF.type, E.T) in data
    formula = data.value(E.doc, E.says)
    assert isinstance(formula, rdflib.graph.QuotedGraph) and len(formula) == 1


@GRAPHS
def test_shapes_and_ontology_with_formulas(graph):
    text = PREFIXES + (
        ":s a sh:NodeShape ; sh:targetNode :a ; sh:property [ sh:path :v ; sh:minCount 1 ] . "
        ":doc :says { :s sh:property [ sh:path :w ; sh:minCount 1 ] } ."
    )
    with_formula = graph().parse(data=text, format="n3")
    data = rdflib_turbo.Graph().add((E.a, E.v, Literal(1)))
    ontology = read(graph, ":doc :says { :a :w 1 } .")
    assert pyshacl_turbo.validate(data, shacl_graph=with_formula, ont_graph=ontology)[0] is True


@GRAPHS
def test_rules_keep_a_clear_error(graph):
    with pytest.raises(NotImplementedError, match="N3 formulas"):
        pyshacl_turbo.shacl_rules(read(graph, DOCUMENTS["a rule"]), shacl_graph=shapes("count"))


RULES = """ex:s a sh:NodeShape ; sh:targetNode ex:a ; sh:rule [ a sh:TripleRule ;
    sh:subject sh:this ; sh:predicate ex:made ; sh:object ex:b ] . """


@GRAPHS
def test_rules_run_for_shapes_and_an_ontology_with_formulas(graph):
    text = (
        PREFIXES.replace("@prefix :", "@prefix ex:") + RULES + "ex:doc ex:says { ex:x ex:y ?z } ."
    )
    rules, ontology = graph().parse(data=text, format="n3"), read(graph, ":o :says {} .")
    data = rdflib.graph.Graph().add((E.a, E.v, Literal(1)))
    for given in ({}, {"ont_graph": ontology}):
        made = pyshacl_turbo.shacl_rules(data, shacl_graph=rules, **given)
        assert (E.a, E.made, E.b) in made


@GRAPHS
def test_an_error_of_the_rules_stays_the_same(graph):
    with pytest.raises(ReportableRuntimeError, match="nonsense"):
        pyshacl_turbo.shacl_rules(graph(), shacl_graph=shapes("count"), inference="nonsense")
    with pytest.raises(ReportableRuntimeError, match="nonsense"):
        pyshacl_turbo.validate(
            read(graph, ":a :v {} ."), shacl_graph=shapes("count"), inference="nonsense"
        )


def _named(dataset):
    result = {}
    for context in dataset.graphs():
        if not isinstance(context, rdflib.graph.QuotedGraph):
            rows = [str(p).rpartition(":")[2] for _, p, _ in context]
            result[str(context.identifier)] = sorted(rows)
    return result


@pytest.mark.parametrize("own_default", [False, True])
def test_a_dataset_of_rdflib_keeps_its_graphs_in_place(own_default):
    data = rdflib.graph.Dataset()
    if own_default:
        data.default_graph = data.graph(E.mine)
    data.default_graph.parse(data=PREFIXES + ":a a :T ; :says { :x :y ?z } .", format="n3")
    data.graph(E.ng).parse(data=PREFIXES + ":b :w ?v .", format="n3")
    before = _named(data)
    rules = PREFIXES.replace("@prefix :", "@prefix ex:") + RULES
    options = {"shacl_graph": rules, "advanced": True, "inplace": True}
    pyshacl_turbo.validate(data, **options)
    after = _named(data)
    default = str(data.default_graph.identifier)
    assert after[default] == sorted([*before[default], "made"])
    assert after[str(E.ng)] == before[str(E.ng)] == ["w"]
    formula = data.default_graph.value(E.a, E.says)
    assert isinstance(formula, rdflib.graph.QuotedGraph) and len(formula) == 1


@pytest.mark.filterwarnings("ignore:ConjunctiveGraph:DeprecationWarning")
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_conjunctive_graph_of_rdflib(inference):
    data = rdflib.graph.ConjunctiveGraph()
    data.parse(data=PREFIXES + ":a a :T ; :says { :x :v 1 } .", format="n3")
    before = {context.identifier for context in data.contexts()}
    options = {"shacl_graph": shapes("count"), "inference": inference}
    assert pyshacl_turbo.validate(data, **options)[0] is False
    assert {context.identifier for context in data.contexts()} == before


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_what_a_function_removes_is_gone_from_a_graph_of_rdflib(inference):
    data = read(rdflib.graph.Graph, ":a :v 1 ; :says { :x :y :z } .")
    text = PREFIXES + ":s a sh:NodeShape ; sh:targetNode :a ; sh:expression [ :f ( sh:this ) ] ."
    functions = pyshacl_turbo.ShapesGraph(rdflib.graph.Graph().parse(data=text, format="turtle"))

    def change(graph, node):
        graph.remove((node, E.v, None))
        graph.add((node, E.new, Literal(2)))
        return Literal(True)

    functions.add_shacl_function(URIRef(E.f), change, (False,))
    options = {"shacl_graph": functions, "advanced": True, "inplace": True}
    pyshacl_turbo.validate(data, inference=inference, **options)
    assert {E.new, E.says} == {p for p in data.predicates(E.a) if p in (E.v, E.new, E.says)}


def test_a_wrapped_graph_and_a_store_of_another_kind():
    data = DataGraph.from_rdflib(read(rdflib.graph.Graph, ":a a :T ; :says {} ."))
    assert pyshacl_turbo.validate(data, shacl_graph=shapes("count"))[0] is False
    ontology = read(rdflib.graph.Graph, ":o :says {} .")
    store = DataGraph(pyoxigraph.Store())
    assert pyshacl_turbo.validate(store, shacl_graph=shapes("count"), ont_graph=ontology)[0]


@pytest.mark.parametrize("run", [pyshacl_turbo.validate, pyshacl_turbo.shacl_rules])
def test_another_object_that_is_no_term_stays_an_error(run):
    data = rdflib.graph.Graph().add((E.a, E.v, rdflib.graph.Graph()))
    with pytest.raises(TypeError, match="Expected an RDFLib IRI, blank node or literal"):
        run(data, shacl_graph=shapes("count"), advanced=True)


def test_a_warning_about_the_shapes_comes_once(caplog):
    text = PREFIXES + ':s a sh:NodeShape ; sh:targetClass :T ; sh:js [ sh:jsFunctionName "f" ] .'
    shape = rdflib.graph.Graph().parse(data=text, format="turtle")
    pyshacl_turbo.validate(
        read(rdflib.graph.Graph, ":a a :T ; :says {} ."), shacl_graph=shape, js=False
    )
    assert len([each for each in caplog.records if "sh:js" in each.getMessage()]) == 1
