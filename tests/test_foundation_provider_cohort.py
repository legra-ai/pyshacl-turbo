"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.87")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:654c7132642c91b8233ef40366906ebda2ae380d58c961a1c7be9cc2c72a262d"
WHEELS = {
    "sha256:19ae6554745974fdeab21fecbb3819772fd1699e1fb2f6d17c665f83d024fc3d",
    "sha256:2d101acfd8792ec1fd1431a6bec5c810cd0253a5d71b1fe8350ce2eb67f46b99",
    "sha256:369fa73029367750b1a71387e85682eef585f2ba0f598fe67adcea08b7e9c380",
    "sha256:8489a85f9e7152201cac7955cafb219d8d26be257978763ae4bd0579afb4f70f",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.87", role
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
    assert peer["version"] == "0.2.16"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:46d55dd1503c9817e718521647b794324b6d4e668b09f4f87f736f0257191f82"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:428f9cedd5761388db85f6a681181d689c074a0d2736368e2f512061a4d7717f",
    }
