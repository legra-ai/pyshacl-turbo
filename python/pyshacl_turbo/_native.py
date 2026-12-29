"""Standalone SHACL bindings supplied by the single native dataset provider."""

from rdflib_turbo._native import shacl as _bindings

SHAPES_BATCH_SIZE = _bindings.SHAPES_BATCH_SIZE
SHACL_ENGINE_FINGERPRINT = _bindings.SHACL_ENGINE_FINGERPRINT
_REGEX_POLICY = _bindings._REGEX_POLICY
_VALUE_COMPARISON_POLICY = _bindings._VALUE_COMPARISON_POLICY
CompiledShapes = _bindings.CompiledShapes
TargetData = _bindings.TargetData
ValidationFailure = _bindings.ValidationFailure
ReportableRuntimeFailure = _bindings.ReportableRuntimeFailure
RuleLoadFailure = _bindings.RuleLoadFailure
ShapeLoadFailure = _bindings.ShapeLoadFailure
ConstraintLoadFailure = _bindings.ConstraintLoadFailure
MalformedDeclaration = _bindings.MalformedDeclaration
MalformedShape = _bindings.MalformedShape
MalformedConstraint = _bindings.MalformedConstraint
MalformedRule = _bindings.MalformedRule
UnknownRuleType = _bindings.UnknownRuleType
parse_rdf = _bindings.parse_rdf
ShapesInput = _bindings.ShapesInput
BooleanInput = _bindings.BooleanInput
release_input_copy = _bindings._INPUT_COPIES.release
SelectedLiteralReport = _bindings.SelectedLiteralReport
additions = _bindings.additions
infer = _bindings.infer
inoculate = _bindings.inoculate
query = _bindings.query

SelectedSourceInterruption = _bindings.SelectedSourceInterruption
