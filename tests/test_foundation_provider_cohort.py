"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.55")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:03d6090d86384f87171882482a71e9d35dbe3fd4c206461b74b966ae4f0a7958"
WHEELS = {
    "sha256:f3d3f5c9c6924395f3e119cdc372ff15510e9148d3f0f7da0a1ead71cdbe7d8f",
    "sha256:81b8c7a43e1e7d04db4a9fbd533a922534446ec9f582d1cd7d2ac71ae88ea1e8",
    "sha256:2b50450ab64a69fb8ad59ecc764ee9ae67475698f00bd17ea709b0bda1fb5978",
    "sha256:3000fe583f35bc9ff59e2936532685cf8162cb2de8f280bbe1fe40e20aa50dbc",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.55", role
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
