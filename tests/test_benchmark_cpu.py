"""CPU samples cover the operation, excluding setup, observation and cleanup."""

import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]


def suite(name):
    spec = importlib.util.spec_from_file_location(
        "cpu_benchmark_" + name, ROOT / "benchmarks" / (name + ".py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def mock_rss(monkeypatch, module):
    """CPU boundary tests are independent of host RSS capabilities and units."""
    resource = SimpleNamespace(
        RUSAGE_SELF=object(), getrusage=lambda _: SimpleNamespace(ru_maxrss=10)
    )
    monkeypatch.setitem(sys.modules, "resource", resource)
    monkeypatch.setattr(module, "rss_bytes", lambda value, platform: value)


@pytest.mark.parametrize("fixture", [False, True])
def test_cpu_samples_exclude_warmup_setup_observation_and_cleanup(monkeypatch, fixture):
    module = suite("companions")
    mock_rss(monkeypatch, module)
    state = {"cpu": 0, "runs": 0, "closes": 0}

    def run():
        state["cpu"] += 7
        state["runs"] += 1
        return "same result"

    def close():
        state["cpu"] += 2000
        state["closes"] += 1

    def observe(value):
        state["cpu"] += 1000
        return {"value": value}

    def prepare(_job):
        state["cpu"] += 100
        return run, observe

    run.close = close
    monkeypatch.setattr(module, "prepare", prepare)
    monkeypatch.setattr(module.time, "process_time_ns", lambda: state["cpu"])
    job = {"fixture": "literal-type"} if fixture else {}
    result = module.measure_worker(job, 3, "time")
    assert result["samples_cpu_ns"] == [7, 7, 7]
    assert len(result["samples_ns"]) == 3
    assert state["runs"] == 4
    assert state["closes"] == (4 if fixture else 0)
    assert result["stable"]


@pytest.mark.parametrize("fixture", [False, True])
def test_cold_rss_worker_does_not_sample_the_cpu_clock(monkeypatch, fixture):
    module = suite("companions")
    mock_rss(monkeypatch, module)

    def run():
        return "same result"

    run.close = lambda: None
    monkeypatch.setattr(module, "prepare", lambda _job: (run, lambda value: {"value": value}))
    monkeypatch.setattr(
        module.time, "process_time_ns", lambda: pytest.fail("CPU clock used in cold RSS worker")
    )
    job = {"fixture": "literal-type"} if fixture else {}
    result = module.measure_worker(job, 3, "memory")
    assert result["samples_cpu_ns"] == []
    assert result["samples_ns"] == []


@pytest.mark.parametrize("name", ["companions", "releases"])
@pytest.mark.parametrize("backend", ["reference", "turbo_shared"])
@pytest.mark.skipif(
    sys.platform not in {"darwin", "linux"},
    reason="The canonical real cold-RSS worker supports Linux and macOS only",
)
def test_real_fresh_workers_retain_cpu_samples_and_separate_cold_rss(name, backend):
    module = suite(name)
    job = {"backend": backend, "operation": "pipeline_rdfs", "nodes": 3}
    args = (job, 2, 2, 60)
    result = module.measure(sys.executable, *args) if name == "releases" else module.measure(*args)
    assert len(result["samples_cpu_ns"]) == len(result["samples_ns"]) == 2
    assert 0 <= result["min_cpu_ns"] <= result["median_cpu_ns"] <= result["max_cpu_ns"]
    assert len(result["memory_samples"]) == 2
