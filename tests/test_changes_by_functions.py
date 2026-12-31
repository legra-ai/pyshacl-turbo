"""What a function in Python changes in its data reaches the data that the caller lets change."""

import copy
import itertools
import pickle
import re
import warnings

import pyoxigraph
import pyshacl
import pyshacl.graph_abstraction
import pyshacl.rule_expand_runner
import pyshacl.shapes_graph
import pyshacl.validator
import pyshacl_turbo as turbo
import pyshacl_turbo.rule_expand_runner
import pyshacl_turbo.validator
import pytest
import rdflib
import rdflib.graph
import rdflib_turbo
from pyshacl_turbo.errors import RemovedStatementWarning
from pyshacl_turbo_ported.constraints.constraint_component import CustomConstraintComponent
from rdflib import BNode, Dataset, Graph, Literal, Namespace, URIRef
from rdflib.compare import to_canonical_graph
from rdflib.graph import ConjunctiveGraph
from rdflib.plugins.sparql import prepareUpdate

EX = Namespace("http://e/")
PREFIXES = """@prefix ex: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
FACTS = PREFIXES + "ex:a ex:p ex:v ; ex:q ex:w ; ex:part [ ex:r ex:w ] ."
OF_ANOTHER_GRAPH = PREFIXES + "ex:b ex:p ex:v ."
SHAPES = (
    PREFIXES + "ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:expression [ ex:f ( sh:this ) ] ."
)
RULES = (
    PREFIXES
    + """ex:S a sh:NodeShape ; sh:targetNode ex:a ; sh:rule [ a sh:TripleRule ;
    sh:subject sh:this ; sh:predicate ex:made ; sh:object [ ex:f ( sh:this ) ] ] ."""
)
ONTOLOGY = PREFIXES + "ex:p rdfs:domain ex:C ."


def _dataset(kind, name=None):
    data = kind()
    if name:
        data.default_graph = data.graph(URIRef(name))
    data.default_graph.parse(data=FACTS, format="turtle")
    data.graph(EX.ng).parse(data=OF_ANOTHER_GRAPH, format="turtle")
    return data


def _store(_):
    store = pyoxigraph.Store()
    turtle = pyoxigraph.RdfFormat.TURTLE
    store.load(FACTS.encode(), format=turtle)
    store.load(OF_ANOTHER_GRAPH.encode(), format=turtle, to_graph=pyoxigraph.NamedNode(EX.ng))
    return store


# Each is made with RDFLib's classes and with those of rdflib-turbo.
KINDS = {
    "graph": lambda rdf: rdf.Graph().parse(data=FACTS, format="turtle"),
    "dataset": lambda rdf: _dataset(rdf.Dataset),
    "own default graph": lambda rdf: _dataset(rdf.Dataset, "urn:mine"),
    "conjunctive graph": lambda _: ConjunctiveGraph().parse(data=FACTS, format="turtle"),
    "pyoxigraph": _store,
}


def _move(data, node):
    data.remove((node, EX.p, EX.v))
    data.add((node, EX.q, EX.v))
    data.remove((node, EX.q, None))
    data.add((node, EX.q, EX.new))


def _name_part(data, node):
    for part in list(data.objects(node, EX.part)):
        data.add((part, EX.r, BNode("other")))


CHANGES = {
    "add": lambda data, node: data.add((node, EX.new, EX.v)),
    "add what another graph has": lambda data, node: data.add((EX.b, EX.p, EX.v)),
    "remove": lambda data, node: data.remove((node, EX.p, EX.v)),
    "remove a pattern": lambda data, node: data.remove((None, EX.p, None)),
    "remove all": lambda data, node: data.remove((None, None, None)),
    "one after the other": _move,
    "blank nodes": _name_part,
}
UPDATES = {
    "INSERT": "INSERT { ?s <http://e/new> ?o } WHERE { ?s <http://e/p> ?o }",
    "DELETE WHERE": "DELETE WHERE { ?s <http://e/p> ?o }",
    "CLEAR ALL": "CLEAR ALL",
}


def _insert(data, node):
    # pySHACL's wrapper of one graph does nothing here. SPARQL and the graph itself insert.
    alone = isinstance(data, pyshacl.graph_abstraction.DataGraph) and type(data.impl) is Graph
    (data.impl if alone else data).update(UPDATES["INSERT"])


CHANGES |= {name: lambda data, node, text=text: data.update(text) for name, text in UPDATES.items()}
CHANGES["INSERT"] = _insert


# RDFLib inserts in the graph with this name, also when another one is the default graph.
UNNAMED = URIRef("urn:x-rdflib:default")


def _statements(data):
    """All statements in the names of the example, with their graphs; blank nodes by what they say."""
    data = getattr(data, "impl", data)
    if isinstance(data, pyoxigraph.Store):
        text = data.dump(format=pyoxigraph.RdfFormat.N_QUADS).decode()
        data = Dataset().parse(data=text, format="nquads")
    if not data.context_aware:
        rows = [(*row, None) for row in data]
    else:
        default = getattr(
            data, "default_context" if type(data) is ConjunctiveGraph else "default_graph"
        )
        rows = [(*row[:3], getattr(row[3], "identifier", row[3])) for row in data.quads()]
        rows = [
            (*row[:3], None if row[3] in (default.identifier, UNNAMED) else row[3]) for row in rows
        ]
    named = Graph()
    for s, p, o, name in rows:
        # With a pyoxigraph store, pySHACL infers what a named graph has already.
        if p.startswith(EX) and name != URIRef("urn:pyshacl:inference"):
            named.add((s, URIRef(f"{p}#{name}"), o))
    return set(to_canonical_graph(named))


def _run(engine, call, data, change, monkeypatch, **options):
    def function(graph, node):
        CHANGES[change](graph, node)
        return Literal(True)

    def with_function(*args, **kwargs):
        shapes = engine.shapes_graph.ShapesGraph(*args, **kwargs)
        shapes.add_shacl_function("http://e/f", function, (False,))
        return shapes

    rules = call in ("shacl_rules", "RuleExpandRunner")
    shapes = Graph().parse(data=RULES if rules else SHAPES, format="turtle")
    if options.pop("ontology", False):
        options["ont_graph"] = Graph().parse(data=ONTOLOGY, format="turtle")
    with warnings.catch_warnings():
        # Only what this file is about.
        warnings.simplefilter("ignore")
        warnings.simplefilter("always", RemovedStatementWarning)
        if call in ("validate", "shacl_rules"):
            if engine is turbo:
                shapes = with_function(shapes)
            else:
                # pySHACL takes no ShapesGraph.
                for module in (engine.validator, engine.rule_expand_runner):
                    monkeypatch.setattr(module, "ShapesGraph", with_function)
            result = getattr(engine, call)(data, shacl_graph=shapes, advanced=True, **options)
            return _statements(result) if rules else result[0]
        module = engine.rule_expand_runner if rules else engine.validator
        ontology = options.pop("ont_graph", None)
        wrap = engine.graph_abstraction.DataGraph
        wrapped = wrap(data) if isinstance(data, pyoxigraph.Store) else wrap.from_rdflib(data)
        options["advanced"] = True
        runner = getattr(module, call)(
            wrapped, shacl_graph=shapes, ont_graph=ontology, options=options
        )
        runner.shacl_graph.add_shacl_function("http://e/f", function, (False,))
        runner.run()
        return _statements(runner.target_graph)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("options", [{}, {"inference": "rdfs"}, {"ontology": True}], ids=str)
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("change", CHANGES)
@pytest.mark.parametrize("call", ["validate", "Validator", "shacl_rules", "RuleExpandRunner"])
@pytest.mark.parametrize("kind", KINDS)
def test_a_change_is_where_pyshacl_has_it(kind, call, change, inplace, options, monkeypatch):
    if kind == "pyoxigraph" and change == "INSERT":
        pytest.skip("pySHACL has an error of its own")
    data = KINDS[kind](rdflib)
    result = _run(pyshacl, call, data, change, monkeypatch, inplace=inplace, **options)
    expected = result, _statements(data)
    for rdf in (rdflib, rdflib_turbo):
        data = KINDS[kind](rdf)
        with warnings.catch_warnings(record=True) as caught:
            result = _run(turbo, call, data, change, monkeypatch, inplace=inplace, **options)
        found = result, _statements(data)
        if caught:
            # With rules, what a function removes is still there, and the warning says so.
            assert call in ("shacl_rules", "RuleExpandRunner")
            assert [each.category for each in caught] == [RemovedStatementWarning]
            assert found[0] > expected[0]
            assert found[1] >= expected[1]
        else:
            assert found == expected


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("change", UPDATES)
@pytest.mark.parametrize("call", ["Validator", "RuleExpandRunner"])
@pytest.mark.parametrize("kind", [kind for kind in KINDS if kind != "pyoxigraph"])
def test_an_update_is_the_same_if_the_shapes_have_a_function(kind, call, change, monkeypatch):
    function = "ex:unused a sh:SPARQLFunction ; sh:ask 'ASK { ?s ?p ?o }' ."
    for name in ("SHAPES", "RULES"):
        monkeypatch.setitem(globals(), name, globals()[name] + function)
    test_a_change_is_where_pyshacl_has_it(kind, call, change, True, {}, monkeypatch)


def _in_another_graph(data, node):
    Graph(getattr(data, "impl", data).store, EX.other).add((node, EX.new, EX.v))


OF_ONE_GRAPH = {
    "of a graph with a name": lambda data, _: data.update(
        "WITH <urn:x> DELETE { ?s <http://e/p> ?o } WHERE { ?s <http://e/p> ?o }"
    ),
    "in another graph over the store": _in_another_graph,
}


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("function", ["", "ex:unused a sh:SPARQLFunction ; sh:ask 'ASK { }' ."])
@pytest.mark.parametrize("change", OF_ONE_GRAPH)
@pytest.mark.parametrize("call", ["Validator", "RuleExpandRunner"])
def test_a_change_that_names_a_graph_is_the_same_for_one_graph(call, change, function, monkeypatch):
    monkeypatch.setitem(CHANGES, change, OF_ONE_GRAPH[change])
    for name in ("SHAPES", "RULES"):
        monkeypatch.setitem(globals(), name, globals()[name] + function)
    test_a_change_is_where_pyshacl_has_it("graph", call, change, True, {}, monkeypatch)


FACT = "<http://e/a> <http://e/p> 7"
ON_ONE_GRAPH = {
    f"DELETE {{ ?s ?p ?o }} WHERE {{ ?s ?p ?o }} ; INSERT DATA {{ {FACT} }}": 1,
    f"DELETE DATA {{ {FACT} }}": 3,
    f"INSERT DATA {{ {FACT} }}": 4,
    "DELETE { ?s ?p ?o } INSERT { ?s <http://e/n> ?o } WHERE { ?s ?p ?o }": 2,
    "DELETE WHERE { ?s <http://e/p> ?o }": 1,
    f"DROP DEFAULT ; INSERT DATA {{ {FACT} }}": 1,
    f"CLEAR ALL ; INSERT DATA {{ {FACT} }}": 1,
}


@pytest.mark.parametrize("prepared", [False, True])
@pytest.mark.parametrize("update", ON_ONE_GRAPH)
@pytest.mark.parametrize("graph", [rdflib.graph.Graph, rdflib_turbo.Graph])
def test_an_update_of_one_graph_does_what_sparql_says(graph, update, prepared):
    data = graph().parse(data=PREFIXES + "ex:a ex:p 1, 2 ; ex:q 2 .", format="turtle")
    if prepared and graph is rdflib_turbo.Graph:
        pytest.skip("rdflib-turbo takes only text")
    wrapped = turbo.graph_abstraction.DataGraph.from_rdflib(data)
    wrapped.update(prepareUpdate(update) if prepared else update)
    assert len(data) == ON_ONE_GRAPH[update]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_an_update_that_names_a_graph_reaches_one_graph_as_in_pyshacl():
    found = []
    for engine in (pyshacl, turbo):
        data = Graph().parse(data=PREFIXES + "ex:a ex:p 1, 2 ; ex:q 2 .", format="turtle")
        wrapped = engine.graph_abstraction.DataGraph.from_rdflib(data)
        wrapped.update("WITH <urn:x> DELETE { ?s <http://e/p> ?o } WHERE { ?s <http://e/p> ?o }")
        found.append(len(data))
    assert found == [1, 1]


def _component(change):
    """A constraint component in Python. It runs without `advanced`, where pySHACL copies nothing."""

    class Changing(CustomConstraintComponent):
        def make_validator_for_shape(self, shape):
            return self

        def evaluate(self, executor, data, focus_value_nodes, path):
            CHANGES[change](data, EX.a)
            return True, []

    return Changing


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("change", ["add", "remove all"])
@pytest.mark.parametrize("call", ["validate", "Validator"])
def test_a_component_changes_nothing_without_inplace(call, change, inplace):
    """pySHACL changes the caller's data here, but its documentation says that it does not."""
    text = """ex:Changes a sh:ConstraintComponent ; sh:parameter [ sh:path ex:changes ] .
        ex:S a sh:NodeShape ; sh:targetNode ex:a ; ex:changes true ."""
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + text, format="turtle"))
    (declared,) = shapes.custom_constraints
    component = _component(change)(shapes, declared.node, declared.parameters, [], [], [])
    data = KINDS["graph"](rdflib)
    if call == "validate":
        shapes._custom_constraints = [component]
        turbo.validate(data, shacl_graph=shapes, inplace=inplace)
    else:
        runner = turbo.validator.Validator(
            turbo.graph_abstraction.DataGraph.from_rdflib(data),
            shacl_graph=shapes.graph,
            options={"inplace": inplace},
        )
        runner.shacl_graph._custom_constraints = [component]
        runner.run()
    assert (_statements(data) != _statements(KINDS["graph"](rdflib))) == inplace


def test_nothing_changes_after_an_error(monkeypatch):
    def fail(data, node):
        data.remove((None, None, None))
        raise RuntimeError("stop")

    monkeypatch.setitem(CHANGES, "fail", fail)
    for call in ("validate", "shacl_rules"):
        data = KINDS["dataset"](rdflib)
        with pytest.raises(RuntimeError, match="stop"):
            _run(turbo, call, data, "fail", monkeypatch, inplace=True)
        assert _statements(data) == _statements(KINDS["dataset"](rdflib))


@pytest.mark.needs_original(reason="takes the store of RDFLib")
@pytest.mark.parametrize("copied", [copy.deepcopy, lambda store: pickle.loads(pickle.dumps(store))])
def test_a_copy_of_the_store_is_not_the_data(copied, monkeypatch):
    def change(data, node):
        other = Graph(copied(data.store), data.impl.identifier)
        other.add((node, EX.new, EX.v))
        other.remove((node, EX.p, None))
        assert len(other) == len(data) == 4

    monkeypatch.setitem(CHANGES, "copy", change)
    data = KINDS["graph"](rdflib)
    _run(turbo, "validate", data, "copy", monkeypatch, inplace=True)
    assert _statements(data) == _statements(KINDS["graph"](rdflib))


def _graph(*statements):
    graph = Graph()
    for statement in statements:
        graph.add(statement)
    return graph


def _add_to(data, *statements):
    data += _graph(*statements)


def _take_from(data, *statements):
    data -= _graph(*statements)


OLD, NEW = (EX.a, EX.p, EX.v), (EX.a, EX.new, EX.v)
TURTLE = PREFIXES + "ex:a ex:new ex:v ."
# Each does the same in a graph of RDFLib. What it changes in the end is the second part.
WAYS = {
    "add": (lambda data: data.add(NEW), {NEW}),
    "remove": (lambda data: data.remove(OLD), {OLD}),
    "addN": (lambda data: data.addN([(*NEW, data.impl)]), {NEW}),
    "addN of the graph": (lambda data: data.impl.addN([(*NEW, data.impl)]), {NEW}),
    "+= of the graph": (lambda data: _add_to(data.impl, NEW), {NEW}),
    "-=": (lambda data: _take_from(data, OLD), {OLD}),
    "-= of the graph": (lambda data: _take_from(data.impl, OLD), {OLD}),
    "set": (lambda data: data.set((EX.a, EX.p, EX.w)), {OLD, (EX.a, EX.p, EX.w)}),
    "set of the graph": (lambda data: data.impl.set((EX.a, EX.p, EX.w)), {OLD, (EX.a, EX.p, EX.w)}),
    "parse of the graph": (lambda data: data.impl.parse(data=TURTLE, format="turtle"), {NEW}),
    "graph(name)": (lambda data: data.graph(EX.name).add(NEW), {NEW}),
    "get_context(name)": (lambda data: data.get_context(EX.name).add(NEW), {NEW}),
    "default_graph": (lambda data: data.default_graph.add(NEW), {NEW}),
    "the store": (lambda data: data.store.add(NEW, data.impl), {NEW}),
    "addN of the store": (lambda data: data.store.addN([(*NEW, data.impl)]), {NEW}),
    "a resource": (lambda data: data.impl.resource(EX.a).add(EX.new, EX.v), {NEW}),
    "an update of the graph": (
        lambda data: data.impl.update(
            "INSERT { ?s <http://e/new> ?o } WHERE { ?s <http://e/p> ?o }"
        ),
        {NEW},
    ),
}


@pytest.mark.parametrize("call", ["validate", "Validator", "shacl_rules", "RuleExpandRunner"])
@pytest.mark.parametrize("way", WAYS)
@pytest.mark.parametrize("rdf", [rdflib, rdflib_turbo], ids=["RDFLib", "rdflib-turbo"])
@pytest.mark.parametrize("kind", [Graph, Dataset])
def test_each_way_to_write(kind, rdf, way, call, monkeypatch):
    if kind is Dataset and way.endswith("(name)"):
        pytest.skip("a function cannot have one graph of a dataset")
    write, changed = WAYS[way]
    monkeypatch.setitem(CHANGES, "way", lambda data, node: write(data))
    data = getattr(rdf, kind.__name__)()
    (data if kind is Graph else data.default_graph).parse(data=FACTS, format="turtle")
    before = {row[:3] for row in data.triples((None, None, None))}
    with warnings.catch_warnings(record=True) as caught:
        _run(turbo, call, data, "way", monkeypatch, inplace=True)
    after = {row[:3] for row in data.triples((None, None, None)) if row[1] != EX.made}
    kept = {OLD} & changed if call in ("shacl_rules", "RuleExpandRunner") else set()
    assert before ^ after == changed - kept
    assert [each.message.count for each in caught] == [len(kept)] * bool(kept)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("way", WAYS)
@pytest.mark.parametrize("kind", ["graph", "dataset", "own default graph", "conjunctive graph"])
def test_each_way_to_write_does_what_it_does_in_pyshacl(kind, way, monkeypatch):
    if way.startswith("+=") and kind in ("dataset", "own default graph"):
        pytest.skip("a dataset of RDFLib takes only statements with a graph")
    write, _ = WAYS[way]
    monkeypatch.setitem(CHANGES, "way", lambda data, node: write(data))
    found = []
    for engine in (pyshacl, turbo):
        data = KINDS[kind](rdflib)
        try:
            _run(engine, "validate", data, "way", monkeypatch, inplace=True)
        except turbo.ReportableRuntimeError:
            assert engine is turbo
            assert _statements(data) == _statements(KINDS[kind](rdflib))
            pytest.skip("a function cannot have one graph of a dataset")
        # RDFLib can add to a graph with a random name, so the graphs are not compared.
        found.append({(s, p.partition("#")[0], o) for s, p, o in _statements(data)})
    assert found[0] == found[1]


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("call", ["Validator", "RuleExpandRunner"])
@pytest.mark.parametrize("kind", ["graph", "dataset", "own default graph", "conjunctive graph"])
def test_adding_to_the_data_itself_by_its_name_as_the_graph(kind, call, monkeypatch):
    monkeypatch.setitem(CHANGES, "way", lambda data, node: data.addN([(*NEW, data)]))
    found = []
    for engine in (pyshacl, turbo):
        data = KINDS[kind](rdflib)
        _run(engine, call, data, "way", monkeypatch, inplace=True)
        found.append({(s, p.partition("#")[0], o) for s, p, o in _statements(data)})
    # With a graph that is no dataset, RDFLib adds it to another graph of the same store.
    assert any(str(EX.new) == p for _, p, _ in found[0]) == (kind != "graph")
    assert found[0] == found[1]


def test_a_store_with_an_addn_of_its_own(monkeypatch):
    """What it adds would be lost without a word."""
    from rdflib.plugins.stores.memory import Memory

    def add_each(self, quads):
        for s, p, o, graph in quads:
            type(self).add(self, (s, p, o), graph)

    monkeypatch.setattr(Memory, "addN", add_each)
    monkeypatch.setitem(CHANGES, "way", lambda data, node: _add_to(data.impl, NEW))
    data = KINDS["graph"](rdflib)
    _run(turbo, "validate", data, "way", monkeypatch, inplace=True)
    assert NEW in data


def test_a_validator_says_nothing_about_options(monkeypatch, caplog):
    _run(turbo, "Validator", KINDS["graph"](rdflib), "add", monkeypatch, inplace=True)
    assert not caplog.records


NODE = "ex:S{0} a sh:NodeShape ; sh:targetNode ex:a ; sh:order {0} ; sh:rule [ a sh:TripleRule ; "
NODE += "sh:order {0} ; sh:subject sh:this ; {1} ] . "
# What makes the statement `ex:a ex:q ex:z` or takes it away.
STEPS = {
    "rule": "sh:predicate ex:q ; sh:object ex:z",
    "add": "sh:predicate ex:called ; sh:object [ ex:add ( sh:this ) ]",
    "remove": "sh:predicate ex:called ; sh:object [ ex:remove ( sh:this ) ]",
    "again": "sh:predicate ex:called ; sh:object [ ex:again ( sh:this ) ]",
    "not": "sh:predicate ex:called ; sh:object [ ex:not ( sh:this ) ]",
}
IT = (EX.a, EX.q, EX.z)
CALLED = {
    "add": lambda data: data.add(IT),
    "remove": lambda data: data.remove(IT),
    "again": lambda data: (data.remove(IT), data.add(IT)),
    "not": lambda data: (data.add(IT), data.remove(IT)),
}
LAST = {"rule": True, "add": True, "remove": False, "again": True, "not": False}
ORDERS = [order for n in (1, 2, 3) for order in itertools.product(STEPS, repeat=n)]


def _in_order(engine, call, order, there, kind, inplace, iterate=False):
    data = kind()
    default, other = (data, data) if kind is Graph else (data.default_graph, data.graph(EX.ng))
    default.add((EX.a, EX.p, EX.v))
    if there:
        other.add(IT)
    text = PREFIXES + "".join(NODE.format(n, STEPS[step]) for n, step in enumerate(order))
    run = engine.rule_expand_runner.RuleExpandRunner
    runner = (engine.validator.Validator if call == "validate" else run)(
        engine.graph_abstraction.DataGraph.from_rdflib(data),
        shacl_graph=Graph().parse(data=text, format="turtle"),
        options={"advanced": True, "inplace": inplace, "iterate_rules": iterate},
    )
    seen = []

    def called(name):
        def function(graph, node):
            seen.append((name, IT in graph))
            CALLED[name](graph)
            return Literal(True)

        return function

    for name in CALLED:
        runner.shacl_graph.add_shacl_function(EX[name], called(name), (False,))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("ignore")
        warnings.simplefilter("always", RemovedStatementWarning)
        runner.run()
    has = any(True for _ in runner.target_graph.triples(IT))
    return has, any(True for _ in data.triples(IT)), len(caught), seen


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize(
    "kind", [Graph, lambda: Dataset(default_union=True)], ids=["graph", "dataset"]
)
@pytest.mark.parametrize("call", ["validate", "rules"])
def test_a_statement_is_there_as_in_pyshacl_or_a_warning_says_so(call, kind, inplace):
    """Rules and functions make and remove one statement, in each order of up to three steps."""
    for order, there in itertools.product(ORDERS, (False, True)):
        has, in_data, warned, _ = _in_order(turbo, call, order, there, kind, inplace)
        functions = [step for step in order if step != "rule"]
        assert in_data == (has if inplace else there), (order, there)
        removed = bool(functions) and not LAST[functions[-1]]
        # A function that runs after the rule does not know that the rule made it again.
        removed |= bool(re.search("(remove|not).*rule-.", "-".join(order)))
        if warned:
            assert (warned, removed, has) == (1, True, True), (order, there)
        else:
            assert has == LAST[order[-1]], (order, there)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
@pytest.mark.parametrize("order", [order for order in ORDERS if len(order) < 3], ids="-".join)
@pytest.mark.parametrize("there", [False, True])
def test_the_last_step_decides_in_pyshacl(order, there):
    has, _, _, _ = _in_order(pyshacl, "rules", order, there, Graph, True)
    assert has == LAST[order[-1]]


def test_a_later_function_gets_what_an_earlier_one_added():
    # The rule of the first step adds a statement, after which functions get a new copy.
    for order, sees in {
        ("add", "remove"): True,
        ("add", "again", "remove"): True,
        ("not", "remove"): False,
        ("add", "remove", "remove"): False,
        ("again", "remove"): True,
    }.items():
        for engine in (turbo, pyshacl):
            seen = _in_order(engine, "rules", order, False, Graph, True)[-1]
            assert seen[-1] == ("remove", sees), (order, engine)


def test_a_later_rule_reads_what_a_function_added():
    text = NODE.format(1, STEPS["add"]) + NODE.format(
        2, "sh:predicate ex:read ; sh:object [ sh:path ex:q ]"
    )
    shapes = turbo.ShapesGraph(Graph().parse(data=PREFIXES + text, format="turtle"))
    shapes.add_shacl_function(
        EX.add, lambda data, _: [CALLED["add"](data), Literal(1)][1], (False,)
    )
    result = turbo.shacl_rules(KINDS["graph"](rdflib), shacl_graph=shapes)
    assert IT in result and (EX.a, EX.read, EX.z) in result


def _removes(shapes, inplace=True, **options):
    data = KINDS["graph"](rdflib)
    graph = turbo.ShapesGraph(Graph().parse(data=PREFIXES + shapes, format="turtle"))

    def function(data, _):
        data.remove(OLD)
        return Literal(True)

    graph.add_shacl_function(EX.f, function, (False,))
    turbo.validate(data, shacl_graph=graph, inplace=inplace, **options)
    return OLD in data


RULE = "sh:rule [ a sh:TripleRule {0} ; sh:subject sh:this ; sh:predicate ex:n ; sh:object ex:v ] ."
NO_RULES = {
    "no rule": ("", {}),
    "deactivated": (" ex:S " + RULE.format("; sh:deactivated true"), {}),
    "not selected": (
        " ex:T a sh:NodeShape ; sh:targetNode ex:a ; " + RULE.format(""),
        {"use_shapes": [EX.S]},
    ),
    "inference": ("", {"inference": "rdfs"}),
    "ontology that says it": ("", {"ont_graph": Graph().add(OLD)}),
}


@pytest.mark.parametrize("case", NO_RULES)
def test_a_removal_is_kept_if_no_rule_runs(case):
    """Inference and the ontology come before functions, so they make nothing again."""
    text, options = NO_RULES[case]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        warnings.simplefilter("error", RemovedStatementWarning)
        assert _removes(SHAPES.removeprefix(PREFIXES) + text, advanced=True, **options) is False


# As in pySHACL, a deactivated shape still has its rules.
OF_A_DEACTIVATED_SHAPE = "ex:T a sh:NodeShape ; sh:deactivated true ; sh:targetNode ex:a ; "


@pytest.mark.parametrize("shape", ["ex:S ", OF_A_DEACTIVATED_SHAPE])
@pytest.mark.parametrize(
    "options", [{}, {"use_shapes": [EX.S, EX.T]}, {"iterate_rules": True}], ids=str
)
def test_a_rule_that_runs_keeps_what_a_function_removes(options, shape):
    text = SHAPES.removeprefix(PREFIXES) + shape + RULE.format("") + " ex:T a sh:NodeShape ."
    with pytest.warns(RemovedStatementWarning, match="still in the data: 1. .* may differ") as seen:
        assert _removes(text, advanced=True, **options) is True
    # The warning is about the line of the caller, so Python shows it.
    assert [each.filename for each in seen] == [__file__]


def test_without_inplace_there_is_nothing_to_warn_about():
    with warnings.catch_warnings():
        warnings.simplefilter("error", RemovedStatementWarning)
        text = SHAPES.removeprefix(PREFIXES) + " ex:S " + RULE.format("")
        assert _removes(text, inplace=False, advanced=True) is True


def test_the_warning_can_be_an_error():
    with warnings.catch_warnings():
        warnings.simplefilter("error", RemovedStatementWarning)
        with pytest.raises(RemovedStatementWarning):
            _removes(SHAPES.removeprefix(PREFIXES) + " ex:S " + RULE.format(""), advanced=True)


@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("change", ["add", "remove"])
def test_rules_on_text_have_the_changes_in_their_result(change, inplace, monkeypatch):
    found = [
        _run(turbo, "shacl_rules", data, change, monkeypatch, inplace=inplace)
        for data in (FACTS, KINDS["graph"](rdflib))
    ]
    assert {(s, p.partition("#")[0], o) for s, p, o in found[0]} == {
        (s, p.partition("#")[0], o) for s, p, o in found[1]
    }


UNNAMED_BESIDE_OWN = "without a name, beside an own default graph"
PLACES = {
    "named graph": [EX.ng],
    "default graph": [None],
    "own default graph": [None],
    UNNAMED_BESIDE_OWN: [UNNAMED],
    "default graph and named graph": [None, EX.ng],
    "own default graph and named graph": [None, EX.ng],
    "two named graphs": [EX.ng, EX.other],
}


@pytest.mark.parametrize("has_rule", [False, True])
@pytest.mark.parametrize("inplace", [False, True])
@pytest.mark.parametrize("union", [False, True])
@pytest.mark.parametrize("rdf", [rdflib, rdflib_turbo, None], ids=["RDFLib", "turbo", "pyoxigraph"])
@pytest.mark.parametrize("place", PLACES)
def test_a_removed_statement_is_looked_for_in_all_graphs(place, rdf, union, inplace, has_rule):
    """A function gets the statements of all graphs, also if `default_union` is False."""
    if rdf is None and (union or "own" in place):
        pytest.skip("a store of pyoxigraph has neither")

    def data():
        if rdf is None:
            store = pyoxigraph.Store()
            for name in PLACES[place]:
                graph = pyoxigraph.NamedNode(name) if name else pyoxigraph.DefaultGraph()
                terms = (pyoxigraph.NamedNode(term) for term in OLD)
                store.add(pyoxigraph.Quad(*terms, graph))
            return store
        dataset = rdf.Dataset(default_union=union)
        if "own" in place:
            dataset.default_graph = dataset.graph(URIRef("urn:mine"))
        for name in PLACES[place]:
            (dataset.graph(name) if name else dataset.default_graph).add(OLD)
        return dataset

    def has(graphs):
        graphs = getattr(graphs, "impl", graphs)
        if isinstance(graphs, pyoxigraph.Store):
            return any(str(quad.predicate.value) == str(EX.p) for quad in graphs)
        rows = graphs.quads((*OLD, None)) if graphs.context_aware else graphs.triples(OLD)
        return any(True for _ in rows)

    text = SHAPES + (" ex:S " + RULE.format("") if has_rule else "")
    for call in ("validate", "Validator", "RuleExpandRunner", "shacl_rules"):
        given = data()
        shapes = turbo.ShapesGraph(Graph().parse(data=text, format="turtle"))
        function = lambda graph, _: [graph.remove(OLD), Literal(True)][1]
        shapes.add_shacl_function(EX.f, function, (False,))
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("ignore")
            warnings.simplefilter("always", RemovedStatementWarning)
            if call in ("validate", "shacl_rules"):
                result = getattr(turbo, call)(
                    given, shacl_graph=shapes, advanced=True, inplace=inplace
                )
                result = given if call == "validate" else result
            else:
                module = turbo.validator if call == "Validator" else turbo.rule_expand_runner
                wrap = turbo.graph_abstraction.DataGraph
                wrapped = wrap(given) if rdf is None else wrap.from_rdflib(given)
                runner = getattr(module, call)(
                    wrapped,
                    shacl_graph=shapes.graph,
                    options={"advanced": True, "inplace": inplace},
                )
                runner.shacl_graph.add_shacl_function(EX.f, function, (False,))
                runner.run()
                result = runner.target_graph
        # Rules alone do not check what calls the function here.
        called = call in ("validate", "Validator")
        if call == "validate" and not inplace:
            assert (has(given), len(caught)) == (True, 0)
            continue
        assert has(result) == (has_rule or not called), call
        assert len(caught) == (has_rule and called), call
        assert has(given) == (has_rule or not called or not inplace), call
