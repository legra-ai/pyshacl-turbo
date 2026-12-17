# Ported from pySHACL 0.40.2, pyshacl/inference/__init__.py.
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
from pyshacl_turbo_ported.inference.custom_rdfs_closure import (
    CustomRDFSOWLRLSemantics,
    CustomRDFSSemantics,
)

__all__ = ["CustomRDFSSemantics", "CustomRDFSOWLRLSemantics"]
