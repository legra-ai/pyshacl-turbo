"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.1")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:9d7b6ddcf8f7f4c10b906bd47953c7a313fbf5827d59759e9502df52a8e79ab9"
WHEELS = {
    "sha256:5a13c09ac4065e248a2763d4b6df7a48b895b4303bc839080882a85d27956063",
    "sha256:842dcb0c99d7319b42a815e1f58cdd6f2ec80dc236d56c232cc25f41acf1a0b4",
    "sha256:8770c376c71bb506584cef17188d1945b4da8e2f8d1d8a09d9299db6e38123e3",
    "sha256:bd5efcb65c67766a6bdddbe3f2a5f3a092931f3f1287c74881a23956cbf8a5a1",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.1", role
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
    assert peer["version"] == "0.2.0a14"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:d333f23b9de7d8a6ba5c88688593a5b3d8d545394cc2bae4bd12b989de92a114"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:9742f3b61574634161bbb556c4a7daccb24142ec8f53fb82542be96d5e15d2f2",
    }
