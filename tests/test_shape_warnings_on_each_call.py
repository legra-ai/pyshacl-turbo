"""Suspicious shapes are logged for each call that uses them, not once per process."""

import importlib.util
import logging

import pyshacl_turbo
import pytest
from pyshacl_turbo import _shape_warnings
from rdflib import Dataset, Graph, URIRef

LOG = "rdflib_turbo.shacl"
PREFIXES = """@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> . @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
"""
MISSING = "ex:S a sh:NodeShape ; sh:targetClass ex:Unused ; sh:property ex:Mispelled ."
DATA = "ex:a ex:p 5 ."
SCRIPT = (
    'sh:jsLibrary [ sh:jsLibraryURL "file:///not-read.js"^^xsd:anyURI ] ; sh:jsFunctionName "f"'
)
FUNCTION = f"ex:f a sh:JSFunction ; {SCRIPT} ; sh:parameter [ sh:path ex:v ] ."
NODE = "ex:S a sh:NodeShape ; sh:targetNode ex:a ; "
IN_JAVASCRIPT = {
    "sh:js": (f"{NODE} sh:js [ {SCRIPT} ] .", "<http://example.org/S>"),
    "constraint": (
        f"""{FUNCTION} {NODE} sh:sparql [ sh:select
        "SELECT $this {{ $this ?p ?v FILTER(<http://example.org/f>(?v)) }}" ] .""",
        "<http://example.org/f>",
    ),
    "prefixed name": (
        f"""{FUNCTION} ex:O sh:declare [ sh:prefix "e" ;
            sh:namespace "http://example.org/"^^xsd:anyURI ] .
        {NODE} sh:sparql [ sh:prefixes ex:O ;
            sh:select "SELECT $this {{ $this ?p ?v FILTER(e:f(?v)) }}" ] .""",
        "<http://example.org/f>",
    ),
    "target": (
        f"""{FUNCTION} ex:S a sh:NodeShape ; sh:nodeKind sh:Literal ; sh:target [
        a sh:SPARQLTarget ; sh:select
        "SELECT ?this {{ ?this ?p ?v FILTER(<http://example.org/f>(?v)) }}" ] .""",
        "<http://example.org/f>",
    ),
}


def read(text, kind=Graph):
    return kind().parse(data=PREFIXES + text, format="turtle")


@pytest.fixture
def logged(caplog):
    caplog.set_level(logging.WARNING, logger=LOG)

    def take():
        found = [record.getMessage() for record in caplog.records if record.name == LOG]
        caplog.clear()
        return found

    return take


@pytest.fixture(params=[True, False], ids=["js", "no js"])
def without_javascript(request, monkeypatch):
    """JavaScript does not run: its package is missing, or the caller did not ask for it."""
    if request.param:
        monkeypatch.setattr(importlib.util, "find_spec", lambda name, *a: None)
    return request.param


def validate(shapes, js=False):
    if not js:
        return pyshacl_turbo.validate(read(DATA), shacl_graph=shapes, advanced=True)
    with pytest.warns(Warning, match="pyduktape2"):
        return pyshacl_turbo.validate(read(DATA), shacl_graph=shapes, advanced=True, js=True)


def test_each_validation_warns_once(logged):
    for _ in range(3):
        assert pyshacl_turbo.validate(read(DATA), shacl_graph=read(MISSING))[0]
        [warning] = logged()
        assert "<http://example.org/Mispelled>" in warning


def test_the_other_ways_to_use_shapes_warn_too(logged):
    for use in (
        lambda: pyshacl_turbo.shacl_rules(read(DATA), shacl_graph=read(MISSING)),
        lambda: pyshacl_turbo.validate(read(DATA + MISSING)),
        lambda: pyshacl_turbo.validate_each([read(DATA), read(DATA)], shacl_graph=read(MISSING)),
        lambda: pyshacl_turbo.validate(
            [read(DATA), read(DATA)],
            shacl_graph=read(MISSING),
            multi_data_graphs_mode="validate_each",
        ),
    ):
        use()
        assert len(logged()) == 1


def test_compiled_shapes_warn_when_they_are_compiled(logged):
    for compile_shapes in (pyshacl_turbo.compile_shapes, pyshacl_turbo.CompiledShapes):
        compiled = compile_shapes(read(MISSING), advanced=True)
        assert len(logged()) == 1
        compiled.validate(read(DATA))
        compiled.shacl_rules(read(DATA))
        assert logged() == []


@pytest.mark.parametrize("told", [True, False])
@pytest.mark.parametrize("part", ["Handler", "Filter"])
def test_a_log_that_fails_does_not_stop_the_validation(part, told, monkeypatch, capsys):
    def fail(self, record):
        raise OSError("the log is full")

    monkeypatch.setattr(logging, "raiseExceptions", told)
    failing = type("Failing", (getattr(logging, part),), {"emit": fail, "filter": fail})()
    log = logging.getLogger(LOG)
    getattr(log, f"add{part}")(failing)
    try:
        assert pyshacl_turbo.validate(read(DATA), shacl_graph=read(MISSING))[0]
    finally:
        getattr(log, f"remove{part}")(failing)
    assert ("the log is full" in capsys.readouterr().err) is told


def test_shapes_of_rdflib_turbo_warn_on_each_call(logged):
    native = pytest.importorskip("rdflib_turbo")
    shapes = native.Graph().parse(data=PREFIXES + MISSING, format="turtle")
    for _ in range(2):
        pyshacl_turbo.validate(read(DATA), shacl_graph=shapes)
        assert len(logged()) == 1


def test_a_selection_of_compiled_shapes_keeps_the_warnings(logged):
    text = f"""{MISSING} ex:Good a sh:NodeShape ; sh:targetNode ex:a ; sh:nodeKind sh:IRI .
        ex:Js a sh:NodeShape ; sh:targetNode ex:a ; sh:js [ {SCRIPT} ] ."""
    compiled = pyshacl_turbo.compile_shapes(read(text))
    assert len(logged()) == 1
    for _ in range(2):
        for name, warnings in (("S", 0), ("Good", 0), ("Js", 1)):
            compiled.validate(read(DATA), use_shapes=[f"http://example.org/{name}"])
            assert len(found := logged()) == warnings, (name, found)


def test_a_closed_source_does_not_stop_the_warnings(logged):
    native = pytest.importorskip("rdflib_turbo")
    source = native.Dataset()
    source.parse(data=PREFIXES + IN_JAVASCRIPT["constraint"][0], format="turtle")
    compiled = pyshacl_turbo.compile_shapes(source, advanced=True)
    source.close()
    [(_, function, _)] = compiled._ignored_javascript
    assert function == "<http://example.org/f>"


def test_other_messages_of_the_log_are_not_held_back(logged):
    logging.getLogger(LOG).warning("from someone else")
    assert logged() == ["from someone else"]


def test_shapes_without_a_suspicion_log_nothing(logged):
    validate(read(f"{FUNCTION} {NODE} sh:nodeKind sh:IRI ."))
    assert logged() == []


@pytest.mark.parametrize(
    "shapes",
    [
        f"{NODE} sh:deactivated true ; sh:js [ {SCRIPT} ] .",
        f"{NODE} sh:js [ sh:deactivated true ; {SCRIPT} ] .",
    ],
    ids=["shape", "constraint"],
)
def test_a_deactivated_constraint_in_javascript_is_not_named(shapes, logged):
    assert validate(read(shapes))[0]
    assert logged() == []


@pytest.mark.parametrize("kind", [Graph, Dataset])
@pytest.mark.parametrize(("shapes", "name"), IN_JAVASCRIPT.values(), ids=IN_JAVASCRIPT)
def test_what_needs_javascript_is_named(shapes, name, kind, without_javascript, logged):
    graph = read(shapes, kind)
    for _ in range(2):
        assert validate(graph, without_javascript)[0]
        [warning] = logged()
        assert name in warning and "js=True" in warning
        assert ("pyduktape2" in warning) is (
            without_javascript or importlib.util.find_spec("pyduktape2") is None
        )


@pytest.mark.parametrize(
    ("shapes", "message"),
    [
        (f"ex:S a sh:NodeShape ; sh:target [ a sh:JSTarget ; {SCRIPT} ] .", "of the shape .*/S>"),
        (
            f"""ex:T a sh:JSTargetType ; rdfs:subClassOf sh:Target ; {SCRIPT} .
            ex:S a sh:NodeShape ; sh:target [ a ex:T ] .""",
            "None of these types match a TargetType: .*/T",
        ),
        (f"{NODE} sh:rule [ a sh:JSRule ; {SCRIPT} ] .", "SPARQLRule"),
    ],
    ids=["target", "target type", "rule"],
)
def test_an_error_says_what_javascript_needs(shapes, message, without_javascript):
    with pytest.raises(pyshacl_turbo.ReportableRuntimeError, match=message) as raised:
        validate(read(shapes), without_javascript)
    assert "js=True" in str(raised.value)
    if without_javascript:
        assert "pyduktape2" in str(raised.value)


def test_a_function_in_sparql_needs_no_javascript(logged):
    text = f"""{IN_JAVASCRIPT["constraint"][0]} ex:f a sh:SPARQLFunction ;
        sh:returnType xsd:boolean ; sh:ask "ASK {{ FILTER(true) }}" ."""
    assert not validate(read(text))[0]
    assert logged() == []
    graph = read(IN_JAVASCRIPT["constraint"][0])
    assert _shape_warnings.ignored_javascript(graph, advanced=False) == []
    assert (URIRef("http://example.org/f"), None, None) in graph
