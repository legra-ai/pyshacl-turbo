"""Pooling rounds of the realistic benchmark keeps every sample and never mixes versions."""

import copy
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location(
    "realistic_validation", ROOT / "benchmarks/realistic_validation.py"
)
bench = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bench)


def arm(*milliseconds):
    samples = [value * 1_000_000 for value in milliseconds]
    value = {
        "samples_ns": list(samples),
        "samples_cpu_ns": list(samples),
        "phases_ns": [],
        "loads": [[[1, 1, 1], [1, 1, 1]]],
        "peak_rss_bytes": 1,
        "observation": {"conforms": True, "results": 0, "structure": "s", "graph": "g"},
    }
    bench.summarise(value)
    return value


def report(parity, reference, native):
    return {
        "date": "2026-12-21",
        "source_revision": "r",
        "harness_sha256": {},
        "platform": "p",
        "python": "3",
        "packages": {"turbo": {"rdflib-turbo": "1"}},
        "runs": [
            {
                "workload": "core",
                "nodes": 1000,
                "violating": False,
                "arms": {"reference": reference, "native": native},
                "comparisons": {"native": 0},
                "parity": {"native": parity},
            }
        ],
    }


def test_pool_keeps_every_sample_and_the_weakest_parity():
    merged = bench.pool(
        [report("full", arm(100, 100), arm(10)), report("messages", arm(400), arm(20, 30))]
    )
    row = merged["runs"][0]
    assert row["arms"]["native"]["median_cpu_ms"] == 20
    assert len(row["arms"]["reference"]["samples_cpu_ns"]) == 3
    assert row["parity"]["native"] == "messages"
    assert row["comparisons"]["native"] == 5
    assert "5.0× †" in bench.render_table(merged, "median_cpu_ms")


def test_pool_rejects_other_versions_and_changed_reports():
    first = report("full", arm(100), arm(10))
    other = copy.deepcopy(first)
    other["packages"]["turbo"]["rdflib-turbo"] = "2"
    with pytest.raises(ValueError, match="never mixed"):
        bench.pool([first, other])
    changed = copy.deepcopy(first)
    changed["runs"][0]["arms"]["native"]["observation"]["results"] = 1
    with pytest.raises(ValueError, match="Report changed"):
        bench.pool([first, changed])


def test_a_differing_report_never_gets_a_speedup():
    row = report("differs", arm(100), arm(10))
    assert "report differs" in bench.render_table(row, "median_cpu_ms")
    assert "10.0×" not in bench.render_changes(row, row)
