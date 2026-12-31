"""Terms that are new in RDF 1.2, where a graph of RDFLib is needed: a clear error."""

import pyoxigraph
import pyshacl_turbo
import pytest
import rdflib_turbo
from rdflib import Literal, URIRef
from rdflib.graph import Graph
from rdflib.plugins.sparql import CUSTOM_EVALS

PREFIXES = "@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> . "
# Without its direction, the first literal is equal to the second one.
TERMS = {
    "a triple term": "<<( ex:b ex:c ex:d )>>",
    "a literal with a base direction": '"x"@en--ltr, "x"@en',
}
CALL = "; sh:expression [ ex:f ( sh:this ) ] ; sh:rule [ a sh:TripleRule ; sh:subject sh:this ; "
CALL += "sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ]"


def _shapes(call):
    text = f"{PREFIXES} ex:S a sh:NodeShape ; sh:targetNode ex:a {call} ; sh:property "
    text += "[ sh:path ex:p ; sh:maxCount 1 ] ."
    shapes = pyshacl_turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    if call:
        shapes.add_shacl_function(URIRef("http://e/f"), lambda _, node: Literal(True), (False,))
    return shapes


def _data(kind, term):
    text = f"{PREFIXES} ex:a ex:p {TERMS[term]} ."
    if kind == "store":
        store = pyoxigraph.Store()
        store.load(text.encode(), format=pyoxigraph.RdfFormat.TURTLE)
        return store
    return text if kind == "text" else kind().parse(data=text, format="turtle")


KINDS = [rdflib_turbo.Graph, rdflib_turbo.Dataset, "store", "text"]


@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("run", [pyshacl_turbo.validate, pyshacl_turbo.shacl_rules])
@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS)
def test_a_function_cannot_get_them(kind, term, run, inference):
    error, text = pyshacl_turbo.ReportableRuntimeError, f"no term for {term}"
    if kind == "store":
        # The engine reads a store itself, and says it in its own words.
        error, text = NotImplementedError, "cannot carry RDF 1.2"
    with pytest.raises(error, match=text):
        run(_data(kind, term), shacl_graph=_shapes(CALL), advanced=True, inference=inference)


FORMULA = "<http://e/x> <http://e/q> { <http://e/a> <http://e/b> <http://e/c> } ."


def _evaluate(context, part):
    raise NotImplementedError


@pytest.mark.parametrize("case", ["formula", "own evaluator"])
@pytest.mark.parametrize("term", [*TERMS, None])
@pytest.mark.parametrize("kind", KINDS[:2])
def test_a_function_cannot_get_them_if_rdflib_answers_the_queries(kind, term, case, monkeypatch):
    # rdflib-turbo leaves queries to RDFLib then, which does not know isTRIPLE().
    if case == "own evaluator":
        monkeypatch.setitem(CUSTOM_EVALS, "own", _evaluate)
    data = _data(kind, term) if term else kind()
    data.parse(data="<http://e/a> <http://e/p> 1 .", format="turtle")
    if case == "formula":
        data.parse(data=FORMULA, format="n3")

    def run():
        return pyshacl_turbo.validate(data, shacl_graph=_shapes(CALL), advanced=True)[0]

    if term is None:
        assert run() is True
    else:
        with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
            run()


@pytest.mark.parametrize("default_union", [False, True])
@pytest.mark.parametrize("given", ["other graph", "same store", "graph itself", "dataset"])
@pytest.mark.parametrize("run", [pyshacl_turbo.validate, pyshacl_turbo.shacl_rules])
@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("place", ["http://e/g", None])
def test_only_the_graph_that_is_given_counts(place, term, run, given, default_union):
    dataset = rdflib_turbo.Dataset(default_union=default_union)
    where = dataset.graph(URIRef(place)) if place else dataset.default_graph
    where.parse(data=f"{PREFIXES} ex:a ex:p {TERMS[term]} .", format="turtle")
    other = dataset.graph(URIRef("http://e/other"))
    other.parse(data=f"{PREFIXES} ex:a ex:p 1 .", format="turtle")
    data = {
        "other graph": other,
        "same store": rdflib_turbo.Graph(dataset.store, other.identifier),
        "graph itself": where,
        "dataset": dataset,
    }[given]

    def call():
        return run(data, shacl_graph=_shapes(CALL), advanced=True)

    if given in ("other graph", "same store"):
        result = call()
        assert result[0] is True if run is pyshacl_turbo.validate else len(result) == 2
    else:
        with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
            call()


@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS[:2])
def test_without_a_function_they_are_used(kind, term):
    conforms, _, _ = pyshacl_turbo.validate(_data(kind, term), shacl_graph=_shapes(""))
    assert conforms is (term == "a triple term")
