"""Rule expansion runner using the native compiled rule engine."""

from typing import Any, ClassVar

from ._inference import inference_mode
from ._runner import Runner
from .pytypes import SHACLExecutor


class RuleExpandRunner(Runner):
    _MIXIN_FLAG_MODULE = "pyshacl_turbo.compat.rule_expand_runner"
    _defaults: ClassVar[dict[str, Any]] = {
        "debug": False,
        "inference": "none",
        "inplace": False,
        "use_js": False,
        "iterate_rules": False,
        "focus_nodes": None,
        "use_shapes": None,
    }

    def make_executor(self):
        return SHACLExecutor(
            validator=self,
            advanced_mode=True,
            iterate_rules=bool(self.options.get("iterate_rules", False)),
            max_validation_depth=999,
            focus_nodes=self.options.get("focus_nodes"),
            debug=self.debug,
        )

    def run(self):
        from . import shacl_rules

        target = self._prepare_target(rules=True)
        self._prepare_focus_nodes(target)
        options = {
            key: value
            for key, value in self.options.items()
            if key not in {"logger", "use_js", "inference", "inplace", "advanced"}
        }
        options["max_validation_depth"] = self.make_executor().max_validation_depth
        options["conformance"] = self.conformance.requested
        inference = None if self._repeated else self._inference
        with self._functions_run(infers=inference_mode(inference)):
            shacl_rules(
                target.impl,
                shacl_graph=self.shacl_graph,
                inplace=True,
                advanced=True,
                inference=inference,
                **options,
            )
        return target
