"""The manual realistic-validation workflow runs exactly the arms and workloads asked for."""

import importlib.util
import json
import os
import subprocess
from pathlib import Path

import pytest
import yaml

# The steps run on ubuntu-24.04 only; Windows' own bash is a WSL launcher.
pytestmark = pytest.mark.skipif(os.name != "posix", reason="POSIX shell workflow steps")

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = yaml.load(
    (ROOT / ".github/workflows/realistic-validation.yml").read_text(), Loader=yaml.BaseLoader
)
INPUTS = WORKFLOW["on"]["workflow_dispatch"]["inputs"]


def harness():
    path = ROOT / "benchmarks/realistic_validation.py"
    spec = importlib.util.spec_from_file_location("realistic_validation", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_step(job, name, tmp_path, **env):
    step = next(s for s in WORKFLOW["jobs"][job]["steps"] if s.get("name") == name)
    return subprocess.run(
        ["bash", "-c", step["run"]],
        env={**os.environ, **env},
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )


def plan(tmp_path, **changes):
    output = tmp_path / "output"
    env = {
        "ARMS": INPUTS["arms"]["default"],
        "WORKLOADS": INPUTS["workloads"]["default"],
        "SPLIT": INPUTS["split"]["default"],
        "GITHUB_OUTPUT": str(output),
        **changes,
    }
    result = run_step("plan", "Plan the jobs", tmp_path, **env)
    if result.returncode:
        assert not output.exists()
        return result
    return json.loads(output.read_text().removeprefix("parts="))


def measured_command(tmp_path, **changes):
    """The measuring step's arguments, recorded by a stand-in for uv."""
    stub = tmp_path / "uv"
    stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@" > "$RUNNER_TEMP/command"\n')
    stub.chmod(0o755)
    env = {
        "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
        "RUNNER_TEMP": str(tmp_path),
        "PROVIDER_VERSION": "0.2.32",
        "FACADE_VERSION": "0.10.41",
        "OWLRL_VERSION": "0.2.7",
        "NODES": INPUTS["nodes"]["default"],
        "REPEATED": INPUTS["repeated"]["default"],
        "ARMS": INPUTS["arms"]["default"],
        "WORKLOADS": INPUTS["workloads"]["default"],
        **changes,
    }
    result = run_step("benchmark", "Measure realistic validation", tmp_path, **env)
    assert result.returncode == 0, result.stderr
    return (tmp_path / "command").read_text().splitlines()


def test_defaults_run_every_workload_and_arm_in_one_job(tmp_path):
    workloads = list(harness().WORKLOADS)
    assert plan(tmp_path) == [
        {"artifact": "realistic-validation", "workloads": " ".join(workloads)}
    ]
    command = measured_command(tmp_path)
    assert "--arms" not in command
    assert "--repeated" in command
    start = command.index("--workloads") + 1
    assert command[start : start + len(workloads)] == workloads


def test_split_gives_each_workload_one_job_with_every_arm(tmp_path):
    workloads = list(harness().WORKLOADS)
    assert plan(tmp_path, SPLIT="true") == [
        {"artifact": f"realistic-validation-{name}", "workloads": name} for name in workloads
    ]
    job = WORKFLOW["jobs"]["benchmark"]
    assert set(job["strategy"]["matrix"]) == {"part"}
    assert job["strategy"]["fail-fast"] == "false"
    upload = next(s for s in job["steps"] if "upload-artifact@" in s.get("uses", ""))
    assert upload["with"]["name"] == "${{ matrix.part.artifact }}"


def test_every_harness_arm_can_be_chosen_and_pyshacl_left_out(tmp_path):
    arms = list(harness().ARMS)
    assert plan(tmp_path, ARMS=" ".join(arms))
    turbo = [arm for arm in arms if arm != "reference"]
    command = measured_command(tmp_path, ARMS=" ".join(turbo), WORKLOADS="paths")
    start = command.index("--arms") + 1
    assert command[start : start + len(turbo)] == turbo
    assert "reference" not in command
    assert command[command.index("--workloads") + 1] == "paths"


@pytest.mark.parametrize(
    "changes",
    [
        {"ARMS": "pyshacl"},
        {"ARMS": "dropin dropin"},
        {"ARMS": "dropin; exit 0"},
        {"WORKLOADS": ""},
        {"WORKLOADS": "core unknown"},
        {"WORKLOADS": "core core"},
        {"WORKLOADS": "$(id)"},
        {"SPLIT": "yes"},
        {"SPLIT": ""},
    ],
)
def test_plan_rejects_unknown_repeated_and_ambiguous_inputs(tmp_path, changes):
    result = plan(tmp_path, **changes)
    assert isinstance(result, subprocess.CompletedProcess)
    assert result.returncode == 1
    assert result.stderr
