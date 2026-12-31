"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.85")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:606d87373261994f4335aa0b4ecbbe6bd78bedad5d6b416a15b23b2ce247a945"
WHEELS = {
    "sha256:8030138d3b4ee58c21080266981155575a1c045e8705198603053ed1f301b5ec",
    "sha256:85e2b58a198c3f2a4d9ffb15b8540fe43fb5f563ab7d0538d92767d082ee85d3",
    "sha256:9910ef9f93e70f6194792d05f1f19c718c2d0aeb7da418230446253238569b74",
    "sha256:4b0bf1cfecc176e3425326a8e0e9aba3944b59cb00fee1836ebda610007078fa",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.85", role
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
