"""Pure façade workflows delegate Rust authority without dropping native gates."""

import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
import yaml
from packaging.requirements import Requirement
from packaging.version import Version

ROOT = Path(__file__).resolve().parents[1]
# Published Native20's full Ubuntu verification job budgets 90 minutes, unlike
# its collector-only job's 25; source authority is the original D269 sdist.
NATIVE20_FULL_UBUNTU_VERIFICATION_MINUTES = 90


def workflow(name):
    return yaml.safe_load((ROOT / ".github/workflows" / name).read_text())


def test_combined_coverage_and_owner_gates_use_the_full_verification_budget(tmp_path):
    spec = importlib.util.spec_from_file_location("owner_gates", ROOT / "scripts/owner_gates.py")
    owner_gates = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(owner_gates)
    (tmp_path / "rust-toolchain.toml").write_text('[toolchain]\nchannel="1.99.1"\n')
    families = dict(
        owner_gates.commands(tmp_path, "coverage", yaml_authority=tmp_path / "yaml-inputs.json")
    )
    assert set(families) == {
        "format",
        "clippy",
        "metadata",
        "datatype",
        "evaluator",
        "dataset",
        "storage",
        "allocation",
    }
    job = workflow("native-coverage.yml")["jobs"]["coverage"]
    delegation = [
        step["run"] for step in job["steps"] if "scripts/owner_driver.py" in step.get("run", "")
    ]
    assert len(delegation) == 1 and "--gate coverage" in delegation[0]
    # This delegates collector + the eight families above + API documentation,
    # whose sequence is exercised by test_owner_driver, not collector-only work.
    assert job["timeout-minutes"] == NATIVE20_FULL_UBUNTU_VERIFICATION_MINUTES


@pytest.mark.parametrize(
    "name,job,gate",
    [("native-coverage.yml", "coverage", "coverage"), ("regex.yml", "regex", "regex")],
)
def test_native_workflows_build_original_pure_wheel_and_delegate_owner(name, job, gate):
    steps = workflow(name)["jobs"][job]["steps"]
    commands = "\n".join(step.get("run", "") for step in steps)
    assert 'uv build --sdist --out-dir "$RUNNER_TEMP/facade-dist"' in commands
    assert (
        'uv build --wheel --out-dir "$RUNNER_TEMP/facade-wheel" "$RUNNER_TEMP"/facade-dist/*.tar.gz'
        in commands
    )
    assert "python -B scripts/owner_driver.py" in commands
    assert f"--gate {gate}" in commands
    assert '--facade-source "$GITHUB_WORKSPACE"' in commands
    assert '--facade-wheel "$RUNNER_TEMP"/facade-wheel/*-py3-none-any.whl' in commands
    assert "cargo doc" not in commands
    assert "scripts/native_coverage.py" not in commands
    assert "make test-regex" not in commands
    assert sum(
        "cargo-llvm-cov --version 0.9.1 --locked" in step.get("run", "") for step in steps
    ) == (gate == "coverage")


def test_coverage_artifacts_come_from_verified_provider_output():
    steps = workflow("native-coverage.yml")["jobs"]["coverage"]["steps"]
    uploads = {
        step["with"]["name"]: step
        for step in steps
        if step.get("uses", "").startswith("actions/upload-artifact@")
    }
    assert (
        uploads["native-rust-coverage"]["with"]["path"]
        == "${{ runner.temp }}/native-owner/native-coverage/"
    )
    assert (
        uploads["rust-api-documentation"]["with"]["path"]
        == "${{ runner.temp }}/native-owner/rustdoc/doc/"
    )
    assert (
        uploads["native-owner-authority"]["with"]["path"]
        == "${{ runner.temp }}/native-owner/*.json"
    )
    assert uploads["native-owner-authority"]["if"] == "always()"


def test_primary_verify_accepts_one_original_wheel_on_all_runtime_operating_systems():
    verify = workflow("ci.yml")["jobs"]["verify"]
    assert set(verify["needs"]) == {"prepare", "wheels"}
    assert {entry["os"] for entry in verify["strategy"]["matrix"]["include"]} == {
        "ubuntu-latest",
        "macos-latest",
        "windows-latest",
    }
    steps = verify["steps"]
    assert any(
        step.get("uses", "").startswith("actions/download-artifact@")
        and step["with"]["name"] == "release-wheel"
        for step in steps
    )
    commands = "\n".join(step.get("run", "") for step in steps)
    assert "python -B scripts/provider_validation.py" in commands
    assert "--facade-wheel dist/*-py3-none-any.whl" in commands
    assert "make dev" not in commands
    assert "make check" not in commands
    assert "cargo test" not in commands
    assert "test-sparql-evaluator" not in commands


def test_incapable_registry_provider_fails_before_llvm_tool_compilation():
    steps = workflow("native-coverage.yml")["jobs"]["coverage"]["steps"]
    capability = next(
        i for i, step in enumerate(steps) if "scripts/check_registry_pair.py" in step.get("run", "")
    )
    installation = next(
        i for i, step in enumerate(steps) if "cargo install cargo-llvm-cov" in step.get("run", "")
    )
    assert capability < installation


def test_pure_prepare_and_sdist_jobs_do_not_install_a_facade_rust_toolchain():
    document = workflow("ci.yml")
    for name in ("prepare", "sdist"):
        assert not any(
            "rust-toolchain" in step.get("uses", "") for step in document["jobs"][name]["steps"]
        )
    native = workflow("native-coverage.yml")["jobs"]["coverage"]
    assert any(step.get("with", {}).get("toolchain") == "1.99.1" for step in native["steps"])


def test_active_workflows_use_the_current_uv_toolchain():
    selected = []
    for path in sorted((ROOT / ".github/workflows").glob("*.yml")):
        document = yaml.safe_load(path.read_text())
        for job in document["jobs"].values():
            for step in job.get("steps", []):
                if step.get("uses", "").startswith("astral-sh/setup-uv@"):
                    selected.append((path.name, step))
                    reference = re.fullmatch(r"astral-sh/setup-uv@v(10\.\d+\.\d+)", step["uses"])
                    assert reference is not None
                    assert Version(reference[1]) >= Version("10.3.3")
                    assert step["with"]["version"] == "0.13.7"
    assert selected
    assert len({step["uses"] for _, step in selected}) == 1


@pytest.mark.parametrize(
    "action,accepted",
    [
        ("v10.3.3", True),
        ("v10.4.0", True),
        ("v10.5.1", True),
        ("v10.3.2", False),
        ("v9.0.0", False),
        ("v11.0.0", False),
        ("v10", False),
        ("main", False),
    ],
)
def test_uv_workflow_policy_allows_supported_pinned_updates(
    tmp_path, monkeypatch, action, accepted
):
    workflows = tmp_path / ".github/workflows"
    workflows.mkdir(parents=True)
    (workflows / "ci.yml").write_text(
        yaml.safe_dump(
            {
                "jobs": {
                    "verify": {
                        "steps": [
                            {
                                "uses": f"astral-sh/setup-uv@{action}",
                                "with": {"version": "0.13.7"},
                            }
                        ]
                    }
                }
            }
        )
    )
    monkeypatch.setattr(sys.modules[__name__], "ROOT", tmp_path)
    if accepted:
        test_active_workflows_use_the_current_uv_toolchain()
    else:
        with pytest.raises(AssertionError):
            test_active_workflows_use_the_current_uv_toolchain()


def test_declared_pytest_supports_the_runners_explicit_long_id_api(tmp_path):
    requirements = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"][
        "optional-dependencies"
    ]["test"]
    requirement = next(
        Requirement(value) for value in requirements if Requirement(value).name == "pytest"
    )
    assert (
        "parametrize_long_str_id_strategy=legacy" in (ROOT / "scripts/run_upstream.py").read_text()
    )
    assert "9.1.1" not in requirement.specifier
    assert "9.2.0" in requirement.specifier
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    selected = next(
        package["version"] for package in lock["package"] if package["name"] == "pytest"
    )
    assert selected in requirement.specifier
    # A frozen native provider can host this test with its own pytest version.
    # Exercise the consumer's declared tool in its separate locked authority.
    project = tmp_path / "pytest-api"
    environment = {
        key: value
        for key, value in os.environ.items()
        if key
        not in {"VIRTUAL_ENV", "PYTHONPATH", "PYTHONHOME", "UV_PROJECT", "UV_PROJECT_ENVIRONMENT"}
    }

    def run(arguments):
        result = subprocess.run(
            arguments, env=environment, capture_output=True, text=True, timeout=120, check=False
        )
        assert result.returncode == 0, (arguments, result.stdout, result.stderr)
        return result.stdout

    run(
        [
            "uv",
            "init",
            "--bare",
            "--no-workspace",
            "--vcs",
            "none",
            "--python",
            sys.executable,
            str(project),
        ]
    )
    run(
        [
            "uv",
            "add",
            "--project",
            str(project),
            "--python",
            sys.executable,
            "--no-build",
            "pytest==" + selected,
        ]
    )
    code = """import json, pytest
config = pytest.Config.fromdictargs({}, ['-o', 'parametrize_long_str_id_strategy=legacy'])
try:
    print(json.dumps({'version': pytest.__version__, 'strategy': config.getini('parametrize_long_str_id_strategy')}))
finally:
    config._ensure_unconfigure()
"""
    output = run(
        [
            "uv",
            "--directory",
            str(project),
            "run",
            "--project",
            str(project),
            "--locked",
            "--no-sync",
            "--no-build",
            "--python",
            sys.executable,
            "python",
            "-I",
            "-B",
            "-c",
            code,
        ]
    )
    assert json.loads(output) == {"version": selected, "strategy": "legacy"}
    print("Consumer pytest API authority:", output.strip())


def test_the_release_writer_creates_and_publishes_the_github_release():
    """GITHUB_TOKEN cannot release a commit whose workflow files differ from main's."""
    steps = workflow("ci.yml")["jobs"]["publish"]["steps"]
    writer = next(i for i, step in enumerate(steps) if step.get("id") == "writer")
    release = next(
        i
        for i, step in enumerate(steps)
        if step.get("uses", "").startswith("softprops/action-gh-release@")
    )
    assert writer < release
    assert steps[writer]["with"]["permission-contents"] == "write"
    assert steps[writer]["with"]["permission-workflows"] == "write"
    assert steps[release]["with"]["token"] == "${{ steps.writer.outputs.token }}"
    publication = next(step for step in steps if "--draft=false" in step.get("run", ""))
    assert publication["env"]["GH_TOKEN"] == "${{ steps.writer.outputs.token }}"


def test_release_metadata_check_uses_project_locked_twine():
    commands = [
        step.get("run", "")
        for job in workflow("ci.yml")["jobs"].values()
        for step in job.get("steps", [])
    ]
    assert (
        "uv --project tools/packaging run --locked --only-group packaging twine check --strict dist/*"
        in commands
    )
    assert not any("uv tool run" in command for command in commands)
    import tomllib

    manifest = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert manifest["dependency-groups"]["packaging"] == ["twine==7.0.0"]


def test_companion_test_dependency_accepts_only_stable_maintenance():
    requirements = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"][
        "optional-dependencies"
    ]["test"]
    requirement = next(
        Requirement(value) for value in requirements if Requirement(value).name == "owlrl-turbo"
    )
    for supported in ("0.2.10", "0.2.11"):
        assert requirement.specifier.contains(supported, prereleases=True)
    for unsupported in ("0.2.0a15", "0.2.9", "0.3.0"):
        assert not requirement.specifier.contains(unsupported, prereleases=True)
