"""``pyshacl.rule_expand_runner``: the RuleExpandRunner class."""

from os import getenv

from pyshacl_turbo_ported.consts import env_truths

from pyshacl_turbo import RuleExpandRunner

# Read at call time by mix_in_ontology, as in pySHACL: set the environment
# variable before import, or assign this attribute, to mix in the whole ontology.
USE_FULL_MIXIN = getenv("PYSHACL_USE_FULL_MIXIN") in env_truths

__all__ = ["USE_FULL_MIXIN", "RuleExpandRunner"]
