"""``pyshacl.pytypes``: graph and node type aliases and the shared executor settings.

``SHACLExecutor`` is pyshacl-turbo's own class, the one its ``Shape`` and runners
accept; its fields and defaults are pySHACL 0.40.2's.
"""

from pyshacl_turbo.pytypes import GraphLike, RDFNode, SHACLExecutor

__all__ = ["GraphLike", "RDFNode", "SHACLExecutor"]
