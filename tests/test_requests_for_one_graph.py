"""What a function in Python gets if it asks for one graph: pySHACL's answer or an error."""

import warnings
from contextlib import suppress
from functools import partial

import pyshacl
import pyshacl_turbo as turbo
import pytest
from pyshacl.shapes_graph import ShapesGraph
from rdflib import BNode, ConjunctiveGraph, Dataset, Graph, Literal, Namespace, URIRef
from rdflib.plugins.sparql import prepareUpdate

pytestmark = [
    pytest.mark.needs_original(reason="compares with pySHACL itself"),
    # RDFLib's own warning about ConjunctiveGraph and default_context.
    pytest.mark.filterwarnings("ignore::DeprecationWarning"),
]

EX = Namespace("http://e/")
DEFAULT = URIRef("urn:x-rdflib:default")
SHAPES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
  ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:expression [ ex:f ( sh:this ) ] ."""
RULE = """ex:S sh:rule [ a sh:TripleRule ; sh:order -1 ;
  sh:subject sh:this ; sh:predicate ex:p ; sh:object 9 ] ."""
ONTOLOGY = "<http://e/C> a <http://www.w3.org/2002/07/owl#Class> ."
VALUES = "SELECT ?v %s { ?s <http://e/p> ?v }"
FILLS = ["default", "empty", "filled", "named only"]


def _values(graph):
    return sorted(value.toPython() for value in graph.objects(None, EX.p))


def _rows(result):
    return sorted(row[0].toPython() for row in result)


def _all(graphs):
    # pySHACL lists a graph that is no dataset twice, and RDFLib a default graph without use.
    return sorted({tuple(_values(graph)) for graph in graphs} - {()})


def _updated(data, update):
    data.impl.update(update)
    return _values(data)


# With the name of a graph.
NAMED = {
    "graph": lambda data, name: _values(data.graph(name)),
    "get_context": lambda data, name: _values(data.get_context(name)),
    "quads": lambda data, name: _rows((q[2],) for q in data.quads((None, EX.p, None, name))),
    "FROM": lambda data, name: _rows(data.query(VALUES % f"FROM <{name}>")),
    "FROM NAMED": lambda data, name: _rows(data.query(VALUES % f"FROM NAMED <{name}>")),
    "GRAPH": lambda data, name: _rows(
        data.query(f"SELECT ?v {{ GRAPH <{name}> {{ ?s <http://e/p> ?v }} }}")
    ),
    "WITH": lambda data, name: _updated(
        data, f"WITH <{name}> INSERT {{ <http://e/z> <http://e/p> 8 }} WHERE {{ ?s ?p ?o }}"
    ),
    "CLEAR GRAPH": lambda data, name: _updated(data, f"CLEAR GRAPH <{name}>"),
    "INSERT DATA": lambda data, name: _updated(
        data, f"INSERT DATA {{ GRAPH <{name}> {{ <http://e/z> <http://e/p> 8 }} }}"
    ),
}
# Without one.
OTHER = {
    "a new graph": lambda data: _values(data.graph()),
    "GRAPH ?g": lambda data: _rows(data.query("SELECT ?v { GRAPH ?g { ?s <http://e/p> ?v } }")),
    "graphs": lambda data: _all(data.graphs()),
    "contexts": lambda data: _all(data.contexts()),
    "default_graph": lambda data: _values(data.default_graph),
}
REQUESTS = {
    **{
        (kind, name): lambda data, ask=ask, name=name: ask(data, name)
        for kind, ask in NAMED.items()
        for name in (EX.ng, EX.none, DEFAULT)
    },
    **{(kind, None): ask for kind, ask in OTHER.items()},
}
# What asks for the default graph by its own name, or lists the graphs.
OWN = [(kind, DEFAULT) for kind in ("graph", "get_context", "quads", "FROM")]
OWN += [("default_graph", None)]
LISTS = [("graphs", None), ("contexts", None)]


def _dataset(fill, data=None):
    data = Dataset() if data is None else data
    default = data.default_context if type(data) is ConjunctiveGraph else data
    if fill != "named only":
        default.add((EX.a, EX.p, Literal(5)))
    if fill == "empty" and isinstance(data, Dataset):
        data.graph(EX.ng)
    if fill in ("filled", "named only"):
        data.get_context(EX.ng).add((EX.b, EX.p, Literal(6)))
    return data


def _text(fill):
    default = "" if fill == "named only" else "ex:a ex:p 5 ."
    named = "ex:b ex:p 6 ." if fill in ("filled", "named only") else ""
    graph = "" if fill == "default" else f"ex:ng {{ {named} }}"
    return f"@prefix ex: <http://e/> . {{ {default} }} {graph}"


def _outcome(module, data, request, *, shapes=SHAPES, **options):
    """What a function gets, or the text of its error."""
    seen = []

    def function(graph, node):
        try:
            seen.append(REQUESTS[request](graph))
        except Exception as error:  # noqa: BLE001 - each error is compared
            seen.append(f"{type(error).__name__}: {error}")
        return Literal(True)

    def add(graph):
        graph.add_shacl_function("http://e/f", function, (False,))
        return graph

    if isinstance(data, (str, list)):
        options["data_graph_format"] = "trig"
    graph = Graph().parse(data=shapes, format="turtle")
    with warnings.catch_warnings(), pytest.MonkeyPatch.context() as patch:
        warnings.simplefilter("ignore")
        if module is turbo:
            graph = add(turbo.ShapesGraph(graph))
        else:
            # pySHACL takes no ShapesGraph.
            patch.setattr(
                "pyshacl.validator.ShapesGraph", lambda *a, **k: add(ShapesGraph(*a, **k))
            )
        # What a function reads after inference can be refused for another reason.
        with suppress(NotImplementedError):
            module.validate(data, shacl_graph=graph, advanced=True, **options)
    return seen[0]


def _refused(answer):
    return isinstance(answer, str) and answer.startswith(
        ("ReportableRuntimeError: A function in Python asked", "Exception: You performed a query")
    )


def _check(make, fill, request, answers, **options):
    ours = _outcome(turbo, make(fill), request, **options)
    if answers:
        assert ours == _outcome(pyshacl, make(fill), request, **options)
    else:
        assert _refused(ours), ours


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("union", [False, True])
def test_only_the_default_graph_of_a_dataset_has_an_answer(union, inplace, fill, request_):
    def make(fill):
        return _dataset(fill, Dataset(default_union=union))

    answers = (request_ in OWN and fill in ("default", "empty")) or (
        request_ in LISTS and fill == "default"
    )
    _check(make, fill, request_, answers, inplace=inplace)


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("several", [False, True])
def test_a_document_is_a_dataset(several, fill, request_):
    def make(fill):
        return [_text(fill), _text("default")] if several else _text(fill)

    # RDFLib keeps no graph that is empty in a text.
    alone = fill in ("default", "empty")
    _check(make, fill, request_, alone and request_ in [*OWN, *LISTS])


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_conjunctive_graph_is_one_graph(inference, fill, request_):
    def make(fill):
        return _dataset(fill, ConjunctiveGraph())

    _check(make, fill, request_, True, inference=inference)


@pytest.mark.parametrize("request_", REQUESTS, ids=str)
@pytest.mark.parametrize("fill", FILLS)
def test_a_conjunctive_graph_that_is_changed_itself_keeps_its_graphs(fill, request_):
    def make(fill):
        return _dataset(fill, ConjunctiveGraph())

    answers = request_[0] in ("graph", "get_context", "a new graph", "default_graph")
    if request_ in LISTS:
        # This class keeps no empty graph.
        answers = fill in ("default", "empty")
    _check(make, fill, request_, answers, inplace=True)


@pytest.mark.parametrize("request_", [*OWN, *LISTS], ids=str)
@pytest.mark.parametrize("make", [_dataset, _text, lambda fill: [_text(fill)] * 2])
@pytest.mark.parametrize("options", [{"inference": "rdfs"}, {"ont_graph": True}], ids=str)
def test_what_is_in_a_graph_of_its_own_in_pyshacl_is_not_the_default_graph(options, make, request_):
    if "ont_graph" in options:
        options = {"ont_graph": Graph().parse(data=ONTOLOGY, format="turtle")}
    _check(make, "default", request_, False, **options)


@pytest.mark.parametrize("request_", [*OWN, *LISTS], ids=str)
def test_what_a_rule_adds_is_in_the_default_graph(request_):
    seen = _outcome(turbo, _dataset("default"), request_, shapes=SHAPES + RULE)
    assert seen == _outcome(pyshacl, _dataset("default"), request_, shapes=SHAPES + RULE)
    assert "9" in str(seen)


@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
@pytest.mark.parametrize("copied", [False, True])
def test_an_update_without_a_graph_reads_all_graphs(copied, inference, fill, monkeypatch):
    def update(data):
        data = data.clone() if copied else data
        data.update(
            "INSERT { <http://e/z> <http://e/p> ?w } WHERE { ?s <http://e/p> ?v BIND(?v + 10 AS ?w) }"
        )
        return _values(data)

    monkeypatch.setitem(REQUESTS, "update", update)
    _check(_dataset, fill, "update", True, inference=inference)


WHERE = "{ ?s ex:p ?v }"
ADDED = f"INSERT {{ ex:z ex:p 8 }} WHERE {WHERE}"
# In pySHACL these are for all graphs of a dataset: it is read as one graph.
FOR_ALL = [
    f"DELETE WHERE {WHERE}",
    "DELETE DATA { ex:a ex:p 5 }",
    "DELETE DATA { ex:b ex:p 6 }",
    "DELETE DATA { ex:a ex:p 5 . ex:b ex:p 6 }",
    "CLEAR DEFAULT",
    "CLEAR SILENT DEFAULT",
    "CLEAR ALL",
    "clear silent all",
    "DROP ALL",
    "DROP SILENT ALL",
    ADDED,
    f"{ADDED} ; DELETE WHERE {WHERE}",
    f"{ADDED} ; DELETE DATA {{ ex:b ex:p 6 }}",
    f"{ADDED} ; CLEAR ALL ; {ADDED}",
    f"DROP ALL ; {ADDED}",
]
# And these for the default graph.
CHANGED = f"DELETE {WHERE} INSERT {{ ?s ex:p 7 }} WHERE {WHERE}"
FOR_THE_DEFAULT_GRAPH = {
    CHANGED: [7],
    f"DELETE {WHERE} WHERE {WHERE}": [],
    f"{ADDED} ; {CHANGED}": [7, 7],
    f"DELETE DATA {{ ex:b ex:p 6 }} ; {CHANGED}": [7],
    f"CLEAR ALL ; {CHANGED}": [],
    # RDFLib leaves everything, which is not what SPARQL says.
    "DROP DEFAULT": [],
    f"{ADDED} ; DROP DEFAULT": [],
}
FIRST = "INSERT { ex:z ex:p 8 } WHERE { ?s ?p ?o } ; "
NAMING = [
    "CLEAR NAMED",
    "CLEAR SILENT NAMED",
    "CLEAR GRAPH ex:ng",
    "CLEAR SILENT GRAPH ex:ng",
    "DROP NAMED",
    "DROP GRAPH ex:ng",
    "CREATE GRAPH ex:new",
    "CREATE SILENT GRAPH ex:new",
    "ADD ex:ng TO DEFAULT",
    "MOVE DEFAULT TO ex:ng",
    "COPY SILENT ex:ng TO DEFAULT",
    "LOAD <http://e/none> INTO GRAPH ex:ng",
    "INSERT DATA { GRAPH ex:ng { ex:z ex:p 8 } }",
    "DELETE DATA { GRAPH ex:ng { ex:b ex:p 6 } }",
    "DELETE WHERE { GRAPH ex:ng { ?s ex:p ?v } }",
    f"INSERT {{ GRAPH ex:ng {WHERE} }} WHERE {WHERE}",
    f"DELETE {{ GRAPH ex:ng {WHERE} }} WHERE {WHERE}",
    "INSERT { ?s ex:p 8 } WHERE { GRAPH ?g { ?s ex:p ?v } }",
    "INSERT { ?s ex:p 8 } WHERE { ?s ex:p ?v FILTER EXISTS { GRAPH ex:ng { ?s ?p ?o } } }",
    f"WITH ex:ng DELETE {WHERE} WHERE {WHERE}",
    f"INSERT {{ ?s ex:p 8 }} USING ex:ng WHERE {WHERE}",
]
KINDS = {
    "dataset": _dataset,
    "union": lambda fill: _dataset(fill, Dataset(default_union=True)),
    "text": _text,
    "conjunctive": lambda fill: _dataset(fill, ConjunctiveGraph()),
}

SITUATIONS = [
    (kind, inplace)
    for kind in KINDS
    for inplace in (False, True)
    if not (kind == "text" and inplace)
]


def _after(module, make, text, how, **options):
    """What a function has after an update, and what the error is."""

    def ask(data):
        data = data.clone() if how == "clone" else data
        run = {
            "data": data.update,
            "impl": data.impl.update,
            "own": lambda given: data.update(given, use_store_provided=False),
            "prepared": lambda given: data.update(prepareUpdate(given)),
            "clone": data.update,
        }[how]
        try:
            run(f"PREFIX ex: <http://e/> {text}")
        except Exception as error:  # noqa: BLE001 - each error is compared
            return _values(data), f"{type(error).__name__}: {error}"
        return _values(data), None

    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(REQUESTS, "update", ask)
        return _outcome(module, make(), "update", **options)


def _before(fill):
    return {"filled": [5, 6], "named only": [6]}.get(fill, [5])


@pytest.mark.parametrize("text", FOR_ALL)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize(("kind", "inplace"), SITUATIONS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_an_update_for_all_graphs_is_as_in_pyshacl(inference, kind, inplace, fill, text):
    options = {"inference": inference, "inplace": inplace}
    make = partial(KINDS[kind], fill)
    expected = _after(pyshacl, make, text, "impl", **options)
    flat = kind == "conjunctive" and not inplace
    # RDFLib has no CLEAR ALL for a graph that is no dataset.
    assert flat or expected[1] is None
    for how in ("impl",) if flat else ("data", "impl", "own", "prepared", "clone"):
        assert _after(turbo, make, text, how, **options) == expected


@pytest.mark.parametrize("ontology", [False, True])
@pytest.mark.parametrize("text", FOR_THE_DEFAULT_GRAPH)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize(
    ("kind", "inplace"), [each for each in SITUATIONS if each[0] != "conjunctive" or each[1]]
)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_an_update_for_the_default_graph_runs_if_no_other_has_statements(
    inference, kind, inplace, fill, text, ontology
):
    options = {"inference": inference, "inplace": inplace}
    if ontology:
        options["ont_graph"] = Graph().parse(data=ONTOLOGY, format="turtle")
    make = partial(KINDS[kind], fill)
    alone = inference == "none" and not ontology and fill in ("default", "empty")
    for how in ("data", "impl", "own", "prepared", "clone"):
        values, error = _after(turbo, make, text, how, **options)
        if alone:
            assert (values, error) == (FOR_THE_DEFAULT_GRAPH[text], None)
            if "DROP DEFAULT" not in text:
                assert values == _after(pyshacl, make, text, "impl", **options)[0]
        else:
            # Nothing has run, also not an operation before the one that is an error.
            assert values == _before(fill)
            assert error.startswith("ReportableRuntimeError: A function in Python asked")


@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_insert_data_and_a_deletion(inference, kind, fill):
    """RDFLib stops at INSERT DATA in a dataset."""
    options = {"inference": inference, "inplace": kind == "conjunctive"}
    make = partial(KINDS[kind], fill)
    before = [value for value in _before(fill) if value != 5]
    for text, left in (
        ("INSERT DATA { ex:z ex:p 8 } ; DELETE DATA { ex:a ex:p 5 }", [*before, 8]),
        ("CLEAR ALL ; INSERT DATA { ex:z ex:p 8 }", [8]),
    ):
        for how in ("data", "impl"):
            assert _after(turbo, make, text, how, **options) == (left, None)


def test_pyshacl_can_lose_a_deletion_in_a_conjunctive_graph():
    """A difference on purpose: `data.update()` leaves the statement, `data.impl.update()` does not."""
    make = partial(KINDS["conjunctive"], "default")
    for module, how, left in (
        (pyshacl, "data", [5, 7]),
        (pyshacl, "impl", [7]),
        (turbo, "data", [7]),
        (turbo, "impl", [7]),
    ):
        text = CHANGED.replace("?s ex:p 7", "ex:z ex:p 7")
        assert _after(module, make, text, how, inplace=True) == (left, None)


@pytest.mark.parametrize("text", NAMING)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("kind", KINDS)
def test_an_update_that_names_a_graph_is_an_error_before_it_runs(kind, fill, text):
    options = {"inplace": True} if kind == "conjunctive" else {}
    for how in ("data", "impl", "own", "prepared"):
        make = partial(KINDS[kind], fill)
        values, error = _after(turbo, make, FIRST + text, how, **options)
        assert values == _before(fill)
        assert "an update that names a graph" in error


@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("call", [False, True])
def test_clear_all_with_functions_in_the_shapes(call, kind):
    function = """ex:twice a sh:SPARQLFunction ; sh:parameter [ sh:path ex:x ] ;
      sh:select "SELECT (2 * $x AS ?y) {}" ."""
    text = "INSERT { ex:z ex:p ?w } WHERE { ?s ex:p ?v BIND(ex:twice(?v) AS ?w) } ; CLEAR ALL"
    text = text if call else "DROP ALL ; INSERT DATA { ex:z ex:p 8 }"
    options = {"inplace": True} if kind == "conjunctive" else {}
    make = partial(KINDS[kind], "default")
    for how in ("data", "impl"):
        found = _after(turbo, make, text, how, shapes=SHAPES + function, **options)
        assert found == ([] if call else [8], None)


def test_an_option_that_rdflib_does_not_know():
    values, error = _outcome_of_option("CLEAR ALL")
    assert values == [5]
    assert error == "TypeError"


def _outcome_of_option(text):
    def ask(data):
        with pytest.raises(TypeError) as caught:
            data.update(text, unknown=1)
        return _values(data), caught.type.__name__

    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(REQUESTS, "update", ask)
        return _outcome(turbo, _dataset("default"), "update")


def _less(data, *values):
    other = Graph()
    for subject, value in values:
        other.add((subject, EX.p, Literal(value)))
    data -= other


REMOVING = {
    "remove a pattern": lambda data: data.remove((None, EX.p, None)),
    "remove from the default graph": lambda data: data.remove((EX.a, EX.p, Literal(5))),
    "remove from a named graph": lambda data: data.remove((EX.b, EX.p, Literal(6))),
    "remove all": lambda data: data.remove((None, None, None)),
    "-=": lambda data: _less(data, (EX.a, 5), (EX.b, 6)),
    "-= of a named graph": lambda data: _less(data, (EX.b, 6)),
    "set": lambda data: data.set((EX.a, EX.p, Literal(9))),
    "set in a named graph": lambda data: data.set((EX.b, EX.p, Literal(9))),
}


def _left(module, make, remove, how, **options):
    """What a function has after it has removed something, and the kind of its error."""

    def ask(data):
        target = {"data": data, "impl": data.impl, "clone": data}[how]
        target = data.clone() if how == "clone" else target
        try:
            remove(target)
        except Exception as error:  # noqa: BLE001 - each error is compared
            return _values(target), type(error).__name__
        return _values(target), None

    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(REQUESTS, "remove", ask)
        return _outcome(module, make(), "remove", **options)


@pytest.mark.parametrize("removing", REMOVING)
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize(("kind", "inplace"), SITUATIONS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_what_is_removed_without_a_graph_is_removed_from_all(
    inference, kind, inplace, fill, removing
):
    options = {"inference": inference, "inplace": inplace}
    make = partial(KINDS[kind], fill)
    for how in ("data", "impl", "clone"):
        given = (make, REMOVING[removing], how)
        assert _left(turbo, *given, **options) == _left(pyshacl, *given, **options)


@pytest.mark.parametrize("name", [EX.ng, DEFAULT])
@pytest.mark.parametrize("remove", ["remove_graph", "remove_context"])
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize(("kind", "inplace"), SITUATIONS)
@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_graph_is_never_removed_with_the_statements_of_others(
    inference, kind, inplace, fill, remove, name
):
    def run(data):
        graph = name if remove == "remove_graph" else data.get_context(name)
        getattr(data, remove)(graph)

    options = {"inference": inference, "inplace": inplace}
    make = partial(KINDS[kind], fill)
    for how in ("data", "clone"):
        left = _left(turbo, make, run, how, **options)
        if left[1] == "ReportableRuntimeError":
            assert left[0] == _before(fill)
        else:
            assert left == _left(pyshacl, make, run, how, **options)


@pytest.mark.parametrize("remove", ["remove_graph", "remove_context"])
@pytest.mark.parametrize("fill", FILLS)
@pytest.mark.parametrize("kind", KINDS)
def test_the_graph_with_all_statements_is_not_removed_for_one(kind, fill, remove):
    """The function has it as `data.impl`, and in pySHACL that is the whole dataset."""

    def run(data):
        getattr(data, remove)(data.impl)

    left = _left(turbo, partial(KINDS[kind], fill), run, "data", inplace=kind == "conjunctive")
    if kind == "conjunctive" or fill in ("filled", "named only"):
        assert left == (_before(fill), "ReportableRuntimeError")
    else:
        assert left == ([], None)


@pytest.mark.parametrize("inference", ["none", "rdfs"])
def test_a_description_is_a_graph_of_its_own(inference):
    def ask(data):
        found = data.cbd(EX.a)
        found.update("DELETE { ?s ?p ?o } WHERE { ?s ?p ?o }")
        return len(found), _values(data)

    with pytest.MonkeyPatch.context() as patch:
        patch.setitem(REQUESTS, "cbd", ask)
        for module in (turbo, pyshacl):
            seen = _outcome(module, _dataset("filled"), "cbd", inference=inference)
            assert seen == (0, [5, 6])


@pytest.mark.parametrize("request_", LISTS, ids=str)
def test_a_list_of_graphs_of_a_conjunctive_graph_after_inference(request_):
    def make(fill):
        return _dataset(fill, ConjunctiveGraph())

    _check(make, "default", request_, True, inference="rdfs", inplace=True)


def test_the_name_of_a_graph_in_other_forms():
    """A graph from the list, its name, and the name as text."""
    seen = []

    def function(data, node):
        (listed,) = data.contexts()
        for name in (listed, listed.identifier, str(DEFAULT)):
            seen.append(_values(data.graph(name)))
            seen.append(_rows((q[2],) for q in data.quads((None, EX.p, None, name))))
        seen.append(_values(data.default_context))
        data.default_context = Graph()
        return Literal(True)

    graph = turbo.ShapesGraph(Graph().parse(data=SHAPES, format="turtle"))
    graph.add_shacl_function("http://e/f", function, (False,))
    turbo.validate(_dataset("default"), shacl_graph=graph, advanced=True)
    assert seen == [[5]] * 7


def test_another_graph_can_be_the_default_one():
    def make(_):
        data = Dataset()
        data.default_graph = data.graph(EX.own)
        data.default_graph.add((EX.a, EX.p, Literal(5)))
        return data

    for request in REQUESTS:
        _check(make, None, request, request in [("default_graph", None), *LISTS])


def test_one_graph_of_a_graph_without_names():
    def make(_):
        data = Graph(identifier=BNode())
        data.add((EX.a, EX.p, Literal(5)))
        return data

    for request in REQUESTS:
        _check(make, None, request, True)
