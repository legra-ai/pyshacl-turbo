"""Keep the fresh published comparison separate from candidate and release gates."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def workflow():
    return yaml.load(
        (ROOT / ".github/workflows/published-comparison.yml").read_text(),
        Loader=yaml.BaseLoader,
    )


def select_cohort(tmp_path, **changes):
    step = next(
        step
        for step in workflow()["jobs"]["benchmark"]["steps"]
        if step.get("name") == "Select exact published cohort"
    )
    body = step["run"].split("<<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]
    env = {
        **os.environ,
        "RUNNER_TEMP": str(tmp_path),
        "PROVIDER_VERSION": "0.2.19",
        "FACADE_VERSION": "0.10.35",
        "OWLRL_VERSION": "0.2.6",
        "TURBO_ALIASES": "false",
        **changes,
    }
    return subprocess.run(
        [sys.executable, "-c", body], env=env, capture_output=True, text=True, check=False
    )


def test_published_comparison_is_manual_read_only_and_registry_only():
    data = workflow()
    assert set(data["on"]) == {"workflow_dispatch"}
    assert data["permissions"] == {"contents": "read"}
    assert data["defaults"]["run"]["shell"] == "bash {0}"
    assert set(data["jobs"]) == {"benchmark"}
    job = data["jobs"]["benchmark"]
    assert job["runs-on"] == "ubuntu-24.04"
    setup = next(step for step in job["steps"] if "setup-uv@" in step.get("uses", ""))
    assert setup["with"]["version"] == "0.13.7"
    assert job["env"]["UV_NO_BUILD"] == "1"
    for alias in ("RDFLIB_TURBO_ALIAS", "PYSHACL_TURBO_ALIAS", "OWLRL_TURBO_ALIAS"):
        assert job["env"][alias] == "0"
    measure = next(step for step in job["steps"] if step.get("name") == "Measure published trio")
    assert "benchmarks/releases.py" in measure["run"]
    assert "--python 3.15.2" in measure["run"]
    assert "--nodes 100 1000 10000 --repeats 7 --memory-repeats 3" in measure["run"]
    assert "--candidate-wheels" not in measure["run"]
    assert data["on"]["workflow_dispatch"]["inputs"]["scope"]["default"] == "pipeline"
    assert measure["env"]["COMPARISON_SCOPE"] == "${{ inputs.scope }}"
    assert "phases) scope_arguments=(--phases) ;;" in measure["run"]
    assert "--integration-tests" not in measure["run"]
    aliases = data["on"]["workflow_dispatch"]["inputs"]["turbo_aliases"]
    assert (aliases["type"], aliases["default"]) == ("boolean", "false")
    cohort = next(s for s in job["steps"] if s.get("name") == "Select exact published cohort")
    assert cohort["env"]["TURBO_ALIASES"] == "${{ inputs.turbo_aliases }}"
    upload = next(step for step in job["steps"] if "upload-artifact@" in step.get("uses", ""))
    assert upload["if"] == "always()"
    assert "locks/" in upload["with"]["path"]
    assert "environments/" not in upload["with"]["path"]
    assert upload["with"]["if-no-files-found"] == "error"


def test_actual_cohort_selector_retains_exact_reference_and_shared_versions(tmp_path):
    result = select_cohort(tmp_path)
    assert result.returncode == 0, result.stderr
    data = json.loads((tmp_path / "published-matrix.json").read_text())
    reference, turbo = data["environments"]
    assert reference == {
        "id": "python-reference",
        "backend": "reference",
        "requirements": {"rdflib": "==7.6.0", "owlrl": "==7.6.2", "pyshacl": "==0.40.2"},
    }
    assert turbo["backend"] == "turbo_shared"
    assert turbo.pop("aliases") is False
    assert turbo["requirements"] == {
        "rdflib": "==7.6.0",
        "rdflib-turbo": "==0.2.19",
        "owlrl-turbo": "==0.2.6",
        "pyshacl-turbo": "==0.10.35",
    }


@pytest.mark.parametrize("value", [">=0.10.15", "file:///tmp/test.whl", "0.10.15; exit 0", ""])
def test_actual_cohort_selector_rejects_ranges_paths_and_commands(tmp_path, value):
    result = select_cohort(tmp_path, FACADE_VERSION=value)
    assert result.returncode != 0
    assert not (tmp_path / "published-matrix.json").exists()


def test_actual_cohort_selector_enables_aliases_only_on_the_turbo_arm(tmp_path):
    result = select_cohort(tmp_path, TURBO_ALIASES="true")
    assert result.returncode == 0, result.stderr
    reference, turbo = json.loads((tmp_path / "published-matrix.json").read_text())["environments"]
    assert "aliases" not in reference
    assert turbo["aliases"] is True


@pytest.mark.parametrize("value", ["", "1", "yes", "True"])
def test_actual_cohort_selector_rejects_ambiguous_alias_switches(tmp_path, value):
    result = select_cohort(tmp_path, TURBO_ALIASES=value)
    assert result.returncode != 0
    assert not (tmp_path / "published-matrix.json").exists()
