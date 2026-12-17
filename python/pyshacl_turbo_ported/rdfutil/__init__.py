# Ported from pySHACL 0.40.2, pyshacl/rdfutil/__init__.py.
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
"""A collection of handy utility RDF functions, will one day be split out into its own installable module."""

from pyshacl_turbo_ported.rdfutil.clone import (
    clone_blank_node,
    clone_graph,
    clone_literal,
    clone_node,
    mix_datasets,
    mix_graphs,
)  # noqa: F401
from pyshacl_turbo_ported.rdfutil.compare import (
    compare_blank_node,
    compare_literal,
    compare_node,
    order_graph_literal,
)  # noqa: F401
from pyshacl_turbo_ported.rdfutil.load import add_baked_in, get_rdf_from_web, load_from_source  # noqa: F401
from pyshacl_turbo_ported.rdfutil.stringify import (
    stringify_blank_node,
    stringify_graph,
    stringify_literal,
    stringify_node,
)  # noqa: F401
