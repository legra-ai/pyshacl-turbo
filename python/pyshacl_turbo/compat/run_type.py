"""``pyshacl.run_type``: the abstract base of pySHACL's runnable validators.

Pre-inference runs on pyshacl-turbo's native RDFS / OWL-RL closure instead of the
owlrl package, with pySHACL's option names, destination graph and errors.
"""

import logging
from abc import ABCMeta, abstractmethod

from pyshacl_turbo._inference import inference_mode
from pyshacl_turbo.errors import ReportableRuntimeError
from pyshacl_turbo.graph_abstraction import DataGraph


class PySHACLRunType(metaclass=ABCMeta):
    __slots__ = ()

    @abstractmethod
    def run(self):
        raise NotImplementedError

    @classmethod
    def _run_pre_inference(
        cls, target_graph, inference_option, destination_graph_identifier=None, logger=None
    ):
        """Add the ``inference_option`` closure of ``target_graph`` to it, like pySHACL.

        A multigraph receives the inferred triples in ``destination_graph_identifier``
        (its default graph when that is None) and reads with ``default_union`` on.
        """
        from pyshacl_turbo import _prepare_data
        from pyshacl_turbo.rdf import load_from_source, union

        logger = logger or logging.getLogger(__name__)
        mode = inference_mode(inference_option)
        if mode is None:
            raise ReportableRuntimeError(
                f"Don't know how to do '{inference_option}' type inferencing."
            )
        if isinstance(target_graph, DataGraph):
            source, multigraph = target_graph.impl, target_graph.is_multigraph()
        else:
            source, multigraph = target_graph, target_graph.context_aware
        if multigraph:
            target_graph.default_union = True
            destination = (
                target_graph.get_context(destination_graph_identifier)
                if destination_graph_identifier is not None
                else target_graph.default_graph
            )
        else:
            destination = target_graph
        try:
            closure = load_from_source(_prepare_data(source, None, None, None, mode, False))
        except (ValueError, RuntimeError) as error:
            logger.error("Error while running OWL-RL Deductive Closure")
            raise ReportableRuntimeError(
                f"Error while running OWL-RL Deductive Closure\n{error}"
            ) from error
        for triple in union(closure):
            destination.add(triple)


__all__ = ["PySHACLRunType"]
