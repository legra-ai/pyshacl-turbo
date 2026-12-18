"""The pySHACL exception for each failure the native engine raises."""

from contextlib import contextmanager

from . import _native
from .errors import ConstraintLoadError, ShapeLoadError, ValidationFailure


@contextmanager
def native_failures():
    """Re-raise native load and validation failures as their pySHACL classes."""
    try:
        yield
    except _native.ShapeLoadFailure as error:
        raise ShapeLoadError(*error.args) from error
    except _native.ConstraintLoadFailure as error:
        raise ConstraintLoadError(*error.args) from error
    except _native.ValidationFailure as error:
        raise ValidationFailure(str(error)) from error
