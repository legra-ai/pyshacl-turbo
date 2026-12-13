"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.0a67")
# Original published provider artifacts, independently matched to successful CI
# and the engine at 5d8ad63f1cb59db25275b4f60b1d188487e42f36, not candidate overrides.
SDIST = "sha256:ad91189211bf6fc82d3a046ee2700a23fd98c2d9e9dcd0e136c8c4709bab25c6"
WHEELS = {
    "sha256:2b0bb3c7c3ae46c293007647c9d72e91006aea45df769a5a32ff1da97da7b000",
    "sha256:39d49b4aa84b6432ef24055aefe00a35bf51c45675cf57174586279a0c2e1c37",
    "sha256:b10fe295899c2797a4d10197b9570e05765fa8c93f409d70d508b0836b002e53",
    "sha256:cf56c008ae5aab35fe844be7ddb402d0960273cc2de88c40bb6aeb983270b914",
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
        assert str(requirement.specifier) == f"=={PROVIDER}", role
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
    assert peer["version"] == "0.2.0a8"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert peer["sdist"]["hash"] == (
        "sha256:71e9e041040e920c5edb9d2edf16930a091858287e7735d71868fadfe617c1e6"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:401d9fedf9d221228764b81b343370bd75f1b53312b1902ff6fce47309be915c"
    }
