"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.17")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:3b3a591f24d9b73d3e0ed5bee4db900ea10976246920da2f254642c8ec62d2ec"
WHEELS = {
    "sha256:00e368dde9b163aa29517857d3f04045828005e48666876587d2c6c6c34b44c8",
    "sha256:1c30426fc0f7cb31e9ca373e262f18ecad463d6b3fd53a6c8307c6f563e9451f",
    "sha256:8a3aca4c579d8e50b0481f4bfb6727b06e57626565e6c6c2aa1a41c644648606",
    "sha256:c3842aa2a1b6234b3c69dce05372bf7adca75fb12e7b85abc01302347379d3a9",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.17", role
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
