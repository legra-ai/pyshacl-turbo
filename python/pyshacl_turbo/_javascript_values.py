"""The RDF literal for a number or a text that a SHACL-JS function returns.

SHACL-JS, section 8.2: a number gets the declared ``sh:returnType`` if that makes a well-formed
literal, otherwise ``xsd:decimal`` if that does, and otherwise there is no result.
"""

import math
import re
from decimal import Decimal

from rdflib import XSD, Literal

_INTEGER = r"[+-]?[0-9]+"
_DECIMAL = r"[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)"
_DOUBLE = rf"{_DECIMAL}([eE]{_INTEGER})?|[+-]?INF|NaN"
_LEXICAL = {
    XSD.boolean: "true|false|1|0",
    XSD.decimal: _DECIMAL,
    XSD.double: _DOUBLE,
    XSD.float: _DOUBLE,
}
# The lowest and the highest value.
_INTEGERS = {
    XSD.integer: (None, None),
    XSD.nonNegativeInteger: (0, None),
    XSD.positiveInteger: (1, None),
    XSD.nonPositiveInteger: (None, 0),
    XSD.negativeInteger: (None, -1),
    XSD.long: (-(2**63), 2**63 - 1),
    XSD.int: (-(2**31), 2**31 - 1),
    XSD.short: (-(2**15), 2**15 - 1),
    XSD.byte: (-(2**7), 2**7 - 1),
    XSD.unsignedLong: (0, 2**64 - 1),
    XSD.unsignedInt: (0, 2**32 - 1),
    XSD.unsignedShort: (0, 2**16 - 1),
    XSD.unsignedByte: (0, 2**8 - 1),
}


def number_literal(number, return_type):
    """The literal of a number, or None if it has no result."""
    if isinstance(number, float) and not math.isfinite(number):
        text = "NaN" if math.isnan(number) else "INF" if number > 0 else "-INF"
        special = return_type in (XSD.double, XSD.float)
        return Literal(text, datatype=return_type, normalize=False) if special else None
    if return_type in (XSD.double, XSD.float):
        return Literal(str(number), datatype=return_type, normalize=False)
    # A decimal has no exponent, which Python writes for 1e-7.
    text = str(number) if isinstance(number, int) else format(Decimal(str(number)), "f")
    if return_type is None:
        # An integer is a decimal too. pySHACL gives a whole number that type.
        return_type = XSD.integer if isinstance(number, int) else XSD.decimal
    elif not _well_formed(text, return_type):
        return_type = XSD.decimal
    return Literal(text, datatype=return_type, normalize=False)


def text_literal(text, return_type):
    """The literal of a text.

    By section 8.2 it is always an ``xsd:string``. pySHACL gives it the declared type on purpose,
    which stays if the text is a value of that type.
    """
    text = text.decode() if isinstance(text, bytes) else text
    if return_type is not None and not _well_formed(text, return_type):
        return_type = XSD.string
    return Literal(text, datatype=return_type, normalize=False)


def _well_formed(text, datatype):
    if datatype in _INTEGERS:
        lowest, highest = _INTEGERS[datatype]
        return (
            re.fullmatch(_INTEGER, text) is not None
            and (lowest is None or int(text) >= lowest)
            and (highest is None or int(text) <= highest)
        )
    if datatype in _LEXICAL:
        return re.fullmatch(_LEXICAL[datatype], text) is not None
    # RDFLib knows the other datatypes. For one that it does not know this is None.
    return Literal(text, datatype=datatype, normalize=False).ill_typed is not True
