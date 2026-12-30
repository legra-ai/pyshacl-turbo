"""Walk through a query as RDFLib translates it, and refuse whatever this module doesn't know.

A part that is passed over could read something, and then the judgement of the query is wrong
without a message. So the kinds of parts, their fields and the types of values are closed lists.
"""

from rdflib.paths import Path

# For each kind of part: the fields that hold other parts, and those that say nothing about data.
_PATTERNS = {
    "SelectQuery": ("p", "PV"),
    "AskQuery": ("p", "PV"),
    # What a query makes from its rows reads nothing.
    "ConstructQuery": ("p", "template"),
    "Project": ("p", "PV"),
    "Distinct": ("p", ""),
    "Reduced": ("p", ""),
    "Slice": ("p", "start length"),
    "OrderBy": ("p expr", ""),
    "OrderCondition": ("expr", "order"),
    "Group": ("p expr", ""),
    "AggregateJoin": ("p A", ""),
    "ToMultiSet": ("p", ""),
    "values": ("", "res"),
    "BGP": ("", "triples"),
    "Join": ("p1 p2", "lazy"),
    "LeftJoin": ("p1 p2 expr", ""),
    "Minus": ("p1 p2", ""),
    "Union": ("p1 p2", ""),
    "Graph": ("p", "term"),
    "Filter": ("p expr", ""),
    # The condition of an OPTIONAL without one.
    "TrueFilter": ("", ""),
    "Extend": ("p expr", "var"),
    "Builtin_EXISTS": ("graph", ""),
    "Builtin_NOTEXISTS": ("graph", ""),
}
_EXPRESSIONS = {
    *("ConditionalOrExpression", "ConditionalAndExpression", "RelationalExpression"),
    *("AdditiveExpression", "MultiplicativeExpression", "UnaryNot", "UnaryPlus", "UnaryMinus"),
    "Function",
    *(f"Aggregate_{n}" for n in ["Avg", "Count", "GroupConcat", "Max", "Min", "Sample", "Sum"]),
    *(
        f"Builtin_{name}"
        for name in [
            "ABS",
            "BNODE",
            "BOUND",
            "CEIL",
            "COALESCE",
            "CONCAT",
            "CONTAINS",
            "DATATYPE",
            "DAY",
            "ENCODE_FOR_URI",
            "FLOOR",
            "HOURS",
            "IF",
            "IRI",
            "LANG",
            "LANGMATCHES",
            "LCASE",
            "MD5",
            "MINUTES",
            "MONTH",
            "NOW",
            "RAND",
            "REGEX",
            "REPLACE",
            "ROUND",
            "SECONDS",
            "SHA1",
            "SHA256",
            "SHA384",
            "SHA512",
            "STR",
            "STRAFTER",
            "STRBEFORE",
            "STRDT",
            "STRENDS",
            "STRLANG",
            "STRLEN",
            "STRSTARTS",
            "STRUUID",
            "SUBSTR",
            "TIMEZONE",
            "TZ",
            "UCASE",
            "URI",
            "UUID",
            "YEAR",
            "isBLANK",
            "isIRI",
            "isLITERAL",
            "isNUMERIC",
            "isURI",
            "sameTerm",
        ]
    ),
}
_OF_EXPRESSIONS = (
    "expr other arg arg1 arg2 arg3 text pattern flags replacement start length vars",
    "op iri distinct separator res",
)
_FIELDS = {
    kind: tuple(frozenset(names.split()) for names in fields)
    for kind, fields in (_PATTERNS | dict.fromkeys(_EXPRESSIONS, _OF_EXPRESSIONS)).items()
}
# RDFLib's own notes about a part.
_NOTES = {"name", "ctx", "_evalfn", "_vars", "translated", "no_isolated_scope"}


class UnknownPart(Exception):
    """A query has something of which it is not known what it reads."""


def fields(part):
    """The fields of a part.

    RDFLib sets the translated pattern of an EXISTS as an attribute. The item of that name is
    the pattern as it was read, without its filters.
    """
    return {**part, **vars(part)}


def parts(algebra):
    """Every part of a query, also those inside of expressions."""
    from rdflib.plugins.sparql.parserutils import CompValue

    waiting = [algebra]
    while waiting:
        value = waiting.pop()
        if isinstance(value, CompValue):
            if value.name not in _FIELDS:
                raise UnknownPart(value.name)
            others, plain = _FIELDS[value.name]
            for name, inner in fields(value).items():
                if name in others:
                    waiting.append(inner)
                elif name in plain:
                    _refuse_parts(inner, CompValue)
                elif name not in _NOTES and inner is not None:
                    raise UnknownPart(f"{value.name}.{name}")
            yield value
        elif isinstance(value, (list, tuple)):
            waiting.extend(value)
        else:
            _refuse_parts(value, CompValue)


def _refuse_parts(value, part):
    """Refuse a value that isn't made of terms, paths, texts and numbers only."""
    if isinstance(value, part):
        raise UnknownPart(value.name)
    if isinstance(value, dict):
        value = [*value, *value.values()]
    if isinstance(value, (list, tuple, set)):
        for inner in value:
            _refuse_parts(inner, part)
    elif not (value is None or isinstance(value, (str, int, Path))):
        raise UnknownPart(type(value).__name__)
