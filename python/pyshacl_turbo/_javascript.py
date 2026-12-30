"""Whether SHACL-JS can run, and what it needs."""

import importlib.util
import warnings


def _installed():
    return importlib.util.find_spec("pyduktape2") is not None


def javascript_available(stacklevel=3):
    """Whether SHACL-JS can run: pySHACL's ``js`` extra needs pyduktape2."""
    if _installed():
        return True
    warnings.warn(
        Warning('Extra "js" is not satisfied because requirement pyduktape2 is not installed.'),
        stacklevel=stacklevel,
    )
    return False


def javascript_needs():
    """What the user has to do to run JavaScript."""
    needs = "JavaScript runs only with js=True"
    return needs if _installed() else f"{needs} and the package pyduktape2, which is not installed"
