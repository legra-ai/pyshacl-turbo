"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.8")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:5247d5acd4d7d88ce273d03af6f92563ef4df99388cd1a0af17ee2435ad611ee"
WHEELS = {
    "sha256:08a6a8fab0cf8bd0ee84c445893e03001f39d25bbc3f561a24037e508d00a92b",
    "sha256:5e6d48361df1dd527b84d3fc5a1126ed6cdf7654565c6372b3e67fa7adf22cb1",
    "sha256:b6b385844719c650b55a89ed4a279eab75e2b9e7c7249413e54ab820601ace81",
    "sha256:d3d1fb80cbde362cd8181fa8d26163bb05d7ad26863533f85a0a384bca4c29ff",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.8", role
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
    assert peer["version"] == "0.2.0a14"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:d333f23b9de7d8a6ba5c88688593a5b3d8d545394cc2bae4bd12b989de92a114"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:9742f3b61574634161bbb556c4a7daccb24142ec8f53fb82542be96d5e15d2f2",
    }
