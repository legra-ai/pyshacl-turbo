"""What a function in Python changes in its data reaches the data that the caller lets change."""

import copy
import pickle
import warnings

import pyoxigraph
import pyshacl
import pyshacl.rule_expand_runner
import pyshacl.shapes_graph
import pyshacl.validator
import pyshacl_turbo as turbo
import pyshacl_turbo.rule_expand_runner
import pyshacl_turbo.validator
import pytest
import rdflib
import rdflib_turbo
from pyshacl_turbo_ported.constraints.constraint_component import CustomConstraintComponent
from rdflib import BNode, Dataset, Graph, Literal, Namespace, URIRef
from rdflib.compare import to_canonical_graph
from rdflib.graph import ConjunctiveGraph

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
CHANGES |= {name: lambda data, node, text=text: data.update(text) for name, text in UPDATES.items()}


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
        warnings.simplefilter("ignore")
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
    if kind == "pyoxigraph":
        if change == "INSERT":
            pytest.skip("pySHACL has an error of its own")
        if "ontology" in options and call in ("Validator", "RuleExpandRunner"):
            pytest.skip("not possible yet")
    found = []
    for engine, rdf in ((pyshacl, rdflib), (turbo, rdflib), (turbo, rdflib_turbo)):
        data = KINDS[kind](rdf)
        result = _run(engine, call, data, change, monkeypatch, inplace=inplace, **options)
        found.append((result, _statements(data)))
    assert found[1] == found[0]
    assert found[2] == found[0]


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
    _run(turbo, call, data, "way", monkeypatch, inplace=True)
    after = {row[:3] for row in data.triples((None, None, None)) if row[1] != EX.made}
    assert before ^ after == changed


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
