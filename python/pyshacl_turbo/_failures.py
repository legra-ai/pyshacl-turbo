"""The pySHACL exception for each failure the native engine raises."""

from contextlib import contextmanager

from rdflib_turbo._native import SharedValidationFailure

from . import _native
from .errors import (
    ConstraintLoadError,
    MalformedConstraintError,
    MalformedDeclarationError,
    MalformedRuleError,
    MalformedShapeError,
    ShapeLoadError,
    UnknownRuleTypeError,
    ValidationFailure,
)

# The engine says which kind of declaration it could not use by the class of its error.
MALFORMED = {
    _native.MalformedShape: MalformedShapeError,
    _native.MalformedConstraint: MalformedConstraintError,
    _native.MalformedRule: MalformedRuleError,
    _native.UnknownRuleType: UnknownRuleTypeError,
    _native.MalformedDeclaration: MalformedDeclarationError,
}


@contextmanager
def native_failures():
    """Re-raise native load and validation failures as their pySHACL classes."""
    try:
        yield
    except _native.ShapeLoadFailure as error:
        raise ShapeLoadError(*error.args) from error
    except _native.ConstraintLoadFailure as error:
        raise ConstraintLoadError(*error.args) from error
    except (_native.ValidationFailure, SharedValidationFailure) as error:
        # pySHACL reports unsupported SPARQL constraints as a ValidationFailure.
        raise ValidationFailure(str(error)) from error
    except tuple(MALFORMED) as error:
        raise MALFORMED[type(error)](str(error)) from error
