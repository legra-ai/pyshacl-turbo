"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.90")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:ab2e9f51e311462825e610dfc7a366d2e68abeed9ad19410c0eacdc7ed7ded5e"
WHEELS = {
    "sha256:c64ee1138870860b8a5dcb97d81b1c5ad4ec01d20a1f1841d1207e94f9b04efe",
    "sha256:2b9bfeb79db1b462041c50aac243755ff893aa679b22fe392687c1bac700bcb0",
    "sha256:67dab4966a2e2446de8fed529b04c9560e9388aec4a49b9d22d82910479eb063",
    "sha256:ed5f3b6d862e4dc0c61c1c619eb36366de284924626ba3681539b17c40d561a3",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.90", role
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
