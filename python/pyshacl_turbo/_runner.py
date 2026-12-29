"""Private shared construction and native preparation for public runner types."""

import importlib
import logging
from contextlib import contextmanager

from rdflib import URIRef
from rdflib.graph import Dataset, Graph
from rdflib_turbo import InferenceOutput

from ._callbacks import mentions_javascript, warn_about_target_graph
from ._inference import inference_mode
from ._javascript import javascript_available
from ._profiles import _UNSET, select
from .errors import ReportableRuntimeError
from .graph_abstraction import DataGraph
from .shapes_graph import ShapesGraph


class Runner:
    # The pySHACL module whose USE_FULL_MIXIN flag this runner reads at call time.
    _MIXIN_FLAG_MODULE = "pyshacl_turbo.compat.validator"

    @classmethod
    def _load_default_options(cls, options_dict):
        for name, value in cls._defaults.items():
            options_dict.setdefault(name, value)
        if "logger" not in options_dict:
            options_dict["logger"] = logging.getLogger(cls.__module__)
            if options_dict["debug"]:
                options_dict["logger"].setLevel(logging.DEBUG)

    def __init__(
        self,
        data_graph,
        *args,
        shacl_graph=None,
        ont_graph=None,
        options=None,
        conformance=_UNSET,
        **kwargs,
    ):
        options = options or {}
        self._conformance = select(
            options.get("conformance", _UNSET) if conformance is _UNSET else conformance,
            data_graph,
            shacl_graph,
            ont_graph,
        )
        select(options.get("conformance", _UNSET), retained=self._conformance)
        if conformance is not _UNSET or "conformance" in options:
            options["conformance"] = self._conformance.requested
        self._load_default_options(options)
        self.options = options
        self.logger = options["logger"]
        self.debug = options["debug"]
        self.pre_inferenced = kwargs.pop("pre_inferenced", False)
        self.inplace = options["inplace"]
        if not isinstance(data_graph, DataGraph):
            raise RuntimeError("data_graph must be a DataGraph object")  # noqa: TRY004 - reference API
        self.data_graph = data_graph
        self._target_graph = None
        # The inference that is left for validation or the rules themselves.
        self._inference = None
        self._repeated = False
        # What tells that someone reads the target graph while validation or the rules run.
        self._target_read = None
        self.ont_graph = ont_graph
        self.data_graph_is_multigraph = data_graph.is_multigraph()
        if isinstance(ont_graph, Dataset):
            ont_graph.default_union = True
        if shacl_graph is None:
            shacl_graph = data_graph.clone(identifier="shacl")
        assert isinstance(shacl_graph, Graph), "shacl_graph must be a rdflib Graph object"
        self.shacl_graph = ShapesGraph(
            shacl_graph, self.debug, self.logger, conformance=self.conformance.requested
        )
        if options.get("use_js"):
            if options.get("sparql_mode"):
                raise ReportableRuntimeError("Cannot use SHACL-JS in SPARQL Remote Graph Mode.")
            if javascript_available():
                self.shacl_graph.enable_js()

    @property
    def conformance(self):
        """The native policy selected before runner preparation."""
        return self._conformance

    @property
    def target_graph(self):
        if self._target_read is not None:
            self._target_read.append(True)
        return self._target_graph

    @contextmanager
    def _functions_run(self, *, infers):
        """While a function in Python can run. Its caller's own graph has a warning of its own."""
        self.shacl_graph._for_private_data = not self.inplace
        self._target_read = read = []
        try:
            yield
        finally:
            self._target_read = None
            self.shacl_graph._for_private_data = False
        if read and infers and not self.inplace:
            warn_about_target_graph(self._inference)

    def _prepare_focus_nodes(self, target):
        if self.options.get("focus_nodes"):
            from . import _expand_names

            self.options["focus_nodes"] = [
                URIRef(node) for node in _expand_names(target.impl, self.options["focus_nodes"])
            ]

    def mix_in_ontology(self):
        from . import _prepare_data
        from .rdf import merge_graph

        target = self.data_graph if self.inplace else self.data_graph.clone()
        if importlib.import_module(self._MIXIN_FLAG_MODULE).USE_FULL_MIXIN:
            from pyshacl_turbo_ported.rdfutil.clone import mix_datasets, mix_graphs

            mix = mix_datasets if self.data_graph_is_multigraph else mix_graphs
            mix(target.impl, self.ont_graph, "inplace")
            return target
        schema = _prepare_data(Graph(), None, self.ont_graph, None, None, False)
        destination = (
            target.impl.graph(URIRef("urn:pyshacl:inoculation"))
            if self.data_graph_is_multigraph
            else target.impl
        )
        merge_graph(destination, schema)
        return target

    def _may_call_back(self):
        """Whether the shapes graph has JavaScript or something registered in Python."""
        return self.shacl_graph._registered_extensions() or mentions_javascript(
            self.shacl_graph.graph
        )

    def _prepare_target(self, rules=False):
        from . import _shared_runtime

        if self.options.get("sparql_mode"):
            raise NotImplementedError("Remote SPARQL validation is not implemented")
        if self._target_graph is not None:
            self._repeated = True
            return self._target_graph
        inference = None if self.pre_inferenced else inference_mode(self.options.get("inference"))
        if (
            not rules
            and self.ont_graph is None
            and _shared_runtime(self.data_graph.impl) is not None
        ):
            # Validation owns private inference and acceptance. Keep the caller's
            # native owner rather than cloning and materializing a closure here.
            self._inference = inference
            self._target_graph = self.data_graph
            return self._target_graph
        modifies = (
            rules
            or self.options.get("advanced")
            or self.ont_graph is not None
            or (inference not in (None, "none"))
        )
        if self.ont_graph is not None:
            target = self.mix_in_ontology()
        else:
            target = self.data_graph.clone() if modifies and not self.inplace else self.data_graph
        if not modifies and (not self.inplace):
            self.inplace = True
        if _shared_runtime(target.impl) is not None and not self._may_call_back():
            if inference not in (None, "none"):
                # pySHACL validates the reference closure, generalized statements included.
                target.impl.infer(inference=inference, output=InferenceOutput.GENERALIZED)
        else:
            # A graph of RDFLib has no place for facts about literals, and JavaScript and
            # Python functions cannot see them. So inference runs together with validation
            # or the rules, which then add the other facts to it, or refuse the shapes.
            self._inference = inference
        if inference not in (None, "none"):
            self.pre_inferenced = True
        self._target_graph = target
        return target
