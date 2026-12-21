"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.14")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:d184013c62ce9f89f69acfb8a3cbbb35c794917733070f6a8bd8913a8c83a4ef"
WHEELS = {
    "sha256:254e3b366587e8b5db9fa0c56b31d9754a8439f2649b7e8509db6a4949c39b2a",
    "sha256:63639721abc8d7157c49034d1c0beb66aeb583fc2bc4ab6d7b8c99851a7823ac",
    "sha256:9f8ff56970d0f6c443377bad6d2f52fac348e873be7083e8c658092d94e58f5a",
    "sha256:f47d4d720c925686ef519e78203453d94d779403e31af6c1672a6365361a93ec",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.14", role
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
    assert peer["version"] == "0.2.2"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:3ae1123b76107d98e34ea90a587f99576225eb6e9e26045d207c12fa69e14743"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:b3d7a385b57a2339e3af1ea77564b4f995660284c2b9e39e696c11040f8fe898",
    }
