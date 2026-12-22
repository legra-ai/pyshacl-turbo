"""Prevent version comparisons from inventing performance equivalence."""

import importlib.util
import json
import sys
from pathlib import Path

import pytest
import yaml


def module():
    path = Path(__file__).resolve().parents[1] / "benchmarks/releases.py"
    spec = importlib.util.spec_from_file_location("release_benchmarks", path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def measured(value, *, stable=True, ns=100):
    return {"observation": value, "stable": stable, "median_ns": ns}


def test_ratios_require_complete_stable_outputs_and_history_parity():
    bench = module()
    left = {
        "closure": {"ordinary": "same", "generalized": []},
        "report": {"graph": "report", "text": "same", "conforms": False},
    }
    right = {**left, "report": {"graph": "report", "text": "different", "conforms": False}}
    assert bench.compare_runs(measured(left), measured(left, ns=50))["speedup"] == 2
    assert bench.compare_runs(measured(left), measured(right))["speedup"] is None
    assert bench.compare_runs(measured(left), measured(left, stable=False))["speedup"] is None
    bench.require_standard_parity(measured(left), measured(right))
    changed = {**right, "report": {"graph": "changed", "text": "same", "conforms": False}}
    with pytest.raises(RuntimeError, match="report"):
        bench.require_standard_parity(measured(left), measured(changed))


def test_version_matrix_rejects_ambiguous_or_missing_products():
    bench = module()
    with pytest.raises(ValueError):
        bench.validate_matrix({"environments": []})
    with pytest.raises(ValueError):
        bench.validate_matrix(
            {
                "environments": [
                    {
                        "id": "reference",
                        "backend": "reference",
                        "requirements": {"rdflib": "==7.6.0"},
                    }
                ]
            }
        )


def test_workers_fail_fast_on_errors_and_timeouts():
    import sys

    bench = module()
    with pytest.raises(RuntimeError, match="failed"):
        bench.command([sys.executable, "-c", "raise SystemExit(7)"], timeout=10)
    with pytest.raises(RuntimeError, match="timeout"):
        bench.command([sys.executable, "-c", "import time; time.sleep(60)"], timeout=0.1)


def test_harness_identity_is_stable_when_started_through_a_symlink(tmp_path, monkeypatch):
    bench = module()
    link = tmp_path / "linked-release.py"
    link.symlink_to(bench.ROOT / "benchmarks/releases.py")
    monkeypatch.setattr(bench, "__file__", str(link))
    hashes = bench.harness_hashes()
    assert set(hashes) == {
        "benchmarks/releases.py",
        "benchmarks/companions.py",
        "benchmarks/inference_fanout.py",
        "benchmarks/fanout_availability.py",
        "tests/upstream_support/process_launch.py",
    }


@pytest.mark.parametrize("no_config", [False, True])
def test_version_environment_does_not_join_or_modify_a_parent_uv_project(
    tmp_path, monkeypatch, no_config
):
    monkeypatch.setenv("UV_PYTHON", sys.executable)
    if no_config:
        monkeypatch.setenv("UV_NO_CONFIG", "1")
    else:
        monkeypatch.delenv("UV_NO_CONFIG", raising=False)
    bench = module()
    parent = tmp_path / "checkout"
    parent.mkdir()
    manifest = '[project]\nname="unrelated-parent"\nversion="0.1.0"\nrequires-python=">=3.13"\n'
    (parent / "pyproject.toml").write_text(manifest)
    env = {
        "id": "python-reference",
        "backend": "reference",
        "requirements": {"rdflib": "==7.6.0", "owlrl": "==7.6.2", "pyshacl": "==0.40.1"},
    }
    executable, installed = bench.setup(env, parent / "output/environments", None, "3.13")
    assert executable.exists()
    assert (parent / "pyproject.toml").read_text() == manifest
    assert not (parent / "uv.lock").exists()
    assert installed["packages"]["rdflib"]["version"] == "7.6.0"


def test_candidate_gate_uses_pinned_baselines_and_keeps_published_health_monitor():
    bench = module()
    root = bench.ROOT
    candidate = json.loads((root / "benchmarks/candidate-releases.json").read_text())
    environments = bench.validate_matrix(candidate)
    assert {env["id"] for env in environments} == {
        "python-reference",
        "turbo-stable-0-2-17",
        "candidate",
    }
    for env in environments:
        if env["id"] != "candidate":
            assert all(pin.startswith("==") for pin in env["requirements"].values())
    published = json.loads((root / "benchmarks/releases.json").read_text())
    bench.validate_matrix(published)
    assert (
        next(env for env in published["environments"] if env["id"] == "latest-published")["backend"]
        == "published"
    )
    assert [
        env for env in published["environments"] if env["id"] != "latest-published"
    ] == environments
    workflow = yaml.safe_load((root / ".github/workflows/shared-pipeline.yml").read_text())
    step = next(
        step
        for step in workflow["jobs"]["benchmark"]["steps"]
        if "benchmarks/releases.py" in step.get("run", "")
    )
    assert (
        step["env"]["BENCHMARK_MATRIX"]
        == "${{ github.event_name == 'schedule' && inputs.revision == '' && 'benchmarks/releases.json' || 'benchmarks/candidate-releases.json' }}"
    )
    assert '--matrix "$BENCHMARK_MATRIX"' in step["run"]
    assert "continue-on-error" not in step


def test_published_health_environment_installs_one_canonical_engine(tmp_path, monkeypatch):
    monkeypatch.setenv("UV_PYTHON", sys.executable)
    for package in ("RDFLIB", "PYSHACL", "OWLRL"):
        monkeypatch.setenv(f"{package}_TURBO_ALIAS", "0")
    bench = module()
    matrix = json.loads((bench.ROOT / "benchmarks/releases.json").read_text())
    published = next(env for env in matrix["environments"] if env["id"] == "latest-published")
    _, installed = bench.setup(published, tmp_path, None, "3.13")
    assert installed["shared_protocols"] == {"dataset": 1, "validation": 1}
    engines = installed["engine_sources"]
    assert engines["dataset"] and engines["dataset"] == engines["validation"]
    assert installed["packages"]["rdflib-turbo"]["native_sha256"]
    assert installed["uv_lock_sha256"]


def test_identity_rejects_different_shared_engines(monkeypatch):
    from importlib import metadata
    from types import SimpleNamespace

    bench = module()
    distributions = [
        SimpleNamespace(metadata={"Name": name}, version="1", files=[], read_text=lambda _: None)
        for name in bench.TURBO
    ]
    monkeypatch.setattr(metadata, "distributions", lambda: distributions)
    monkeypatch.setitem(
        sys.modules,
        "rdflib_turbo",
        SimpleNamespace(
            _native=SimpleNamespace(SHARED_SHACL_PROTOCOL=1, SHACL_ENGINE_FINGERPRINT="dataset")
        ),
    )
    monkeypatch.setitem(
        sys.modules,
        "pyshacl_turbo",
        SimpleNamespace(
            SHARED_DATASET_PROTOCOL=1,
            _native=SimpleNamespace(SHACL_ENGINE_FINGERPRINT="different"),
        ),
    )
    with pytest.raises(RuntimeError, match="different canonical SHACL engine sources"):
        bench.identity()


@pytest.mark.parametrize("platform_name", ["posix", "nt"])
def test_setup_selects_the_native_platform_virtual_environment_interpreter(
    tmp_path, monkeypatch, platform_name
):
    from types import SimpleNamespace

    bench = module()
    monkeypatch.setattr(bench, "os", SimpleNamespace(name=platform_name, environ={}))
    project = tmp_path / "python-reference"
    relative = "Scripts/python.exe" if platform_name == "nt" else "bin/python"
    expected = project / ".venv" / relative
    requirements = {"rdflib": "==7.6.0", "owlrl": "==7.6.2", "pyshacl": "==0.40.1"}
    called = []

    def command(argv, **_):
        called.append(argv)
        if argv[0] == "uv":
            if argv[1] == "init":
                project.mkdir()
                (project / "pyproject.toml").write_text('[project]\nname="unit-environment"\n')
            elif argv[1] == "sync":
                expected.parent.mkdir(parents=True)
                expected.write_text("unit interpreter placeholder")
                (project / "uv.lock").write_text("version = 1\n")
            return ""
        if argv[0] != expected or not expected.is_file():
            raise FileNotFoundError("Virtual environment interpreter has the wrong platform layout")
        assert argv[1:3] == ["-I", "-B"] and argv[-1] == "--identity"
        return json.dumps({"packages": {n: {"version": v[2:]} for n, v in requirements.items()}})

    monkeypatch.setattr(bench, "command", command)
    executable, identity = bench.setup(
        {"id": "python-reference", "backend": "reference", "requirements": requirements},
        tmp_path,
        None,
        "3.13",
    )
    assert executable == expected
    assert called[-1][0] == expected
    assert identity["packages"]["rdflib"]["version"] == "7.6.0"
    assert (
        identity["uv_lock_sha256"]
        == bench.hashlib.sha256((project / "uv.lock").read_bytes()).hexdigest()
    )


def test_phase_jobs_measure_each_product_alone_and_never_as_a_pipeline():
    releases = module()
    jobs = releases.phase_jobs([100])
    assert {job["contract"] for job in jobs} == {"phase"}
    assert {job["mode"] for job in jobs} == set(releases.TURBO)
    assert not any(job["operation"].startswith("pipeline_") for job in jobs)
    assert {job["operation"] for job in jobs} <= set(releases.companions.OPERATIONS)
    releases.require_standard_parity({"observation": {}}, {"observation": {}}, contract="phase")


def test_alias_switch_reaches_only_the_declaring_arm(monkeypatch):
    releases = module()
    monkeypatch.setenv("TURBO_ALIAS", "0")
    on = releases.alias_environment({"aliases": True})
    off = releases.alias_environment({})
    assert {on[name] for name in releases.ALIASES} == {"1"}
    assert {off[name] for name in releases.ALIASES} == {"0"}


def test_matrix_rejects_aliases_on_the_reference_or_as_non_booleans():
    releases = module()
    reference = {
        "id": "python-reference",
        "backend": "reference",
        "requirements": {"rdflib": "==7.6.0", "owlrl": "==7.6.2", "pyshacl": "==0.40.2"},
    }
    turbo = {
        "id": "published-trio",
        "backend": "turbo_shared",
        "requirements": {name: "==0.0.1" for name in releases.TURBO},
    }
    releases.validate_matrix({"schema": 1, "environments": [reference, {**turbo, "aliases": True}]})
    with pytest.raises(ValueError, match="reference"):
        releases.validate_matrix(
            {"schema": 1, "environments": [{**reference, "aliases": True}, turbo]}
        )
    with pytest.raises(TypeError, match="boolean"):
        releases.validate_matrix(
            {"schema": 1, "environments": [reference, {**turbo, "aliases": "1"}]}
        )


def test_alias_switch_is_passed_to_every_measurement_worker(monkeypatch):
    releases = module()
    seen = []

    def fake(arguments, *, timeout=600, env=None):
        seen.append(env["PYSHACL_TURBO_ALIAS"])
        sample = {"observation": {}, "stable": True, "peak_rss_bytes": 1}
        return json.dumps({**sample, "samples_ns": [1], "samples_cpu_ns": [1]})

    monkeypatch.setattr(releases, "command", fake)
    releases.measure("python", {}, 1, 2, 10, aliases=True)
    assert seen == ["1", "1", "1"]
