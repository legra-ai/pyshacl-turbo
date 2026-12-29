"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.69")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:0c5bde3b3a21f8c64bcd4cc941d26342eed432884ac9d4591bed4ce62b0743c9"
WHEELS = {
    "sha256:a0f55b04387143fdff1dd0ff05a23bb22666754ced392dcdb5588d37ebce9855",
    "sha256:5740505a48b24c57c04cf559972d280f42880d17c1b7607fffaf525d7e70eb97",
    "sha256:45a67fc160d228d298a44ff9c318c986669822e87c28aea009154a4ae64982bf",
    "sha256:0c1ae878babe24dfd81a9529a10eb517ba47277201844799834a1ac9db1a4e68",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.69", role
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
