"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.0a71")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:32e42bb5229550b54d227612ac228a9f4031adab09cb451668ccaaa329ac919b"
WHEELS = {
    "sha256:3326d84a9a04b1702d1f274d6c6c6d0896305c4120e314381d0d03588ae0a40c",
    "sha256:82d24c9e2f4f4084b766b7d09b1bda3a56a75c3dd8e22536a8b516be8115835e",
    "sha256:bb0d5140ebcacd3505f50b682b593aab9204ec5090003d6076de9237e5db7f65",
    "sha256:d2fe492a4ffb1c17f4f0df22aa78e7ec540d669c7f98bd62c5a76aae18e39ca4",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.0a71", role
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
    assert peer["version"] == "0.2.0a13"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:ad74adb90fe20f80af0f92a2e5d81ee9e3fbf8b6f28c4b6838efaf8e0edf34ff"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:7c6ff6620c4cc6359f1d0c608d4fadfa8080d9163204d1184ee40b42386daf31",
    }
