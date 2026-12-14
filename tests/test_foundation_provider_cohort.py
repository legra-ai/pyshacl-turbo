"""Original facade metadata must admit the verified shared-foundation provider."""

import tomllib

from packaging.requirements import Requirement
from packaging.version import Version

PROVIDER = Version("0.2.0a68")
# Original published provider artifacts, matched to the PyPI registry
# publication, not candidate overrides.
SDIST = "sha256:3d30996287514c9a1e3177cfa89e6fbd10441ae8028886725c3f8557eee05e6a"
WHEELS = {
    "sha256:2e9fff7c2060b6c168dd2d3f5e812fed7d07a362bef0c0d05cc7d4ad03c6fa42",
    "sha256:38a027329329ae58aa5199f8b60ad6de2b894d058045c6bc12936ffd792f5bd5",
    "sha256:826a7e9ed56542f04934ae00684a9cbbf87b53913f4491eda22157c4db24b719",
    "sha256:61bc39653fda06646450a160b6071ffea1df38edf8bfafedae7ff1f57203c790",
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
    # The signed upstream release bundle at 4042472336ffba53e0e746302a415210e5fe2b87
    # contains the same wheel and sdist bytes as PyPI.
    assert peer["version"] == "0.2.0a10"
    assert peer["source"] == {"registry": "https://pypi.org/simple"}
    assert peer["sdist"]["hash"] == (
        "sha256:b570d1995c2594ceeab0c8ce6bf890b093676aa902e584e8fd633464bbd8d7d0"
    )
    assert {wheel["hash"] for wheel in peer["wheels"]} == {
        "sha256:96797f62969cec1056cfca219cc3b689c1ee9a5ece62ea8466d0fbd0d3e2341e"
    }
