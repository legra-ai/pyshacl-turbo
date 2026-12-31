"""Whether something that is no function in Python can read what such a function changes.

After each rule the engine takes over what functions added, so the rest of the same rule misses
it. It does not take over what they removed of other statements, nor what a function changes
that a constraint calls, so all that runs later can miss that. When in doubt something reads a
statement: a warning too many costs less than a wrong answer without a word.
"""

from rdflib import Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SH

from ._running import _ANNOTATIONS, _TARGETS, is_deactivated, running_part

_QUERIES = {SH.ask, SH.construct, SH.select, SH.update, URIRef(f"{SH}sparqlExpr")}
# Say nothing about the data. The targets of a shape matter only if it has rules or constraints.
_NO_CONSTRAINT = {
    *(_ANNOTATIONS | _TARGETS),
    *(RDF.type, RDFS.subClassOf, OWL.imports, SH.declare, SH.prefixes),
    *(SH.deactivated, SH.group, SH.order, SH.rule, SH.severity),
}
# Their values can be nodes of the data, which can be in the same graph as the shapes.
_VALUES = {SH.targetNode, SH.targetClass, SH.hasValue, SH["in"], SH["class"], SH.datatype}
_NOT_FOLLOWED = _ANNOTATIONS | {OWL.imports, SH.declare, SH.prefixes, SH.rule}
_CLOSED = {SH.closed, URIRef("http://datashapes.org/dash#closedByTypes")}
# Classes and lists are read without naming these.
_NOT_NAMED = {RDF.type, RDFS.subClassOf, RDF.first, RDF.rest}
# What a rule can have without reading a class or a list of the data.
_NO_CLASS = {
    *(SH.condition, SH.construct, SH.datatype, SH.deactivated, SH.expression, SH.hasValue),
    *(SH["in"], SH.maxCount, SH.minCount, SH.node, SH.nodeKind, SH.object, SH.order, SH.path),
    *(SH.predicate, SH.prefixes, SH.property, SH.subject, SH.union, SH.intersection),
}
_STANDARD = "http://www.w3.org/ns/", "http://datashapes.org/"


class _Part:
    """A rule or the constraints of a shape, with all that they refer to."""

    def __init__(self, graph, statements, *, shapes=()):
        """`shapes` are the ones that the statements belong to, for which a component can run."""
        self._predicates, self._values = set(), set()
        self._queries = False
        self._closed = False
        seen, nodes = set(), []
        self._read(graph, statements, nodes)
        while nodes:
            node = nodes.pop()
            if node not in seen:
                seen.add(node)
                self._read(graph, graph.predicate_objects(node), nodes)
        self._named = self._predicates | self._values | set(shapes)

    def _read(self, graph, statements, nodes):
        for predicate, value in statements:
            if predicate in _NOT_FOLLOWED:
                continue
            if predicate in _QUERIES:
                # A query can read anything.
                self._queries = True
            elif predicate in _CLOSED:
                self._closed = self._closed or value.toPython() is not False
            # What a rule makes is not what it reads.
            if predicate != SH.predicate:
                self._values.add(value)
            self._predicates.add(predicate)
            if predicate not in _VALUES and not isinstance(value, Literal):
                nodes.append(value)
            # A function that is called, or the component that a parameter belongs to.
            nodes.append(predicate)
            for parameter in graph.subjects(SH.path, predicate):
                nodes.extend(graph.subjects(SH.parameter, parameter))

    def reads(self, predicate):
        return self._queries or self._closed or predicate in _NOT_NAMED or predicate in self._named

    def names(self, predicate):
        """The same, but classes and lists count only if something here can read them."""
        if predicate in _NOT_NAMED and not self._can_read_classes:
            return self._queries or self._closed or predicate in self._values
        return self.reads(predicate)

    @property
    def _can_read_classes(self):
        # What has another name is a function that is called or a parameter of a component.
        # A name of RDFLib takes no tuple here.
        return any(str(p).startswith(_STANDARD) and p not in _NO_CLASS for p in self._predicates)

    def calls(self, functions):
        # A node expression names a function; a component in Python runs for a shape.
        return not self._named.isdisjoint(functions)


def _order(graph, node):
    try:
        return float(graph.value(node, SH.order, default=0))
    except ValueError:
        return 0.0


def _shapes(graph, selected):
    """The shapes that validation starts with; the others are found where they are used."""
    result = {URIRef(name) for name in selected}
    for kind in (SH.NodeShape, SH.PropertyShape):
        result.update(graph.subjects(RDF.type, kind))
    for target in _TARGETS:
        result.update(graph.subjects(target, None))
    return result


class _Rule:
    """A rule and the targets of its shape, which are read before the rule itself."""

    def __init__(self, graph, shape, rule):
        self.shape = shape
        # The second one counts only among the rules of the same shape.
        self.orders = _order(graph, shape), _order(graph, rule)
        # Not all that the shape says, which can be thousands of rules.
        self._targets = _Part(graph, [(p, o) for p in _TARGETS for o in graph.objects(shape, p)])
        self._rule = _Part(graph, [(SH.node, rule)])
        # None if only running the rule tells what it makes.
        self._makes = set(graph.objects(rule, SH.predicate))
        if not self._makes or not all(isinstance(each, URIRef) for each in self._makes):
            self._makes = None

    def can_run_after(self, other, *, repeats):
        """Whether this rule can run after the other one, or once more after itself.

        All rules of a shape run before those of the next shape. Shapes with the same order run in
        any order, and so do such rules of one shape. If rules are repeated, that is per shape.
        """
        if self.shape != other.shape:
            return self.orders[0] >= other.orders[0]
        return repeats or (self is not other and self.orders[1] >= other.orders[1])

    def makes(self, predicate):
        return self._makes is None or predicate in self._makes

    def reads(self, predicate):
        return self._targets.reads(predicate) or self._rule.reads(predicate)

    def calls(self, functions):
        return self._targets.calls(functions) or self._rule.calls(functions)

    def misses(self, function, predicate):
        """Whether the rule can read this after it has called the function, for some node."""
        if self._targets.calls({function}):
            return self.reads(predicate)
        return self._rule.calls({function}) and self._rule.names(predicate)


def _outermost(rules, *, reverse=False):
    """The first of these rules, or with `reverse` the last ones, that decide for all of them.

    What can run after any of them can run after one of these, or before with `reverse`. One is not
    enough: a rule of the same shape with a lower order runs before it, but can run after a rule of
    another shape. And a rule does not run after itself.
    """
    ordered = sorted(rules, key=lambda rule: rule.orders, reverse=reverse)
    own = [rule for rule in ordered if rule.shape == ordered[0].shape]
    others = [rule for rule in ordered if rule.shape != ordered[0].shape]
    return own[:2] + others[:1]


class _Parts:
    def __init__(self, parts):
        self._parts = parts

    def read(self, predicate):
        return any(part.reads(predicate) for part in self._parts)


class Readers:
    """What can read the data in one call."""

    def __init__(self, graph, selected, *, rules, validates, repeats):
        self._graph = running_part(graph, selected, rules=not validates)
        self._selected = selected
        self._validates = validates
        self._repeats = repeats
        # bounded: the rules of the shapes graph.
        self._rules = [
            _Rule(self._graph, shape, rule)
            for shape, _, rule in self._graph.triples((None, SH.rule, None))
            if rules and not is_deactivated(self._graph, rule)
        ]

    def read_in_a_rule_that_calls(self, function, predicate):
        return any(rule.misses(function, predicate) for rule in self._rules)

    def made_between(self, functions, callers, predicates):
        """Those of these predicates that a rule can make after one of `functions` has run.

        And before one of `callers`, which are functions too.
        """
        rules = self._rules_after(functions)
        last = _outermost([rule for rule in self._rules if rule.calls(callers)], reverse=True)
        # Constraints run after all rules.
        if last and not (self._validates and self._constraints().calls(callers)):
            rules = [
                rule
                for rule in rules
                if any(each.can_run_after(rule, repeats=self._repeats) for each in last)
            ]
        return {predicate for predicate in predicates if any(r.makes(predicate) for r in rules)}

    def _rules_after(self, functions):
        """The rules that can run after one that calls such a function, and that one itself."""
        first = _outermost([rule for rule in self._rules if rule.calls(functions)])
        return [
            rule
            for rule in self._rules
            if any(
                rule is each or rule.can_run_after(each, repeats=self._repeats) for each in first
            )
        ]

    def after(self, functions):
        """What can run after one of these functions.

        A function is its name, or the target or shape for which other code in Python runs.
        """
        parts = self._rules_after(functions)
        if self._validates:
            parts.append(self._constraints())
        return _Parts(parts)

    def _constraints(self):
        # Their order does not matter: a function that a constraint calls can run before any
        # other constraint.
        graph, statements, running = self._graph, [], []
        for shape in _shapes(graph, self._selected):
            own = list(graph.predicate_objects(shape))
            if any(p not in _NO_CONSTRAINT for p, _ in own) and not is_deactivated(graph, shape):
                statements += own
                running.append(shape)
        return _Part(graph, statements, shapes=running)
