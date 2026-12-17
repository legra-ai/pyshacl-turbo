# Ported from pySHACL 0.40.2, pyshacl/helper/__init__.py.
# Copyright the pySHACL authors; Apache License 2.0, see
# pyshacl_turbo/assets/LICENSE.pyshacl.txt. Imports point at pyshacl_turbo_ported (ported modules) and pyshacl_turbo.compat;
# any other change is noted where it is made.
import sys

mod = sys.modules[__name__]
setattr(mod, "SPARQLQueryHelperCls", None)


def get_query_helper_cls():
    # The SPARQLQueryHelper file is expensive to load due to regex compilation steps
    # so we do it this way so its only loaded when something actually needs to use
    # a SPARQLQueryHelper
    SPARQLQueryHelperCls = getattr(mod, "SPARQLQueryHelperCls", None)
    if SPARQLQueryHelperCls is None:
        from pyshacl_turbo_ported.helper.sparql_query_helper import SPARQLQueryHelper

        SPARQLQueryHelperCls = SPARQLQueryHelper
        setattr(mod, "SPARQLQueryHelperCls", SPARQLQueryHelperCls)
    return SPARQLQueryHelperCls
