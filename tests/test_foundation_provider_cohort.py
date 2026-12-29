"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.61")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:6eea5db9fcfcff5bd39642d860bc6e45ec04aeaa1b4cec5ca7d8051e017c79fd"
WHEELS = {
    "sha256:536303c17cd10edadaf62ffea54503cf6cc06e2326f8b8bc524c1ab3d920f544",
    "sha256:6042355c25012308dd18a22e9fd8d4993b786fe68b728e6d7ebf87861e7d6612",
    "sha256:7b57741e3119625ce278ee628c8a03a3c46deaa8d401d7cde403b7519a54f522",
    "sha256:af19fc045adb2ba0b415e1d2d5d96aeb2d67aedf0ffd39ee66457c60b4001704",
}


def test_runtime_and_test_consumers_admit_the_verified_provider(canonical_release_project):
    project = tomllib.loads((canonical_release_project / "pyproject.toml").read_text())["project"]
    roles = {
        "runtime": project["dependencies"],
        "test": project["optional-dependencies"]["test"],
    }
    for role, requirements in roles.items():
        selected = [
            Requirement(value)
            for value in requirements
            if Requirement(value).name == "rdflib-turbo"
        ]
        assert len(selected) == 1, role
        requirement = selected[0]
        assert PROVIDER in requirement.specifier, (
            f"{role} consumer cannot resolve with verified shared foundation {PROVIDER}: {requirement}"
        )
        assert str(requirement.specifier) == "<0.3,>=0.2.61", role
        assert requirement.url is None, "Original release consumers require registry provenance"


def test_locked_provider_is_the_original_tested_publication(canonical_release_project):
    lock = tomllib.loads((canonical_release_project / "uv.lock").read_text())
    selected = [row for row in lock["package"] if row["name"] == "rdflib-turbo"]
    assert len(selected) == 1
    provider = selected[0]
    assert Version(provider["version"]) == PROVIDER
    assert provider["source"] == {"registry": "https://pypi.org/simple"}
    assert provider["sdist"]["hash"] == SDIST
    assert {wheel["hash"] for wheel in provider["wheels"]} == WHEELS


def test_locked_owl_peer_preserves_the_reference_graph_ledger(canonical_release_project):
    """The coverage execution peer includes the isolated OWL alias regression."""
    lock = tomllib.loads((canonical_release_project / "uv.lock").read_text())
    selected = [row for row in lock["package"] if row["name"] == "owlrl-turbo"]
    assert len(selected) == 1
    peer = selected[0]
    assert peer["version"] == "0.2.10"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:e7f79fc0e018b453ea6556c598ed3c298a3a9b9dc2f2cb778785f717442845df"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:0e15109603d4a23a80f6fd749cddebdfdfb5b684d34189f645662ea89d9137ea",
    }
