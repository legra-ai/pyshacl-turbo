"""The pySHACL exception for each failure the native engine raises."""

from contextlib import contextmanager

from rdflib_turbo import _native as runtime

from . import _native
from .errors import (
    ConstraintLoadError,
    MalformedConstraintError,
    MalformedDeclarationError,
    MalformedRuleError,
    MalformedShapeError,
    ReportableRuntimeError,
    RuleLoadError,
    ShapeLoadError,
    UnknownRuleTypeError,
    ValidationFailure,
)
from .term_input import DIRECTION, TRIPLE_TERM, no_term_in_rdflib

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
    except _native.RuleLoadFailure as error:
        # Its text has the link too.
        message, _, link = str(error).partition("\nFor reference, see ")
        raise RuleLoadError(message, link) from error
    except _native.ReportableRuntimeFailure as error:
        raise ReportableRuntimeError(str(error)) from error
    except (_native.ValidationFailure, runtime.SharedValidationFailure) as error:
        # pySHACL reports unsupported SPARQL constraints as a ValidationFailure.
        raise ValidationFailure(str(error)) from error
    except NotImplementedError as error:
        if "results cannot carry RDF 1.2" not in str(error):
            raise
        # A function gets the data only now, so data that no function reads is no error.
        raise no_term_in_rdflib(TRIPLE_TERM if "triple" in str(error) else DIRECTION) from error
    except tuple(MALFORMED) as error:
        raise MALFORMED[type(error)](str(error)) from error
