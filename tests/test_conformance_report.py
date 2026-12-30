"""Published counts must come from the code that they are about (ADR 0047)."""

import importlib.util
import json
import os
import re
import sys
import tomllib
from collections import Counter
from pathlib import Path

import pytest
from divergence_ledger import Ledger

ROOT = Path(__file__).resolve().parents[1]


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


report = load_script("conformance_report")
contract = load_script("compare_contract")


def pins(root):
    project = tomllib.loads((root / "pyproject.toml").read_text())["project"]
    pinned = {}
    for requirement in project["dependencies"] + project["optional-dependencies"]["test"]:
        if match := re.fullmatch(r"([a-z-]+)(?:\[[a-z]+\])?==(\S+)", requirement):
            pinned[match[1]] = match[2]
    lock = tomllib.loads((root / "uv.lock").read_text())
    pinned["rdflib-turbo"] = next(
        row["version"] for row in lock["package"] if row["name"] == "rdflib-turbo"
    )
    return pinned


CANDIDATE_PROVIDER_MARKER = "PYSHACL_TURBO_CANDIDATE_PROVIDER"


REFRESH = """
docs/direct-contract.json was not measured with this code: {reason}.
Measure again and commit the result:

    export PYSHACL_TURBO_ALIAS=0 RDFLIB_TURBO_ALIAS=0 OWLRL_TURBO_ALIAS=0
    uv run --locked --extra test python scripts/compare_contract.py --repeats 1
    uv run --locked --extra test python scripts/conformance_report.py

Or put direct-contract.json and direct-contract.md from the CI artifact
compatibility-reports (workflow Compatibility of this pull request) in docs/, and
run only the last command.
"""


class DirectContractFreshness:
    """The committed direct contract was measured with this checkout's code and pins.

    The version of the package does not count: a release that changes only tests or
    documents does not make the numbers old (ADR 0047).

    A provider's candidate cohort (rdflib-turbo native coverage) rewrites the
    rdflib-turbo pin to its unpublished build and sets the explicit
    ``PYSHACL_TURBO_CANDIDATE_PROVIDER=1`` marker. The measured provider cannot
    equal that pin, so only the exact provider-version equality is narrowed to
    "a provider is named"; every other assertion stays strict.
    """

    def __init__(self, measured, facade_sha256, pinned, header, *, candidate_provider):
        self.measured = measured
        self.facade_sha256 = facade_sha256
        self.pinned = pinned
        self.header = header
        self.candidate_provider = candidate_provider

    @classmethod
    def committed(cls, environment, root=ROOT):
        return cls(
            json.loads((root / "docs/direct-contract.json").read_text()),
            contract.facade_fingerprint(root / "python"),
            pins(root),
            (root / "docs/direct-contract.md").read_text(encoding="utf-8").splitlines()[2],
            candidate_provider=environment.get(CANDIDATE_PROVIDER_MARKER) == "1",
        )

    def current(self, name, measured, expected):
        reason = f"{name} is {expected}, but the report has {measured}"
        assert measured == expected, REFRESH.format(reason=reason)

    def provider(self):
        measured = self.measured["provider_version"]
        if self.candidate_provider:
            assert re.fullmatch(r"\S+", measured)
        else:
            self.current("rdflib-turbo", measured, self.pinned["rdflib-turbo"])
        return measured

    def check(self):
        measured = self.measured
        self.current("pySHACL", measured["reference_version"], self.pinned["pyshacl"])
        provider = self.provider()
        self.current(
            "the fingerprint of python/", measured.get("facade_sha256"), self.facade_sha256
        )
        assert measured["runtime_authority"]["provider_version"] == provider
        assert measured["runtime_authority"]["facade_version"] == measured["turbo_version"]
        assert self.header == (
            f"Reference: pySHACL {self.pinned['pyshacl']}. Turbo: {measured['turbo_version']}"
            f" with rdflib-turbo {provider}."
        )


@pytest.mark.needs_original(reason="the measurement is made with the originals")
def test_direct_contract_was_measured_with_this_code_and_these_pins():
    DirectContractFreshness.committed(os.environ).check()


@pytest.fixture
def checkout(tmp_path):
    """A small checkout whose committed report was measured with its code."""
    package = tmp_path / "python/pyshacl_turbo"
    package.mkdir(parents=True)
    (package / "__init__.py").write_bytes(b"first\nsecond\n")
    (package / "assets").mkdir()
    (package / "assets/schema.ttl.gz").write_bytes(b"\x1f\x8b\0\r\n")
    (tmp_path / "python/pyshacl_turbo_ported").mkdir()
    (tmp_path / "python/pyshacl_turbo_ported/consts.py").write_bytes(b"ported\n")
    for name in ("pyshacl_turbo_alias.py", "pyshacl_turbo_alias.pth"):
        (tmp_path / "python" / name).write_bytes(b"alias\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "docs").mkdir()
    set_versions(tmp_path)
    measured = {
        "reference_version": "0.40.2",
        "provider_version": "0.2.55",
        "turbo_version": "0.10.8",
        "facade_sha256": contract.facade_fingerprint(tmp_path / "python"),
        "runtime_authority": {"provider_version": "0.2.55", "facade_version": "0.10.8"},
    }
    (tmp_path / "docs/direct-contract.json").write_text(json.dumps(measured))
    (tmp_path / "docs/direct-contract.md").write_text(
        "# Title\n\nReference: pySHACL 0.40.2. Turbo: 0.10.8 with rdflib-turbo 0.2.55.\n"
    )
    return tmp_path


def set_versions(root, version="0.10.8", provider="0.2.55", reference="0.40.2"):
    (root / "pyproject.toml").write_text(
        f'[project]\nversion = "{version}"\ndependencies = []\n'
        f'optional-dependencies.test = ["pyshacl[oxigraph]=={reference}"]\n'
    )
    (root / "uv.lock").write_text(f'[[package]]\nname = "rdflib-turbo"\nversion = "{provider}"\n')


def check(root, **environment):
    DirectContractFreshness.committed(environment, root).check()


@pytest.mark.parametrize("version", ["0.10.8", "0.10.9", "0.10.10", "0.11.0", "2.0.0"])
def test_releases_with_only_tests_changed_do_not_make_the_report_old(checkout, version):
    (checkout / "tests/test_new.py").write_text("changed")
    set_versions(checkout, version)
    check(checkout)


@pytest.mark.parametrize("version", ["0.10.8", "0.10.9"])
@pytest.mark.parametrize(
    "name",
    [
        "pyshacl_turbo/__init__.py",
        "pyshacl_turbo/assets/schema.ttl.gz",
        "pyshacl_turbo/added.py",
        "pyshacl_turbo_ported/consts.py",
        "pyshacl_turbo_alias.py",
        "pyshacl_turbo_alias.pth",
    ],
)
def test_changed_code_needs_a_new_measurement(checkout, name, version):
    set_versions(checkout, version)
    (checkout / "python" / name).write_bytes(b"changed\0")
    with pytest.raises(AssertionError) as failure:
        check(checkout)
    message = str(failure.value)
    assert "the fingerprint of python/ is" in message
    assert "python scripts/compare_contract.py --repeats 1" in message
    assert "python scripts/conformance_report.py" in message
    assert "compatibility-reports" in message


def test_the_message_names_the_artifact_that_ci_uploads():
    workflow = (ROOT / ".github/workflows/compatibility.yml").read_text()
    assert "name: Compatibility\n" in workflow
    assert "name: compatibility-reports\n" in workflow
    assert "/direct-contract.json\n" in workflow
    assert "/direct-contract.md\n" in workflow


def test_a_report_without_a_fingerprint_is_old(checkout):
    path = checkout / "docs/direct-contract.json"
    measured = json.loads(path.read_text())
    del measured["facade_sha256"]
    path.write_text(json.dumps(measured))
    with pytest.raises(AssertionError, match="the report has None"):
        check(checkout)


@pytest.mark.parametrize(
    ("change", "message"),
    [({"provider": "0.2.56"}, "rdflib-turbo is 0.2.56"), ({"reference": "0.41.0"}, "pySHACL is")],
)
def test_changed_pins_need_a_new_measurement(checkout, change, message):
    set_versions(checkout, **change)
    with pytest.raises(AssertionError, match=message):
        check(checkout)


CANDIDATE = {"version": "0.10.8+candidate.fb243de2e60c.6c7b8c4df28d", "provider": "0.2.56"}


def test_candidate_marker_narrows_only_the_provider_pin(checkout):
    set_versions(checkout, **CANDIDATE)
    marker = {CANDIDATE_PROVIDER_MARKER: "1"}
    check(checkout, **marker)
    with pytest.raises(AssertionError, match="rdflib-turbo is"):
        check(checkout)
    set_versions(checkout, **CANDIDATE, reference="0.41.0")
    with pytest.raises(AssertionError, match="pySHACL is"):
        check(checkout, **marker)
    set_versions(checkout, **CANDIDATE)
    (checkout / "python/pyshacl_turbo/__init__.py").write_text("changed")
    with pytest.raises(AssertionError, match="the fingerprint of python/"):
        check(checkout, **marker)


def test_the_report_names_the_versions_that_it_measured(checkout):
    path = checkout / "docs/direct-contract.json"
    original = json.loads(path.read_text())
    for name in ("provider_version", "facade_version"):
        authority = {**original["runtime_authority"], name: "0.0.1"}
        path.write_text(json.dumps({**original, "runtime_authority": authority}))
        with pytest.raises(AssertionError):
            check(checkout)


def test_the_fingerprint_ignores_line_endings_and_generated_files(checkout):
    root = checkout / "python"
    original = contract.facade_fingerprint(root)
    package = root / "pyshacl_turbo"
    (package / "__init__.py").write_bytes(b"first\r\nsecond\r\n")
    (package / "__pycache__").mkdir()
    for name in ("__pycache__/x.txt", "x.pyc", "x.so", "x.dylib", ".DS_Store"):
        (package / name).write_bytes(b"generated")
    (root / "somebody_elses_package").mkdir()
    (root / "somebody_elses_package/x.py").write_bytes(b"installed next to it")
    assert contract.facade_fingerprint(root) == original
    # The bytes of a binary file are not line endings.
    (package / "assets/schema.ttl.gz").write_bytes(b"\x1f\x8b\0\n")
    assert contract.facade_fingerprint(root) != original


def test_the_fingerprint_does_not_depend_on_the_order_of_the_directory(checkout, monkeypatch):
    root = checkout / "python"
    original = contract.facade_fingerprint(root)
    listed = Path.rglob
    monkeypatch.setattr(
        Path, "rglob", lambda path, pattern: sorted(listed(path, pattern), reverse=True)
    )
    assert contract.facade_fingerprint(root) == original


def test_the_fingerprint_is_the_same_on_every_platform(checkout):
    """The exact value, which every operating system and Python version in CI computes."""
    assert contract.facade_fingerprint(checkout / "python") == (
        "588f78b6a06220e9f33947ec2c2154b9bfa83b596328e977768e3dc7d969e4c6"
    )


def test_the_fingerprint_covers_moved_and_missing_files(checkout):
    root = checkout / "python"
    original = contract.facade_fingerprint(root)
    package = root / "pyshacl_turbo"
    (package / "__init__.py").rename(package / "moved.py")
    assert contract.facade_fingerprint(root) != original
    (root / "pyshacl_turbo_alias.pth").unlink()
    with pytest.raises(FileNotFoundError):
        contract.facade_fingerprint(root)


def test_the_fingerprint_covers_everything_that_the_wheel_installs():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())
    wheel = project["tool"]["hatch"]["build"]["targets"]["wheel"]
    installed = {Path(name).name for name in wheel["packages"]}
    installed |= set(wheel["force-include"].values())
    assert installed == set(contract.FACADE_MEMBERS)


@pytest.mark.parametrize(("value", "candidate"), [("1", True), ("0", False), (None, False)])
def test_candidate_marker_is_explicit(value, candidate):
    environment = {} if value is None else {CANDIDATE_PROVIDER_MARKER: value}
    assert DirectContractFreshness.committed(environment).candidate_provider is candidate


def test_direct_contract_counts_and_markdown_do_not_drift():
    measured = json.loads((ROOT / "docs/direct-contract.json").read_text())
    assert measured["summary"] == dict(Counter(row["status"] for row in measured["cases"]))
    rendered = contract.markdown(measured, Ledger.load())
    assert (ROOT / "docs/direct-contract.md").read_text(encoding="utf-8") == rendered
    assert f"Outcomes: {measured['summary']}." in rendered


@pytest.mark.needs_original(reason="the measurement is made with the originals")
def test_committed_counts_and_readme_match_a_fresh_measurement():
    committed = json.loads(report.SUMMARY.read_text())
    assert report.collect() == committed
    readme = report.README.read_text(encoding="utf-8")
    assert report.readme_section(readme) == report.render(committed)


def test_readme_section_replacement_is_exact():
    text = f"before\n{report.BEGIN}\nold\n{report.END}\nafter\n"
    assert report.readme_section(text) == f"{report.BEGIN}\nold\n{report.END}"
