"""Public runner construction and state; SHACL execution remains native."""

from typing import Any, ClassVar

from ._inference import inference_mode
from ._report import ReportBuilder
from ._results import NativeResults
from ._runner import Runner
from .pytypes import SHACLExecutor


class Validator(Runner):
    _defaults: ClassVar[dict[str, Any]] = {
        "debug": False,
        "advanced": False,
        "inference": "none",
        "inplace": False,
        "use_js": False,
        "iterate_rules": False,
        "abort_on_first": False,
        "allow_infos": False,
        "allow_warnings": False,
        "sparql_mode": False,
        "max_validation_depth": 15,
        "focus_nodes": None,
        "use_shapes": None,
    }

    @classmethod
    def create_validation_report(cls, sg, conforms, results):
        return ReportBuilder.build(sg, conforms, results)

    def make_executor(self):
        return SHACLExecutor(
            validator=self,
            advanced_mode=bool(self.options.get("advanced", False)),
            abort_on_first=bool(self.options.get("abort_on_first", False)),
            allow_infos=bool(self.options.get("allow_infos", False)),
            allow_warnings=bool(self.options.get("allow_warnings", False)),
            iterate_rules=bool(self.options.get("iterate_rules", False)),
            sparql_mode=bool(self.options.get("sparql_mode", False)),
            max_validation_depth=self.options.get("max_validation_depth", 15),
            focus_nodes=self.options.get("focus_nodes"),
            debug=self.debug,
        )

    _EXECUTOR_OPTIONS = (
        ("advanced", "advanced_mode"),
        ("abort_on_first", "abort_on_first"),
        ("allow_infos", "allow_infos"),
        ("allow_warnings", "allow_warnings"),
        ("iterate_rules", "iterate_rules"),
        ("max_validation_depth", "max_validation_depth"),
        ("focus_nodes", "focus_nodes"),
    )

    @classmethod
    def _builds_default_report(cls):
        return cls.create_validation_report.__func__ is Validator.create_validation_report.__func__

    def run(self):
        """Validate natively, then build the report through ``create_validation_report``.

        The native engine renders the report itself; when a subclass overrides
        ``create_validation_report`` its results are delivered as the reference
        ``(description, node, triples)`` tuples and the override builds the report.
        """
        from . import _validate_direct

        target = self._prepare_target()
        self._prepare_focus_nodes(target)
        executor = self.make_executor()
        options = {
            key: value
            for key, value in self.options.items()
            if key not in {"logger", "use_js", "sparql_mode", "inference", "inplace"}
        }
        for option, attribute in self._EXECUTOR_OPTIONS:
            options[option] = getattr(executor, attribute)
        options["conformance"] = self.conformance.requested
        inferred = self._repeated and self._inference
        with self._functions_run(infers=inference_mode(self._inference) and not inferred):
            conforms, report, text = _validate_direct(
                target.impl,
                shacl_graph=self.shacl_graph,
                # Inference on an inferred graph would add more axioms, so a second run adds
                # nothing.
                inplace=not inferred,
                inference=self._inference,
                # Without inplace, a function changes nothing of the caller.
                _keeps_changes=self.options["inplace"] or target is not self.data_graph,
                _normalize_report_literals=None,
                **options,
            )
        if self._builds_default_report():
            return conforms, report, text
        results = NativeResults(report, text, (self.shacl_graph.graph, target.impl)).results()
        report, text = type(self).create_validation_report(self.shacl_graph, conforms, results)
        return conforms, report, text
