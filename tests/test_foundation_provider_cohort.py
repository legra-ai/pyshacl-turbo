"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.13")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:cfeaa255e049587dce3ea733c9882ccafecdb56a0adf19e1d3a90c33d1e57191"
WHEELS = {
    "sha256:213d004e4d245fe0732b41ffd7055aecc4660ec48b29a3b944862acf8123b625",
    "sha256:b297024251f7dd5581cf76720467bc1aac2f611c303d49b18c0888309a240f44",
    "sha256:b7f1a033ca8f231eec2ced160349a91290b987c566ce7c7dcd81a87b222d4dc8",
    "sha256:feac5c8cc040a89af7a6d191e289b3a89b05a6931ced486c14a1d270a3c3fdc2",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.13", role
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
