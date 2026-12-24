"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.30")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:cd59260368312ed337e56c2f5439b87187d724bf6ba1640dfc5ef8cf8c588e6e"
WHEELS = {
    "sha256:1e6961d9a8f9d417f9e6fa004d98f9346c60d23dcfb3cf2a7d88a69400b4051a",
    "sha256:3e4eac93c75d1d59d4dfc42927ecde121a973add442e5b3817549e651d1a2293",
    "sha256:8810ccf439a5a2288f801dc0ef7f6145fab7a0fe1bb87733ab00d818f31117d9",
    "sha256:d47c3d5678137fbec727228423c0165d49a5ae1c0c2e36c342e8efa8cd23b374",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.30", role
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
