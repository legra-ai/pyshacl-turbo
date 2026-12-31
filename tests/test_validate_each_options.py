"""validate_each passes every option on to the validation of each graph."""

import importlib.util
import inspect

import pyshacl
import pyshacl_turbo
import pytest
from rdflib import Graph
from rdflib.compare import isomorphic

PREFIXES = """
@prefix : <http://example.org/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""


def read(text):
    return Graph().parse(data=PREFIXES + text, format="turtle")


def graphs():
    return [read(":a :p 1 ."), read(":a :p 2 .")]


@pytest.mark.skipif(
    importlib.util.find_spec("pyduktape2") is None, reason="pyduktape2 runs the JavaScript"
)
@pytest.mark.parametrize("package", [pyshacl, pyshacl_turbo])
def test_javascript_runs_for_each_graph(package, tmp_path):
    script = tmp_path / "never.js"
    script.write_text("function never($this, $value) { return false; }")
    shapes = read(f""":S a sh:NodeShape ; sh:targetNode :a ; sh:js [ a sh:JSConstraint ;
        sh:jsLibrary [ sh:jsLibraryURL "{script.as_uri()}"^^xsd:anyURI ] ;
        sh:jsFunctionName "never" ] .""")
    results = package.validate(
        graphs(), shacl_graph=shapes, multi_data_graphs_mode="validate_each", js=True
    )
    assert [results[index][0] for index in range(2)] == [False, False]


@pytest.mark.parametrize(
    "package,option",
    [(pyshacl, "meta_shacl"), (pyshacl_turbo, "meta_shacl"), (pyshacl_turbo, "metashacl")],
)
def test_the_shapes_are_checked_for_each_graph(package, option):
    wrong = read(':S a sh:NodeShape ; sh:targetNode :a ; sh:nodeKind "none" .')
    with pytest.raises(package.errors.ReportableRuntimeError, match="MetaSHACL"):
        package.validate(
            graphs(),
            shacl_graph=wrong,
            multi_data_graphs_mode="validate_each",
            **{option: True},
        )


def test_the_expected_dash_result_is_checked_for_each_graph(monkeypatch):
    checked = []

    def check(report, shapes, data):
        checked.append(data)
        return True

    monkeypatch.setattr("pyshacl_turbo.conformance.check_dash_result", check)
    shapes = read(
        ":S a sh:NodeShape ; sh:targetNode :a . "
        "[ a <http://datashapes.org/dash#GraphValidationTestCase> ; "
        "<http://datashapes.org/dash#expectedResult> [ sh:conforms true ] ] ."
    )
    pyshacl_turbo.validate(
        graphs(), shacl_graph=shapes, multi_data_graphs_mode="validate_each", check_dash_result=True
    )
    assert len(checked) == 2


def test_no_option_is_dropped(monkeypatch):
    """Every parameter of validate, set to a value of its own, reaches validate_each."""
    received = {}
    monkeypatch.setattr(
        pyshacl_turbo, "validate_each", lambda graphs, *_, **options: received.update(options)
    )
    monkeypatch.setattr(pyshacl_turbo, "javascript_available", lambda: True)
    skipped = {"data_graph", "args", "kwargs", "multi_data_graphs_mode", "sparql_mode"}
    given = {
        name: object()
        for name in inspect.signature(pyshacl_turbo.validate).parameters
        if name not in skipped | {"conformance", "js", "debug", "shacl_graph", "ont_graph"}
    }
    given |= {"advanced": True, "inplace": True, "max_validation_depth": 7}
    given |= {"js": True, "debug": True, "meta_shacl": True, "check_dash_result": True}
    given |= {"shacl_graph": graphs()[0], "ont_graph": graphs()[1]}
    pyshacl_turbo.validate(graphs(), multi_data_graphs_mode="validate_each", **given)
    assert {name: received.get(name) for name in given} == given


def test_each_result_is_that_of_the_graph_alone():
    shapes = read(":S a sh:NodeShape ; sh:targetNode :a ; sh:property [ sh:path :p ; sh:in (1) ] .")
    results = pyshacl_turbo.validate(
        graphs(), shacl_graph=shapes, multi_data_graphs_mode="validate_each"
    )
    for index, data in enumerate(graphs()):
        alone = pyshacl_turbo.validate(data, shacl_graph=shapes)
        assert results[index][0] is alone[0] is (index == 0)
        assert isomorphic(results[index][1], alone[1])
