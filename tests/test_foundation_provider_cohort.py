"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.10")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:0cee9877d416c9da20b4c5ce36be8ea96484b220140aa5e5dbdb608300f656d0"
WHEELS = {
    "sha256:0f2207f3753bce4506654edcc03d00e1b5c0a2a06037dccf367eb1daa092b9d5",
    "sha256:346ab138e33578dfbfb492b095ebce8602775da07ea45f5fcdd52f615e9a47c2",
    "sha256:4a9df2c9efb58be676a97568979b01fbac586513f18caa3b4bbe03bc01a548df",
    "sha256:90f34128f1a4fde1f0a621e57d687901179be03e1ff6b48090dbd366365238ef",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.10", role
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
