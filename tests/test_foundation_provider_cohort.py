"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.35")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:ecc864bce7a81aa6bcb799c4a8bb1b3eda7f63f93db5fb10aa6ad7d4bd2d5240"
WHEELS = {
    "sha256:4371a2444338e791b5629a7cc952ced552349ba1fe5bda9e5330a800f386bf5c",
    "sha256:44c4cd619d901802170a16bba961b14c3f30f32d42bfaa7b51ea4aa05f3278ff",
    "sha256:af58515f278757a01f9c2fd584062585a4a05c5fa11d937a9ddf24886c687205",
    "sha256:f7cecd8cab8c9e532e9af90fb7f45e867cc1d3ffc6b78f3ca4382f82343eab02",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.35", role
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
    assert peer["version"] == "0.2.8"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:b681f944b95a1fcdf55bf5c3aa1ca272405ad787722bc6ba227a926fc40d9c8f"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:92995a00f2ab994571164d48e11df183ccc650f2cef8a4587389e9f0bd62ff9f",
    }
