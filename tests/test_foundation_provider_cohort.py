"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.32")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:db55a89a1a4545f8135d55f5b590c548b2e54d3867004f27b11bc9720f6df97a"
WHEELS = {
    "sha256:69ef005d48399ba22a23e3f35dd0ef4a342d420fd2666b52ef7dcec627e7a7b7",
    "sha256:7bb580661a63e040f1f4eb7dbd28fb3d1b8a60d4225843b1e69c8bc18bc1fcfe",
    "sha256:9cb4923157cea646a0ab7c7ceaf6a75d484cd70f1fd510e5bf75dac44053541a",
    "sha256:9d4bec77b06f2109008b9f8399fdd288c3885b3358a47795298116f354146c0f",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.32", role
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
    assert peer["version"] == "0.2.6"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:a793be2d33ba0a8c9239a6c913ce61afb8a3cbb4f978e8d66d2aaf4d632d7fd3"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:4a56ff32423859f1d2b3602f5ee1bb1212c8fbebc4895c9878ad78ead2d79ee1",
    }
