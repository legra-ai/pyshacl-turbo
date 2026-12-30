"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.79")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:cf5c70f098214f84a09522029039db57e1bb04afe9989a2a3cf8c921e9bdaf35"
WHEELS = {
    "sha256:4179a8a46ba3fa0e67c10ce0729ba119a44a3025f698a0667d57e86fc10b606a",
    "sha256:88f9914f03f3b7d33852b72f6121286489ce2e3eba96526db5b4aff6a000eeae",
    "sha256:5fe8c5bdb743c5be701eefee76dba2c8caa978fef7070b5da8c15d1206b4a84e",
    "sha256:43bcde35679e02d9451007957d93bb02a219a504697b6ab5175d18b14e3d4426",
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
    assert peer["version"] == "0.2.16"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:46d55dd1503c9817e718521647b794324b6d4e668b09f4f87f736f0257191f82"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:428f9cedd5761388db85f6a681181d689c074a0d2736368e2f512061a4d7717f",
    }
