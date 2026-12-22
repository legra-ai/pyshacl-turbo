"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.24")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:5db7697b40179f7536f59e963079e080cea2019594c41aba3c568d0c1ba3e686"
WHEELS = {
    "sha256:125b9dd51905df3b7a4783585353287dd7951b1e3ea1c422b03f22fbbd8afef7",
    "sha256:a8b37b69a84c1012a967866f004340cf89d32746b75e359e977cab63a61f8a29",
    "sha256:dcfa88d720ada585cead49cdd186686974392bf093cada886eed25fe0d83b8c7",
    "sha256:e88ab5d81efe96f5eb1d801727a2454061047a5d3ed4e5e383029045bdd72fd5",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.24", role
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
