"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.29")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:b452ec759dc9a8809ff717743e7fa74d54a0e9ad11f157e6b1f3df7922ab4e97"
WHEELS = {
    "sha256:10b31347d551689e4d8d7008a5262902ad6060eb0e4b4773f010d177aa94c1ea",
    "sha256:46826e8307c8e24181358b4259aff4456e5157fc8917d7f1178cb1d7c3995c1d",
    "sha256:5fcb8dbf5baef8144816198f5b2f877989073f5626cc54996983fc1e48b5dbd1",
    "sha256:d1c392836f5e5b29034752e4c2e69332fce1af5f3eb3e63031b8db4db1c70df7",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.29", role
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
    assert peer["version"] == "0.2.6"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:a793be2d33ba0a8c9239a6c913ce61afb8a3cbb4f978e8d66d2aaf4d632d7fd3"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:4a56ff32423859f1d2b3602f5ee1bb1212c8fbebc4895c9878ad78ead2d79ee1",
    }
