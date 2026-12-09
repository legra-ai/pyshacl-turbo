"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.0a62")
# Original published provider artifacts, independently matched to successful CI
# and source32bb9c351c7fbedd188d8ff19264aae0c29a6bb4, not candidate overrides.
SDIST = "sha256:194ddc4abf8ff0c7bf8d40d90fd77396203354476be6d72d361b3baa5a5530d1"
WHEELS = {
    "sha256:4ccec43f6bee6276a98bbb33d09ed3cb3c249afb1c2c0b4d124ac0782ffbe8e1",
    "sha256:14638b48b3f55327f2ef5777e3c9401ad348a5c6745a20f3107ec607752538c6",
    "sha256:81e66ad782c1ea1212d9dbb6fb1c8af17fe43bb67275319c31992608ad9f527c",
    "sha256:9dec03404e8909ee1bb4240a9d000ad25f6d07cb838d0f818f1d42008893c734",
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
