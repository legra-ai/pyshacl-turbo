"""A constraint component with validators in SPARQL and in JavaScript, as DASH has them.

SHACL 1.0, section 6.2.3: a processor uses one of them. The engine evaluates the one in SPARQL,
so the extension host leaves the component alone, whatever starts the host.
"""

import importlib.util
import json
import os
import subprocess
import sys

import pyshacl_turbo
import pytest
from pyshacl_turbo import ShapesGraph
from pyshacl_turbo._extensions import ExtensionHost
from rdflib import Graph, Literal, URIRef
from rdflib.namespace import SH

PREFIXES = """@prefix ex: <http://example.org/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
"""
DATA = PREFIXES + "ex:a ex:p 1 ."
LIBRARY = "function no() { return false; }\nfunction noThis($this) { return [$this]; }"
LINK = 'sh:jsLibrary [ sh:jsLibraryURL "LIBRARY"^^xsd:anyURI ]'
TYPED = f'[ a sh:JSValidator ; sh:jsFunctionName "no" ; {LINK} ]'
UNTYPED = f'[ sh:jsFunctionName "no" ; {LINK} ]'
ASK = '[ a sh:SPARQLAskValidator ; sh:ask "ASK { FILTER ($value = 99) }" ]'
SELECT = '[ sh:select "SELECT $this WHERE { $this <http://example.org/p> ?o }" ]'
NODE = "ex:S a sh:NodeShape ; sh:targetNode ex:a ; ex:c 1 ."
PROPERTY = "ex:S a sh:PropertyShape ; sh:targetNode ex:a ; sh:path ex:p ; ex:c 1 ."
# Another JavaScript constraint in use starts the host too.
USED = f'ex:J a sh:NodeShape ; sh:targetNode ex:a ; sh:js [ sh:jsFunctionName "noThis" ; {LINK} ] .'


def shapes():
    found = {}
    for role, query, uses in (
        ("validator", ASK, {"node": NODE, "property": PROPERTY}),
        ("nodeValidator", SELECT, {"node": NODE}),
        ("propertyValidator", SELECT, {"property": PROPERTY}),
    ):
        for kind, shape in uses.items():
            for name, script in {"typed": TYPED, "untyped": UNTYPED}.items():
                found[f"{role} {kind} {name}"] = f"sh:{role} {query}, {script} . {shape}"
                found[f"{role} {kind} {name} first"] = f"sh:{role} {script}, {query} . {shape}"
    for role, shape in {"node": NODE, "property": PROPERTY}.items():
        found[f"{role}Validator in JavaScript, ASK"] = (
            f"sh:{role}Validator {TYPED} ; sh:validator {ASK} . {shape}"
        )
    # Only the one in JavaScript suits the shape: it runs with js=True and is ignored otherwise.
    for role in ("nodeValidator", "validator"):
        found[f"JS only: node, {role}"] = (
            f"sh:propertyValidator {SELECT} ; sh:{role} {TYPED} . {NODE}"
        )
    for role in ("propertyValidator", "validator"):
        found[f"JS only: property, {role}"] = (
            f"sh:nodeValidator {SELECT} ; sh:{role} {TYPED} . {PROPERTY}"
        )
    component = "ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:c ] ; "
    return {name: component + rest for name, rest in found.items()}


SHAPES = shapes()
STARTS = ("nothing", "a function in Python", "JavaScript in use")
HAS_ENGINE = importlib.util.find_spec("pyduktape2") is not None
MODES = [
    (js, advanced)
    for js in ((False, True) if HAS_ENGINE else (False,))
    for advanced in (False, True)
]


def results(name, start, js, advanced, library):
    """How many results the component gives, or the error."""
    text = PREFIXES + SHAPES[name] + (USED if start == "JavaScript in use" else "")
    graph = Graph().parse(data=text.replace("LIBRARY", library), format="turtle")
    if start == "a function in Python":
        graph = pyshacl_turbo.ShapesGraph(graph)
        graph.add_shacl_function("http://example.org/f", lambda _data: Literal(True), [])
    try:
        _, report, _ = pyshacl_turbo.validate(
            Graph().parse(data=DATA, format="turtle"), shacl_graph=graph, js=js, advanced=advanced
        )
    except Exception as error:  # noqa: BLE001
        return f"{type(error).__name__}: {error}"
    components = map(str, report.objects(None, SH.sourceConstraintComponent))
    return sum(component == "http://example.org/C" for component in components)


def all_results(library):
    return {
        f"{name} | {start} | js={js} advanced={advanced}": results(
            name, start, js, advanced, library
        )
        for name in SHAPES
        for start in STARTS
        for js, advanced in MODES
    }


def expected(name):
    return int(not (name.startswith("JS only") and "js=False" in name))


def test_each_component_gives_one_result_in_every_process(tmp_path):
    """The order of a set of RDFLib terms differs between processes."""
    library = tmp_path / "library.js"
    library.write_text(LIBRARY)
    # Here too, not only in the other processes, whose coverage is not measured.
    here = all_results(library.as_uri())
    wrong = {name: result for name, result in here.items() if result != expected(name)}
    for seed in range(20):
        run = subprocess.run(
            [sys.executable, __file__, library.as_uri()],
            env={**os.environ, "PYTHONHASHSEED": str(seed)},
            capture_output=True,
            text=True,
            check=True,
        )
        found = json.loads(run.stdout)
        assert len(found) == len(SHAPES) * len(STARTS) * len(MODES)
        wrong.update({name: result for name, result in found.items() if result != expected(name)})
    assert wrong == {}


@pytest.mark.skipif(not HAS_ENGINE, reason="pyduktape2 has no wheel for this Python")
def test_a_component_in_javascript_only_still_runs(tmp_path):
    library = tmp_path / "library.js"
    library.write_text(LIBRARY)
    text = (
        PREFIXES
        + f"ex:C a sh:ConstraintComponent ; sh:parameter [ sh:path ex:c ] ; sh:validator {TYPED} . "
        + NODE
    )
    _, report, _ = pyshacl_turbo.validate(
        Graph().parse(data=DATA, format="turtle"),
        shacl_graph=Graph().parse(data=text.replace("LIBRARY", library.as_uri()), format="turtle"),
        js=True,
    )
    assert len(list(report.objects(None, SH.sourceConstraintComponent))) == 1


if __name__ == "__main__":
    print(json.dumps(all_results(sys.argv[1])))


def test_thousands_of_shapes_do_not_look_at_each_component_again(monkeypatch):
    """DASH declares many components that have SPARQL, and most shapes need none in JavaScript."""
    asked = []
    needs = ExtensionHost._needs_javascript
    monkeypatch.setattr(
        ExtensionHost,
        "_needs_javascript",
        lambda host, component, kind: asked.append(kind) or needs(host, component, kind),
    )
    text = PREFIXES + SHAPES["JS only: node, nodeValidator"].replace("LIBRARY", "file:///no.js")
    host = ExtensionHost(ShapesGraph(Graph().parse(data=text, format="turtle")))
    monkeypatch.setattr(host, "js", True)
    monkeypatch.setattr(host, "_custom", [])
    for number in range(50):
        host._applicable(URIRef(f"http://example.org/{number}"))
        host._applicable(URIRef("http://example.org/S"))
    assert asked == [False] * len(host.sg.custom_constraints) != []
