"""The alias-served ``pyshacl`` surface matches pySHACL 0.40.2 (ADR 0049).

``tests/dropin_known_gaps.txt`` lists the remaining differences. It may only
shrink: a new gap fails, and so does a listed gap that has been closed, so the
list always states exactly what is still missing.
"""

from pathlib import Path

import pyshacl
import pytest
from dropin_surface import all_gaps

KNOWN_GAPS = Path(__file__).with_name("dropin_known_gaps.txt")


def known_gaps():
    lines = KNOWN_GAPS.read_text(encoding="utf-8").splitlines()
    return {line for line in lines if line and not line.startswith("#")}


@pytest.mark.needs_original(reason="compares with pySHACL itself")
def test_the_reference_is_the_pinned_pyshacl_release():
    assert pyshacl.__version__ == "0.40.2"
    assert not hasattr(pyshacl, "__turbo__")


def test_no_new_gap_against_pyshacl():
    new = sorted(all_gaps() - known_gaps())
    assert not new, "pyshacl_turbo.compat lost pySHACL 0.40.2 surface:\n" + "\n".join(new)


def test_the_known_gap_list_only_names_open_gaps():
    closed = sorted(known_gaps() - all_gaps())
    assert not closed, "remove closed gaps from dropin_known_gaps.txt:\n" + "\n".join(closed)
