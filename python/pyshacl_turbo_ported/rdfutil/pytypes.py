# Ported from pySHACL 0.40.2, pyshacl/rdfutil/pytypes.py.
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
from typing import Union

from rdflib import Dataset, Graph

GraphLike = Union[Dataset, Graph]
