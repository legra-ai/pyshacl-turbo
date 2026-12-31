"""Stores that aren't rdflib-turbo's, also if `rdflib.Graph` is.

With the start-up alias of rdflib-turbo, `rdflib.Graph` takes no other store.
`rdflib.graph.Graph` is always RDFLib's.
"""

import pickle

import pyoxigraph
import pytest
from pyshacl_turbo.graph_abstraction import DataGraph
from pyshacl_turbo_ported.graph_abstraction import OxigraphDataGraph
from pyshacl_turbo_ported.rdfutil import load
from pyshacl_turbo_ported.rdfutil.clone import clone_dataset, mix_datasets
from rdflib import Literal, URIRef
from rdflib.graph import Dataset, Graph

EX = "http://e/"


@pytest.fixture
def store():
    result = pyoxigraph.Store()
    a, p = pyoxigraph.NamedNode(EX + "a"), pyoxigraph.NamedNode(EX + "p")
    result.add(pyoxigraph.Quad(a, p, pyoxigraph.Literal("1")))
    result.add(pyoxigraph.Quad(a, p, pyoxigraph.Literal("2"), pyoxigraph.NamedNode(EX + "ng")))
    return result


def test_a_store_can_be_wrapped(store):
    data = DataGraph(store)
    assert isinstance(data, OxigraphDataGraph) and data.is_oxigraph


def test_the_graphs_of_a_store_can_be_read(store):
    data = DataGraph(store)
    found = {str(g.identifier): [str(o) for _, _, o in g] for g in data.graphs()}
    assert found == {"urn:x-rdflib:default": ["1"], EX + "ng": ["2"]}


def test_a_query_and_an_addition_reach_the_store(store):
    data = DataGraph(store)
    data.add((URIRef(EX + "b"), URIRef(EX + "p"), Literal("3")))
    rows = data.query("SELECT ?o { ?s <http://e/p> ?o } ORDER BY ?o")
    assert [str(row[0]) for row in rows] == ["1", "3"]
    assert len(store) == 3


def _dataset(first, second):
    result = Dataset()
    result.add((URIRef(EX + "a"), URIRef(EX + "p"), Literal(first)))
    result.graph(URIRef(EX + "ng")).add((URIRef(EX + "a"), URIRef(EX + "p"), Literal(second)))
    return result


def _values(dataset):
    found = {str(g.identifier): sorted(str(o) for _, _, o in g) for g in dataset.graphs()}
    return found.get("urn:x-rdflib:default"), found.get(EX + "ng")


def test_a_dataset_of_rdflib_can_be_cloned():
    source = _dataset("1", "2")
    copy = clone_dataset(source)
    assert _values(copy) == (["1"], ["2"]) and copy is not source
    empty = Dataset()
    assert _values(clone_dataset(source, empty)) == _values(empty) == (["1"], ["2"])


@pytest.mark.parametrize("target", [None, "inplace"])
def test_datasets_of_rdflib_can_be_mixed(target):
    base = _dataset("1", "2")
    mixed = mix_datasets(base, _dataset("3", "4"), target)
    # As in pySHACL, each graph gets the statements of all graphs of the other dataset.
    assert _values(mixed) == (["1", "3", "4"], ["2", "3", "4"])
    assert (mixed is base) is (target == "inplace")


@pytest.mark.parametrize("target", [None, Dataset])
def test_a_pickled_store_can_be_loaded(tmp_path, monkeypatch, target):
    graph = Graph(identifier=EX + "ng").add((URIRef(EX + "a"), URIRef(EX + "p"), Literal("1")))
    (tmp_path / "known.pickle").write_bytes(pickle.dumps((graph.store, graph.identifier)))
    monkeypatch.setitem(load.baked_in, EX + "known", str(tmp_path / "known.pickle"))
    if target is None:
        loaded = load.load_from_source(EX + "known")
    else:
        loaded = load.load_from_source(EX + "known", g=target()).graph(URIRef(EX + "ng"))
    assert [str(o) for _, _, o in loaded] == ["1"]
