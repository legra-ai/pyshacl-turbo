"""RDFLib-facing shape inspection; targeting executes in Rust."""

import logging
from decimal import Decimal

from pyshacl_turbo_ported.shape_methods import ShapeMethods
from rdflib import URIRef
from rdflib.namespace import RDF, RDFS, SH

from ._profiles import _UNSET, select
from .target_data import TargetData, prepare_target_data


class Shape(ShapeMethods):
    __slots__ = ("_advanced", "_p", "_path", "logger", "node", "sg")

    def __init__(self, sg, node, p=False, path=None, logger=None):
        self.sg = sg
        self.node = node
        self._p = p
        self._path = path
        self._advanced = False
        self.logger = logger or logging.getLogger(__name__)

    @property
    def is_property_shape(self):
        return self._p

    @property
    def deactivated(self):
        return bool(self.sg.graph.value(self.node, SH.deactivated))

    @property
    def severity(self):
        return self.sg.graph.value(self.node, SH.severity, default=SH.Violation)

    @property
    def message(self):
        return iter(set(self.objects(SH.message)))

    @property
    def name(self):
        return iter(set(self.objects(SH.name)))

    @property
    def description(self):
        return iter(set(self.objects(SH.description)))

    @property
    def order(self):
        return Decimal(str(self.sg.graph.value(self.node, SH.order, default=0)))

    def objects(self, predicate=None):
        return self.sg.objects(self.node, predicate)

    def path(self):
        return self._path if self._p else None

    def property_shapes(self):
        return self.objects(SH.property)

    def get_other_shape(self, shape_node):
        return self.sg.lookup_shape_from_node(shape_node)

    def target_nodes(self):
        return self.objects(SH.targetNode)

    def target_classes(self):
        return self.objects(SH.targetClass)

    def target_objects_of(self):
        return self.objects(SH.targetObjectsOf)

    def target_subjects_of(self):
        return self.objects(SH.targetSubjectsOf)

    def implicit_class_targets(self):
        classes = set(self.sg.graph.subjects(RDFS.subClassOf, RDFS.Class)) | {RDFS.Class}
        return [self.node] if classes.intersection(self.objects(RDF.type)) else []

    def target(self):
        return (
            self.target_nodes(),
            self.target_classes(),
            self.implicit_class_targets(),
            self.target_objects_of(),
            self.target_subjects_of(),
        )

    def set_advanced(self, val):
        self._advanced = bool(val)

    def focus_nodes(self, data_graph, debug=False, *, conformance=_UNSET):
        if conformance is _UNSET and isinstance(data_graph, TargetData):
            return data_graph._focus_nodes(self.sg._compile(), self.node, self._advanced)
        info = select(conformance, data_graph, retained=self.sg.conformance)
        data = prepare_target_data(data_graph, conformance=info.requested)
        return data._focus_nodes(self.sg._compile(), self.node, self._advanced)

    def validate(self, executor, target_graph, focus=None, _evaluation_path=None):
        """Validate natively against this shape alone; pySHACL's ``(conforms, results)``.

        With ``focus`` the given nodes are validated against the shape whatever
        its targets; otherwise its targets are. ``executor.focus_nodes`` keeps
        only the listed IRIs, as in pySHACL.
        """
        from . import _validate_direct
        from ._results import NativeResults

        if self.deactivated:
            return True, []
        if focus is None:
            focus_list = list(self.focus_nodes(target_graph))
        elif isinstance(focus, (list, tuple, set, frozenset)):
            focus_list = list(focus)
        else:
            focus_list = [focus]
        if executor.focus_nodes:
            focus_list = [node for node in focus_list if node in executor.focus_nodes]
        if not focus_list:
            return True, []
        if not isinstance(self.node, URIRef) or not all(
            isinstance(node, URIRef) for node in focus_list
        ):
            raise NotImplementedError(
                "Shape.validate runs natively only for an IRI shape and IRI focus nodes"
            )
        data = getattr(target_graph, "impl", target_graph)
        conforms, report, text = _validate_direct(
            data,
            shacl_graph=self.sg,
            inplace=True,
            advanced=executor.advanced_mode,
            abort_on_first=executor.abort_on_first,
            allow_infos=executor.allow_infos,
            allow_warnings=executor.allow_warnings,
            max_validation_depth=executor.max_validation_depth,
            focus_nodes=focus_list,
            use_shapes=[self.node],
        )
        return conforms, NativeResults(report, text, (self.sg.graph, data)).results()
