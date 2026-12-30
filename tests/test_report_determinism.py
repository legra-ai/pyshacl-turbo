"""The same data and shapes give the same report in every process (ADR 0051).

pySHACL keeps ``sh:in`` members in a Python set, so its report changes with
``PYTHONHASHSEED``. Each test here starts fresh processes with different seeds.
"""

import difflib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from divergence_ledger import Ledger, Suite
from pyshacl import validate as reference_validate
from pyshacl_turbo import validate
from rdflib import RDF, SH, BNode, Graph, Literal, URIRef
from report_determinism import CASES, Engine, InputKind

WORKER = Path(__file__).with_name("report_determinism.py")
SEEDS = ("0", "1", "2", "3", "random")
WORKERS = 4


def run(engine: Engine, kind: InputKind, seed: str, *names: str) -> dict[str, dict]:
    process = subprocess.run(
        [sys.executable, str(WORKER), engine, kind, *names],
        env=os.environ
        | {
            "PYTHONHASHSEED": seed,
            "PYTHONIOENCODING": "utf-8",
            "RDFLIB_TURBO_ALIAS": kind.alias,
        },
        check=False,
        capture_output=True,
        encoding="utf-8",
        timeout=300,
    )
    assert process.returncode == 0, process.stderr
    return json.loads(process.stdout)


def first_difference(first: dict, other: dict) -> str:
    """The first changed lines of the text, or of the canonical graph."""
    for left, right in (
        (first["text"].splitlines(), other["text"].splitlines()),
        (first["graph"], other["graph"]),
    ):
        if left != right:
            return "\n".join(list(difflib.unified_diff(left, right, lineterm="", n=1))[:20])
    return f"conforms: {first['conforms']} and {other['conforms']}"


@pytest.fixture(scope="module")
def reports() -> dict[InputKind, list[dict[str, dict]]]:
    """Every case's report per input kind, one process per hash seed."""
    with ThreadPoolExecutor(WORKERS) as pool:
        pending = {
            kind: [pool.submit(run, Engine.TURBO, kind, seed) for seed in SEEDS]
            for kind in InputKind
        }
        return {kind: [job.result() for job in jobs] for kind, jobs in pending.items()}


@pytest.mark.parametrize(
    ("kind", "name"),
    [
        pytest.param(kind, case.name, id=f"{kind}-{case.name}")
        for kind in InputKind
        for case in CASES
        if kind in case.kinds
    ],
)
def test_every_process_gives_the_same_text_and_canonical_graph(reports, kind, name):
    first, *others = (report[name] for report in reports[kind])
    assert not first["conforms"] and "Results (" in first["text"]
    for other in others:
        assert first == other, first_difference(first, other)


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_pyshacl_orders_sh_in_members_differently_in_each_process(reports):
    """The ledger's one report-determinism entry: Turbo prints the shape's own order."""
    with ThreadPoolExecutor(WORKERS) as pool:
        observed = list(
            pool.map(
                lambda seed: run(Engine.PYSHACL, InputKind.RDFLIB_GRAPH, seed, "in")["in"],
                SEEDS[:4],
            )
        )
    turbo = reports[InputKind.RDFLIB_GRAPH][0]["in"]
    members = ["red", "green", "blue", "white", "black"]
    listed = ", ".join(f"'Literal(\"{member}\")'" for member in members)
    assert f"not in list [{listed}]" in turbo["text"]
    assert len({report["text"] for report in observed}) > 1
    assert len({tuple(report["graph"]) for report in observed}) > 1
    for report in observed:
        # Only the order of the members differs.
        assert sorted(report["text"]) == sorted(turbo["text"])
    Ledger.load().reconcile(
        Suite.REPORT_DETERMINISM, {"in"} if any(r != turbo for r in observed) else set()
    )


def test_a_message_placeholder_prints_the_input_blank_node_label():
    """Outside the guarantee: like pySHACL, ``{?value}`` prints the caller's own label."""
    ex = "http://example.org/"
    shape, constraint, focus = URIRef(ex + "S"), BNode(), URIRef(ex + "p")
    shapes, data = Graph(), Graph()
    shapes.add((shape, RDF.type, SH.NodeShape))
    shapes.add((shape, SH.targetNode, focus))
    shapes.add((shape, SH.sparql, constraint))
    shapes.add((constraint, SH.message, Literal("has {?value}")))
    query = f"SELECT $this ?value WHERE {{ $this <{ex}v> ?value }}"
    shapes.add((constraint, SH.select, Literal(query)))
    data.add((focus, URIRef(ex + "v"), BNode("label")))
    for engine in (validate, reference_validate):
        assert "Message: has label\n" in engine(data, shacl_graph=shapes)[2] + "\n"
