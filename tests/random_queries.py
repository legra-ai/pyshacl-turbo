"""Random queries, run with and without the statements that inference makes about literals.

If the results differ, `Readers` must not say that the query sees nothing of those statements.
For many more queries than the tests run: python tests/random_queries.py SEED COUNT
"""

import random
import signal
import sys
from collections import Counter

from pyshacl_turbo._algebra import UnknownPart, parts
from pyshacl_turbo._literal_facts import Readers
from rdflib import OWL, RDF, RDFS, XSD, Dataset, Graph, Literal, URIRef, Variable
from rdflib.plugins.sparql.algebra import translateQuery
from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS
from rdflib.plugins.sparql.parser import parseQuery

FUNCTION = URIRef("http://e/typed")
NAMES = {"e": "http://e/", "owl": str(OWL), "rdfs": str(RDFS), "xsd": str(XSD)}
DATA = """@prefix e: <http://e/> .
e:a a e:C ; e:p "x" , 1 , e:b ; e:q "x" . e:b a e:D ; e:p e:a ; e:q 2 ; e:r e:b . e:c e:r "x" .
e:g1 { e:a e:p "x" ; e:q e:b . e:b a e:D ; e:q 2 . }
"""
SHAPES = """@prefix e: <http://e/> . @prefix sh: <http://www.w3.org/ns/shacl#> .
e:typed a sh:SPARQLFunction ; sh:parameter [ sh:path e:x ] ; sh:ask "ASK { $x a ?t }" ."""
CLASSES = {RDFS.Resource, RDFS.Literal, XSD.string, XSD.integer, OWL.sameAs}


def _typed(expression, context):
    """What the SPARQL function e:typed gives."""
    value = context[expression.expr[0]]
    return Literal((value, RDF.type, None) in context.ctx.graph)


def _data():
    without, with_types = (Dataset().parse(data=DATA, format="trig") for _ in range(2))
    for graph in list(with_types.graphs()):
        for value in sorted({o for o in graph.objects() if isinstance(o, Literal)}):
            for kind in (RDFS.Resource, RDFS.Literal, value.datatype or XSD.string):
                graph.add((value, RDF.type, kind))
            graph.add((value, OWL.sameAs, value))
    return without, with_types


class Queries:
    """Makes a query, with patterns inside of patterns wherever SPARQL allows them."""

    def __init__(self, seed):
        self._random = random.Random(seed)
        self._new = 0

    def _pick(self, *choices):
        return self._random.choice(choices)

    def _name(self):
        self._new += 1
        return f"?n{self._new}"

    def query(self):
        """The text, and what is given for its variables."""
        # How often a pattern asks for a type. Queries that never do are worth as much.
        self._types = self._pick(0.03, 0.1, 0.3, 0.6)
        self._new = 0
        given = self._pick(*[{}] * 4, {"s": URIRef("http://e/a")}, {"s": Literal("x")})
        depth = self._pick(1, 2, 3, 4)
        if self._random.random() < 0.6:
            return f"{self._pick('SELECT *', 'ASK')} {{ {self._chain(depth)} }}", given
        form = self._pick("SELECT", "SELECT", "SELECT", "ASK", "CONSTRUCT")
        if form == "ASK":
            return f"ASK {{ {self._group(depth)} }}", given
        if form == "CONSTRUCT":
            return f"CONSTRUCT {{ ?s <http://e/z> ?o }} WHERE {{ {self._group(depth)} }}", given
        return self._select(depth), given

    def _chain(self, depth):
        """Patterns inside of each other that all matter for the result."""
        start = self._pick("?s <http://e/p> ?o .", "?s <http://e/q> ?o .", "<http://e/a> ?p ?o .")
        if not depth:
            kind = self._random.random()
            if kind < 0.5:
                return self._pick("?o a ?t .", "?o a rdfs:Resource .", "?o owl:sameAs ?t .")
            if kind < 0.6:
                return f"{start} FILTER(<{FUNCTION}>(?o))"
            return self._pick("?s a ?t .", "?o <http://e/p> ?t .", "?o a <http://e/D> .", start)
        inner = self._chain(depth - 1)
        exists = f"{self._pick('', 'NOT ')}EXISTS {{ {inner} }}"
        name = self._name()
        condition = self._pick(
            *[exists] * 3,
            f"{exists} && bound(?o)",
            f"isIRI(?o) || {exists}",
            f"!({exists})",
            f"IF(isIRI(?o), false, {exists})",
            f"IF({exists}, isIRI(?o), true)",
            f"COALESCE(1/0, {exists})",
            f"str({exists}) = 'true'",
            f"({exists}) IN (true)",
        )
        place = self._pick(
            *[f"FILTER({condition})"] * 6,
            f"BIND({condition} AS {name}) FILTER({name})",
            f"BIND({condition} AS {name})",
            f"OPTIONAL {{ {inner} }}",
            f"OPTIONAL {{ ?s ?q {name} FILTER({condition}) }}",
            f"MINUS {{ {inner} }}",
            f"{{ {inner} }}",
            f"{{ {inner} }} UNION {{ ?s <http://e/r> ?o }}",
            f"GRAPH ?g {{ {start} {inner} }}",
            f"GRAPH <http://e/g1> {{ {start} FILTER({condition}) }}",
            f"{{ SELECT ?s ?o {{ {inner} }} }}",
            f"{{ SELECT ?s (COUNT(*) AS {name}) {{ {start} {inner} }} GROUP BY ?s }}",
            f"{{ SELECT DISTINCT ?o {{ {start} FILTER({condition}) }} }}",
            f'VALUES ?o {{ "x" <http://e/a> }} FILTER({condition})',
        )
        # What comes after a MINUS or an OPTIONAL does not count for it yet.
        return self._pick(*[f"{start} {place}"] * 3, f"{place} ?o <http://e/q> {self._name()} .")

    def _select(self, depth):
        body = f"{{ {self._group(depth)} }}"
        kind = self._random.random()
        if kind < 0.5:
            return f"SELECT {self._pick('*', '*', 'DISTINCT ?s', '?s ?o', '?t')} {body}"
        if kind < 0.6:
            return f"SELECT ?s ({self._condition(depth)} AS {self._name()}) {body}"
        if kind < 0.7:
            return f"SELECT ?s {body} ORDER BY {self._pick('', 'DESC')}({self._condition(depth)})"
        count = f"(COUNT({self._pick('*', '?t', '?o', 'DISTINCT ?t')}) AS {self._name()})"
        if kind < 0.8:
            return f"SELECT ?s {count} {body} GROUP BY ?s"
        if kind < 0.9:
            having = self._pick("COUNT(*) > 1", self._condition(depth), "COUNT(?t) > 0")
            return f"SELECT ?s {count} {body} GROUP BY ?s HAVING({having})"
        name = self._name()
        return f"SELECT {name} {count} {body} GROUP BY ({self._condition(depth)} AS {name})"

    def _group(self, depth):
        parts = [self._triple() for _ in range(self._pick(0, 1, 1, 2, 3))]
        for _ in range(self._pick(0, 1, 1, 2) if depth else 0):
            parts.insert(self._random.randint(0, len(parts)), self._part(depth - 1))
        return " ".join(parts) or self._triple()

    def _part(self, depth):
        inner = self._group(depth)
        kind = self._pick(
            *["optional", "condition", "minus", "group", "union", "exists"], *"xxxx", "graph"
        )
        if kind == "optional":
            return f"OPTIONAL {{ {inner} }}"
        if kind == "condition":
            return f"OPTIONAL {{ {inner} FILTER({self._condition(depth)}) }}"
        if kind == "minus":
            return f"MINUS {{ {inner} }}"
        if kind == "group":
            return f"{{ {self._pick(inner, self._select(depth))} }}"
        if kind == "union":
            return f"{{ {inner} }} UNION {{ {self._group(depth)} }}"
        if kind == "exists":
            return f"FILTER {self._pick('', 'NOT ')}EXISTS {{ {inner} }}"
        if kind == "graph":
            return f"GRAPH {self._pick('?g', '<http://e/g1>')} {{ {inner} }}"
        return self._pick(
            f"FILTER({self._condition(depth)})",
            f"BIND({self._condition(depth)} AS {self._name()})",
            'VALUES ?s { <http://e/a> "x" }',
            "VALUES (?s ?o) { (<http://e/b> UNDEF) (1 2) }",
        )

    def _condition(self, depth):
        if self._random.random() < self._types / 3:
            return f"<{FUNCTION}>({self._pick('?s', '?o', '<http://e/a>')})"
        plain = self._pick("bound(?t)", "isLiteral(?o)", "?s = ?o", "str(?o) = 'x'", "1 = 1")
        if not depth:
            return plain
        exists = f"{self._pick('', 'NOT ')}EXISTS {{ {self._group(depth - 1)} }}"
        other = self._condition(depth - 1)
        return self._pick(
            exists,
            exists,
            f"{plain} && {exists}",
            f"{plain} || {exists}",
            f"!({other})",
            f"IF({exists}, {other}, {plain})",
            f"IF({plain}, {other}, {exists})",
            f"COALESCE({other}, {exists})",
            f"COALESCE(1/0, {exists})",
            f"({exists}) = ({other})",
            f"({other}) IN (true, {exists})",
            f"concat(str({exists}), str(?o)) = 'truex'",
        )

    def _triple(self):
        # Mostly about ?s and ?o, so that the patterns have something to do with each other.
        subject = self._pick("?s", "?s", "?s", "?o", "?t", "<http://e/a>")
        if self._random.random() < self._types:
            one = "?t", "?t", "?u", "rdfs:Resource", "xsd:string", "<http://e/C>", "<http://e/D>"
            path = self._pick(*["a"] * 6, "owl:sameAs", "<http://e/p>/a", "(<http://e/p>|a)", "?u")
            return f"{subject} {path} {self._pick(*one)} ."
        path = self._pick("p", "p", "q", "r")
        path = self._pick(*["<{0}>"] * 5, "^<{0}>", "<{0}>+", "<{0}>/<http://e/q>")
        path = path.format("http://e/" + self._pick("p", "p", "q", "r"))
        return f"{subject} {path} {self._pick('?o', '?o', '?v', '?s', '<http://e/b>', '1')} ."


def _rows(graph, query, given):
    result = graph.query(query, initNs=NAMES, initBindings=given)
    if result.type == "ASK":
        return result.askAnswer
    if result.type == "CONSTRUCT":
        return set(result.graph)
    return Counter(frozenset(row.asdict().items()) for row in result)


def compare(seed, count, limit=lambda seconds: None):
    """How many queries of each kind there are, and those that are judged wrongly.

    `limit` is called with the seconds that a query may take, and with 0 after it.
    """
    readers = Readers(Graph().parse(data=SHAPES, format="turtle"), CLASSES)
    without, with_types = _data()
    queries = Queries(seed)
    found, wrong = Counter(), []
    before = _CUSTOM_FUNCTIONS.get(FUNCTION)
    _CUSTOM_FUNCTIONS[FUNCTION] = (_typed, True)
    try:
        for _ in range(count):
            query, given = queries.query()
            sees = _sees(readers, query, given)
            unknown = _unknown(query)
            if unknown not in _AS_READ:
                wrong.append((query, unknown))
            judged = "sees something" if sees else "sees nothing"
            limit(10)
            try:
                same = _rows(without, query, given) == _rows(with_types, query, given)
            except Exception as error:  # noqa: BLE001 - RDFLib cannot run every query
                found[judged, "RDFLib: " + type(error).__name__] += 1
                continue
            finally:
                limit(0)
            found[judged, "same" if same else "differs"] += 1
            if not (sees or same):
                wrong.append((query, given))
    finally:
        _CUSTOM_FUNCTIONS.pop(FUNCTION)
        if before:
            _CUSTOM_FUNCTIONS[FUNCTION] = before
    return found, wrong


def _sees(readers, query, given):
    names = frozenset(Variable(name) for name, value in given.items() if value.__class__ is URIRef)
    return readers.look(query, NAMES, None, names)[0]


# RDFLib does not translate an EXISTS in SELECT, ORDER BY, GROUP BY or HAVING, and cannot run it.
_AS_READ = {None, "GroupGraphPatternSub", "SubSelect"}


def _unknown(query):
    """The part of a query that is not known, if there is one."""
    try:
        list(parts(translateQuery(parseQuery(query), None, NAMES).algebra))
    except UnknownPart as part:
        return str(part)
    return None


def _too_slow(*_):
    raise TimeoutError


if __name__ == "__main__":
    given = [int(sys.argv[1]), int(sys.argv[2])]
    # Among very many queries, a few take minutes. Windows has no such timer.
    if hasattr(signal, "SIGALRM"):
        signal.signal(signal.SIGALRM, _too_slow)
        given.append(signal.alarm)
    counts, mistakes = compare(*given)
    for kind, number in sorted(counts.items()):
        print(number, *kind)
    for query, given in mistakes[:3]:
        print("WRONG", query, given)
