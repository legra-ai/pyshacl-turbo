"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.51")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:377f56e911cd0c3296f4f9ebc82efc7bf367f029e59c5768ace01b398b245ee8"
WHEELS = {
    "sha256:40571d3f9a420439d1a3af956d634e3c6bc387ed89f1b126a395da6049bc420a",
    "sha256:cfffb6c4e62bfba5b727a5720285838e05e3bf415677104e444c46be6b71d276",
    "sha256:adfa4665e82446330f70eeacb9eafb2f69a62ab3cd12a81450306edd07996b1c",
    "sha256:a1e925d37a45bccabfb20a8756e3314daaaca5653c89cf5c9b155c547e81d5bf",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.51", role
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
