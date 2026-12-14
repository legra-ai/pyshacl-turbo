"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.0a69")
# Exact original published registry artifacts; candidate overrides are excluded.
SDIST = "sha256:eeaa352eef11b5007d9210b2d6c6c4aa533b5267e76d936f2f6617e27c188109"
WHEELS = {
    "sha256:4a8b0c702550c330a2336c27a1193afaee099d3941edc833c9fedbc3abd91a7d",
    "sha256:5cf42d9ff2b8079ebdd4730c9e9a39249123846a6eb767f97eff2207b6b0644e",
    "sha256:8b661bd150a9787d7f03fabe362860e73870850afd143a4c4f32477ec974486c",
    "sha256:911efdcc3829da903205af193e3e85997dbc356a5dcc6a3dc18f91d6448cad95",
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
        assert str(requirement.specifier) == "<0.3,>=0.2.0a69", role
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
    assert peer["version"] == "0.2.0a13"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert (
        peer["sdist"]["hash"]
        == "sha256:ad74adb90fe20f80af0f92a2e5d81ee9e3fbf8b6f28c4b6838efaf8e0edf34ff"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:7c6ff6620c4cc6359f1d0c608d4fadfa8080d9163204d1184ee40b42386daf31",
    }
