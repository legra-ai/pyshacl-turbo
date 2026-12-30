"""Release assertions use original metadata, independently of candidate runtime bindings."""

import importlib.util
import os
import sys
from pathlib import Path

import pytest

# Differential tests compare pyshacl-turbo with the pinned reference pySHACL, so
# `import pyshacl` must load the reference, not the start-up alias (ADR 0049).
# The alias finder reads the switch on every lookup; subprocesses inherit it.
# Reference graphs and the reference OWL-RL are ordinary too: rdflib-turbo ADR 0081 and
# owlrl-turbo ADR 0014 would otherwise serve `rdflib.Graph()` and `import owlrl` from Turbo.
# A new installation has all three aliases on. TEST_WITH_ALIASES=1 runs the tests that way,
# without those that need an original.
WITH_ALIASES = os.environ.get("TEST_WITH_ALIASES") == "1"
for _name in ("PYSHACL_TURBO_ALIAS", "RDFLIB_TURBO_ALIAS", "OWLRL_TURBO_ALIAS"):
    if WITH_ALIASES:
        os.environ.pop(_name, None)
    else:
        os.environ[_name] = "0"


def pytest_collection_modifyitems(items):
    """Leave out the tests that need an original package if the aliases take its place."""
    for item in items:
        for marker in item.iter_markers("needs_original"):
            reason = marker.kwargs.get("reason")
            if marker.args or set(marker.kwargs) != {"reason"} or not str(reason).strip():
                raise pytest.UsageError(f'{item.nodeid}: needs_original needs reason="..."')
            if WITH_ALIASES:
                item.add_marker(pytest.mark.skip(reason=f"needs an original: {reason}"))


@pytest.fixture
def canonical_release_project(tmp_path):
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location(
        "release_project_inputs", root / "scripts/release_project_inputs.py"
    )
    authority = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(authority)
    # The existing reader verifies the complete original archive, extracted
    # inventory and immutable Git base. Candidate overrides are never releases.
    metadata = authority.read_release_metadata(root, os.environ)
    for name, body in metadata.items():
        (tmp_path / name).write_bytes(body)
    return tmp_path


@pytest.fixture
def without_http_components(monkeypatch):
    """Hide Sanic, as in an installation without the http extra."""
    monkeypatch.setitem(sys.modules, "sanic", None)
    for name in ("pyshacl_turbo.compat.sh_http", "pyshacl_turbo_ported.sh_http"):
        monkeypatch.delitem(sys.modules, name, raising=False)
