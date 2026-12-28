"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.53")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:832b916b30fd39dcf1b08b7dcb9decef5b165f34502af33967e110959994a247"
WHEELS = {
    "sha256:0bdbd2d9812be690faa9259b6caf5e4c6afb621739bf019de9bd5816e593d37e",
    "sha256:231162e20c05ef00081e140130f65758cd152020ad2c056f18a4a5707784a781",
    "sha256:e5048515a7ae2d38c429eed7ef55f062696d9dc7c32f2d8557fc1348f13b8dde",
    "sha256:28ab469dfe8d5e1f3aa6aaaff44dfa2f105b6e171a67f50f9f0747425f03a913",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.53", role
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
