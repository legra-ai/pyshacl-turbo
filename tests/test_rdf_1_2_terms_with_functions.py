"""Terms that are new in RDF 1.2: an error only where a graph of RDFLib is needed."""

import importlib.util
import itertools
import threading
from concurrent.futures import ThreadPoolExecutor

import pyoxigraph
import pyshacl_turbo
import pyshacl_turbo._callbacks
import pytest
import rdflib_turbo
from pyshacl_turbo import term_input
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
    with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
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


RULE = "sh:rule [ a sh:TripleRule ; sh:subject sh:this ; sh:predicate ex:made ; "
QUERY = 'sh:prefixes [ sh:declare [ sh:prefix "ex" ; sh:namespace "http://e/" ] ] ; '
LIBRARY = 'sh:jsLibrary [ sh:jsLibraryURL "file:./tests/fixtures/js/rules.js" ]'
PLACES = {
    "sh:expression": "sh:expression [ ex:f ( sh:this ) ]",
    "object of a rule": RULE + "sh:object [ ex:f ( sh:this ) ] ]",
    "condition of a rule": RULE
    + "sh:object 1 ; sh:condition [ sh:expression [ ex:f ( sh:this ) ] ] ]",
    "target": "sh:target [ a ex:Picked ] ; sh:nodeKind sh:IRI",
    "JavaScript": f"sh:js [ sh:jsFunctionName 'markLabelled' ; {LIBRARY} ]",
    "function in JavaScript": "sh:expression [ ex:j ( sh:this ) ]",
    "function in JavaScript in a query": f"sh:sparql [ {QUERY} sh:select "
    "'SELECT $this ?value { BIND(COALESCE(ex:j($this), 1) AS ?value) }' ]",
    "rule in JavaScript": f"sh:rule [ a sh:JSRule ; sh:jsFunctionName 'markLabelled' ; {LIBRARY} ]",
}


class _Picked:
    """A target type in Python."""

    @classmethod
    def check_params(cls, target_declaration):
        return {}

    def bind(self, shape, target_declaration):
        return self

    def find_targets(self, data):
        return {URIRef("http://e/a")} if len(data) else set()


def _calling(place, function=lambda _, node: Literal(True)):
    """Shapes that make a statement first and call something in Python or JavaScript then."""
    text = f"""{PREFIXES} @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
        ex:R a sh:NodeShape ; sh:targetNode ex:a ; sh:order -1 ; {RULE} sh:object ex:first ] .
        ex:j a sh:JSFunction ; sh:parameter [ sh:path ex:this ] ; sh:returnType xsd:boolean ;
          sh:jsFunctionName 'markLabelled' ; {LIBRARY} .
        ex:S a sh:NodeShape ; sh:targetNode ex:a ; {PLACES[place]} ."""
    text = text.replace('"http://e/"', '"http://e/"^^xsd:anyURI')
    shapes = pyshacl_turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    shapes.add_shacl_function(URIRef("http://e/f"), function, (False,))
    shapes.add_shacl_target_type(URIRef("http://e/Picked"), _Picked())
    return shapes


def _options(place):
    if "JavaScript" not in place:
        return {"advanced": True}
    if importlib.util.find_spec("pyduktape2") is None:
        pytest.skip("pyduktape2 has no wheel for this version of Python")
    return {"advanced": True, "js": True}


def _runs(place):
    rules = "rule" in place
    return [pyshacl_turbo.validate] + [pyshacl_turbo.shacl_rules] * rules


def _text_of(data):
    if isinstance(data, pyoxigraph.Store):
        return sorted(map(str, data))
    rows = data.quads() if data.context_aware else data
    return sorted(" ".join(term.n3() for term in row[:3]) for row in rows)


@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS[:3])
@pytest.mark.parametrize("place", PLACES)
def test_the_error_reaches_the_caller_and_the_data_stays(place, kind, term):
    for run in _runs(place):
        data = _data(kind, term)
        before = _text_of(data)
        error, text = pyshacl_turbo.ReportableRuntimeError, f"no term for {term}"
        if place.endswith("in a query"):
            # The engine does not say there what went wrong in the call.
            error, text = RuntimeError, "SHACL extension callback failed"
        with pytest.raises(error, match=text):
            run(data, shacl_graph=_calling(place), inplace=True, **_options(place))
        assert _text_of(data) == before


def test_the_error_comes_in_each_thread():
    everything = list(itertools.product(TERMS, KINDS[:3], [p for p in PLACES if "Java" not in p]))
    barrier = threading.Barrier(8)

    def run(number):
        barrier.wait(60)
        for term, kind, place in everything[number::8]:
            with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
                pyshacl_turbo.validate(
                    _data(kind, term), shacl_graph=_calling(place), advanced=True
                )
        return True

    with ThreadPoolExecutor(8) as pool:
        assert all(pool.map(run, range(8)))


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("kind", [Graph, *KINDS[:3]])
def test_the_data_stays_if_a_rule_makes_such_a_term_later(kind, ontology):
    """The first call can have the data. Its change is not in the caller's data after the error."""
    text = f'''{PREFIXES} ex:S a sh:NodeShape ; sh:targetNode ex:a ;
        {PLACES["object of a rule"].replace("a sh:TripleRule", "a sh:TripleRule ; sh:order 1")} ;
        sh:rule [ a sh:SPARQLRule ; sh:order 2 ; sh:construct """CONSTRUCT {{ $this <http://e/n>
          <<( <http://e/b> <http://e/c> <http://e/d> )>> }} WHERE {{ }}""" ] ;
        {PLACES["sh:expression"]} .'''
    shapes = pyshacl_turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    calls = []

    def function(data, node):
        calls.append(len(data))
        data.add((node, URIRef("http://e/new"), node))
        return Literal(True)

    shapes.add_shacl_function(URIRef("http://e/f"), function, (False,))
    facts = PREFIXES + "ex:a ex:p 1 ."
    if kind == "store":
        data = pyoxigraph.Store()
        data.load(facts.encode(), format=pyoxigraph.RdfFormat.TURTLE)
    else:
        data = kind().parse(data=facts, format="turtle")
    before = _text_of(data)
    options = {"inplace": True, "advanced": True}
    if ontology:
        said = PREFIXES + "ex:p ex:said ex:here ."
        options["ont_graph"] = Graph().parse(data=said, format="turtle")
    with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match="no term for a triple term"):
        pyshacl_turbo.validate(data, shacl_graph=shapes, **options)
    assert calls
    after = [row for row in _text_of(data) if "said" not in row]
    assert after == before


UNUSED = {
    "only registered": "",
    "deactivated shape": "ex:D a sh:NodeShape ; sh:deactivated true ; sh:targetNode ex:a ; {0} .",
    "deactivated property shape": "ex:S sh:property [ sh:path ex:p ; sh:deactivated true ; {0} ] .",
    "deactivated rule": "ex:S sh:rule [ a sh:TripleRule ; sh:deactivated true ; "
    "sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] .",
    "no target": "ex:D a sh:NodeShape ; {0} .",
    "target that is not there": "ex:D a sh:NodeShape ; sh:targetClass ex:Nothing ; {0} .",
    "function in SPARQL": "ex:g a sh:SPARQLFunction ; sh:parameter [ sh:path ex:n ] ; "
    "sh:ask 'ASK { FILTER(isIRI($n)) }' . ex:S sh:expression [ ex:g ( sh:this ) ] .",
}


@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS[:3])
@pytest.mark.parametrize("case", UNUSED)
def test_without_a_call_there_is_an_answer(case, kind, term, inference):
    if kind == "store" and inference == "rdfs":
        pytest.skip("inference makes a graph of RDFLib of a store")
    text = f"""{PREFIXES} ex:S a sh:NodeShape ; sh:targetNode ex:a ;
        sh:property [ sh:path ex:p ; sh:maxCount {0 if term == "a triple term" else 1} ] .
        """ + UNUSED[case].replace("{0}", PLACES["sh:expression"])
    shapes = pyshacl_turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    shapes.add_shacl_function(URIRef("http://e/f"), lambda _, node: Literal(False), (False,))
    data = _data(kind, term)
    if inference == "rdfs" and "target" in case:
        # Whether there is a focus node is known only after inference.
        with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
            pyshacl_turbo.validate(data, shacl_graph=shapes, advanced=True, inference=inference)
        return
    # Without the direction, there would be one value instead of two.
    assert (
        pyshacl_turbo.validate(data, shacl_graph=shapes, advanced=True, inference=inference)[0]
        is False
    )


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS[:2])
def test_rules_keep_the_terms_and_the_blank_nodes(kind, term, inplace):
    data = _data(kind, term)
    data.parse(data=PREFIXES + "ex:a ex:part [ ex:q 1 ] .", format="turtle")
    (part,) = data.objects(None, URIRef("http://e/part"))
    before = _text_of(data)
    text = f"""{PREFIXES} ex:S a sh:NodeShape ; sh:targetObjectsOf ex:part ;
        {RULE} sh:object sh:this ] ; sh:nodeKind sh:IRI ."""
    shapes = pyshacl_turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
    shapes.add_shacl_function(URIRef("http://e/f"), lambda _, node: Literal(True), (False,))
    result = pyshacl_turbo.shacl_rules(data, shacl_graph=shapes, inplace=inplace)
    made = sorted([*before, f"{part.n3()} <http://e/made> {part.n3()}"])
    assert _text_of(getattr(result, "impl", result)) == made
    assert _text_of(data) == (made if inplace else before)
    data = _data(kind, term)
    data.parse(data=PREFIXES + "ex:a ex:part [ ex:q 1 ] .", format="turtle")
    (part,) = data.objects(None, URIRef("http://e/part"))
    before = _text_of(data)
    conforms, report, _ = pyshacl_turbo.validate(
        data, shacl_graph=shapes, advanced=True, inplace=inplace
    )
    assert not conforms
    assert list(report.objects(None, URIRef("http://www.w3.org/ns/shacl#focusNode"))) == [part]
    made = sorted([*before, f"{part.n3()} <http://e/made> {part.n3()}"])
    assert _text_of(data) == (made if inplace else before)


P = URIRef("http://e/p")
LIMIT = PREFIXES + "ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:property "
LIMIT += "[ sh:path ex:p ; sh:maxCount {} ] ."
MANY = PREFIXES + "ex:a ex:p 1 ."
LISTS = {
    "one graph": lambda data: [data],
    "a tuple": lambda data: (data,),
    "twice": lambda data: [data, data],
    "graph of RDFLib before": lambda data: [Graph().parse(data=MANY, format="turtle"), data],
    "graph of RDFLib after": lambda data: [data, Graph().parse(data=MANY, format="turtle")],
    "graph of rdflib-turbo too": lambda data: [
        rdflib_turbo.Graph().parse(data=MANY, format="turtle"),
        data,
    ],
}


@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("term", TERMS)
@pytest.mark.parametrize("kind", KINDS[:2])
@pytest.mark.parametrize("given", LISTS)
def test_a_list_of_graphs_keeps_them(given, kind, term, inference):
    data = LISTS[given](_data(kind, term))
    expected = len({term.n3() for graph in data for term in graph.objects(None, P)})
    for limit, conforms in ((expected, True), (expected - 1, False)):
        shapes = Graph().parse(data=LIMIT.format(limit), format="turtle")
        assert pyshacl_turbo.validate(data, shacl_graph=shapes, inference=inference)[0] is conforms
    with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=f"no term for {term}"):
        pyshacl_turbo.validate(data, shacl_graph=_shapes(CALL), advanced=True)


@pytest.mark.parametrize("term", TERMS)
def test_a_generator_and_a_list_of_shapes_are_errors(term):
    """As in 0.10.56 and with all terms: never an answer about less than what was given."""
    data = _data(rdflib_turbo.Graph, term)
    shapes = Graph().parse(data=LIMIT.format(0), format="turtle")
    for given, options in (
        ((graph for graph in [data]), {"shacl_graph": shapes}),
        (data, {"shacl_graph": [shapes, data]}),
        (data, {"shacl_graph": shapes, "ont_graph": [data]}),
    ):
        with pytest.raises(TypeError, match="Expected an RDF graph"):
            pyshacl_turbo.validate(given, **options)


@pytest.mark.parametrize("term", [*TERMS, None])
@pytest.mark.parametrize("shapes", [_shapes(""), _shapes(CALL)], ids=["no call", "call"])
def test_each_graph_is_searched_once(shapes, term, monkeypatch):
    """The search reads the whole graph if it has no such term."""
    searched = []

    def search(graph, original=term_input.new_term):
        if isinstance(getattr(graph, "impl", graph), rdflib_turbo.Graph):
            searched.append(graph)
        return original(graph)

    for module in (pyshacl_turbo, pyshacl_turbo.rdf, pyshacl_turbo._callbacks):
        monkeypatch.setattr(module, "new_term", search)
    runs = [
        (run, inplace, inference, 1)
        for run in (pyshacl_turbo.validate, pyshacl_turbo.shacl_rules)
        for inplace in (False, True)
        for inference in ("none", "rdfs")
    ]
    runs += [(pyshacl_turbo.validate, False, inference, 2) for inference in ("none", "rdfs")]
    for run, inplace, inference, count in runs:
        given = [rdflib_turbo.Graph() for _ in range(count)]
        for graph in given:
            text = f"{PREFIXES} ex:a ex:p {TERMS[term] if term else 1} ."
            graph.parse(data=text, format="turtle")
        searched.clear()
        try:
            data = given if count > 1 else given[0]
            options = {"inplace": inplace, "inference": inference, "advanced": True}
            run(data, shacl_graph=shapes, **options)
        except pyshacl_turbo.ReportableRuntimeError:
            assert term
        # A new graph with such terms is searched too, but only up to the first one.
        times = [sum(each is graph for each in searched) for graph in given]
        assert max(times) <= 1, (run, inplace, inference)
        assert len(searched) <= count + bool(term)
