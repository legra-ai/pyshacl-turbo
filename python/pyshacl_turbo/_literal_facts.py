"""What inference says about literals when JavaScript or Python gets the data.

They get a graph of RDFLib, which has no place for a statement about a literal. Most of these
statements say nothing new: that ``"x"`` is an ``rdfs:Resource`` or an ``xsd:string``. The
answer is right without them if no shape can see that they are missing. This module decides
that before validation, and always on the safe side:

1. A statement that does say something, such as that ``"x"`` is an ``ex:Val``, is an error.
2. So is a shape, rule or query that could match one of the others.
3. What JavaScript and Python read is only known afterwards, so `WatchedData` notes it. If
   they asked for one of these statements, that is an error too. If they read the whole graph,
   it may not matter to them, so that gives a warning.
"""

import re
from itertools import product
from math import prod

from rdflib import BNode, Literal, URIRef, Variable
from rdflib.graph import Dataset
from rdflib.namespace import OWL, RDF, RDFS, SH, XSD
from rdflib.paths import AlternativePath, InvPath, MulPath, NegatedPath, Path, SequencePath

from ._algebra import UnknownPart, parts
from ._inferred import _add, _rows
from ._loading import load
from ._running import running_part
from ._store_queries import READING_SPARQL, StoreQueries
from .graph_abstraction import RdfLibDataGraph

_OF_ALL = {RDFS.Resource, RDFS.Literal, OWL.Thing}
_WIDER = {
    XSD.integer: XSD.decimal,
    XSD.nonPositiveInteger: XSD.integer,
    XSD.negativeInteger: XSD.nonPositiveInteger,
    XSD.long: XSD.integer,
    XSD.int: XSD.long,
    XSD.short: XSD.int,
    XSD.byte: XSD.short,
    XSD.nonNegativeInteger: XSD.integer,
    XSD.unsignedLong: XSD.nonNegativeInteger,
    XSD.unsignedInt: XSD.unsignedLong,
    XSD.unsignedShort: XSD.unsignedInt,
    XSD.unsignedByte: XSD.unsignedShort,
    XSD.positiveInteger: XSD.nonNegativeInteger,
    XSD.normalizedString: XSD.string,
    XSD.token: XSD.normalizedString,
    XSD.language: XSD.token,
    XSD.NMTOKEN: XSD.token,
    XSD.Name: XSD.token,
    XSD.NCName: XSD.Name,
    XSD.dateTimeStamp: XSD.dateTime,
}


def _says_nothing_new(literal, predicate, value):
    if predicate == OWL.sameAs:
        return value == literal
    if predicate != RDF.type:
        return False
    if value in _OF_ALL:
        return True
    datatype = RDF.langString if literal.language else literal.datatype or XSD.string
    while datatype is not None and datatype != value:
        datatype = _WIDER.get(datatype)
    return datatype is not None and literal.ill_typed is not True


def lost_facts(data, axioms, inference):
    """What JavaScript and Python won't get, because a literal is no subject in RDF.

    Returns the classes that literals have; a statement with a class that isn't plain from the
    literal itself, if there is one; and one that says something else about a literal, where
    looking stops.
    """
    load("rdflib_turbo.graph")
    from rdflib_turbo import Graph as NativeGraph
    from rdflib_turbo import InferenceOutput

    graph = NativeGraph(bind_namespaces="none")
    _add(graph, ((s, p, o, None) for s, p, o, _ in _rows(data)))
    if axioms:
        graph.parse(data=axioms, format="nt")
    graph.infer(inference=inference, output=InferenceOutput.GENERALIZED)
    classes, new = set(), None
    for statement in graph:
        subject, predicate, value = statement
        if isinstance(subject, (URIRef, BNode)):
            continue
        plain = isinstance(subject, Literal) and _says_nothing_new(*statement)
        has_class = predicate == RDF.type and isinstance(value, (URIRef, BNode))
        if not plain and not (has_class and isinstance(subject, Literal)):
            return classes, new, statement
        if not plain:
            new = new or statement
        classes.add(value if has_class else OWL.sameAs)
    return classes, new, None


# What a query or a shape reads without following it to a literal.
_ABOUT_LITERALS = {RDF.type, OWL.sameAs}
_QUERIES = {SH.select, SH.ask, SH.construct}
_COMPARED = {SH.path, SH.equals, SH.disjoint, SH.lessThan, SH.lessThanOrEquals}
_SAME_FOCUS = {SH.property, SH.rule, SH.condition}
_OF_VALUES = {SH.node, SH["not"], SH["and"], SH["or"], SH.xone, RDF.first, RDF.rest}
# These name a class or a datatype without looking up what has it. For sh:class, a literal is
# never an instance, whatever inference says.
_NAMES_ONLY = {
    *(SH.datatype, SH.nodeKind, SH.returnType, SH.predicate, SH.ignoredProperties),
    *(SH.prefixes, SH.declare, SH.entailment, SH.severity, SH.js, SH["class"]),
}
_SHAPES = {SH.NodeShape, SH.PropertyShape}
_THIS = Variable("this")
_PATH = re.compile(r"[$?]PATH\b")
# Each combination of what the prefixes of a query can mean needs a look of its own.
_MOST_MEANINGS = 16
# How many queries of functions are remembered with what was found, in one validation.
_MOST_REMEMBERED = 1024


class Readers:
    """Finds what in the shapes that run can see that a statement about a literal is missing."""

    def __init__(self, graph, classes, selected=(), *, rules=False, literal_focus=False):
        self._graph = running_part(graph, selected, rules=rules)
        self._classes = classes
        self._literal_focus = literal_focus
        self._selected = {URIRef(name) for name in selected}
        # Each sh:sparql can have declarations of its own, so a prefix can have several meanings.
        self._prefixes = {prefix: {str(name)} for prefix, name in self._graph.namespaces()}
        for node, prefix in self._graph.subject_objects(SH.prefix):
            for namespace in self._graph.objects(node, SH.namespace):
                self._prefixes.setdefault(str(prefix), set()).add(str(namespace))
        self._functions = {
            function
            for kind in (SH.SPARQLFunction, SH.JSFunction, SH.Function)
            for function in self._graph.subjects(RDF.type, kind)
        }
        # What a query of a function can match, by its text and what its names mean.
        self._looked_at = {}
        self._components = {}
        for component in self._graph.subjects(RDF.type, SH.ConstraintComponent):
            for parameter in self._graph.objects(component, SH.parameter):
                for path in self._graph.objects(parameter, SH.path):
                    self._components.setdefault(path, []).append(component)

    def reason(self):
        """What can see it, in words, or None."""
        entries = self._entries()
        for shape in entries & self._classes:
            return f"a shape has the target {shape.n3()}"
        waiting = [(shape, self._starts_at_literals(shape)) for shape in entries]
        visited = {}
        while waiting:
            node, literal = waiting.pop()
            if visited.get(node, -1) >= literal:
                continue
            visited[node] = literal
            for predicate, value in self._graph.predicate_objects(node):
                found = self._sees(node, predicate, value, literal, waiting)
                if found:
                    return found
        return None

    def _entries(self):
        graph = self._graph
        found = {shape for kind in _SHAPES for shape in graph.subjects(RDF.type, kind)}
        for predicate in (SH.targetNode, SH.targetClass, SH.targetSubjectsOf, SH.targetObjectsOf):
            found |= set(graph.subjects(predicate, None))
        found |= set(graph.subjects(SH.target, None)) | set(graph.subjects(SH.rule, None))
        # A shape that others refer to counts with what refers to it.
        targets = (SH.target, SH.targetNode, SH.targetClass, SH.targetObjectsOf, _TARGET_WHERE)
        return self._selected | {
            shape
            for shape in found
            if any((shape, target, None) in graph for target in targets)
            or (shape, SH.targetSubjectsOf, None) in graph
            or (shape, RDF.type, RDFS.Class) in graph
            or (shape, RDF.type, OWL.Class) in graph
        }

    def _starts_at_literals(self, shape):
        graph = self._graph
        return (
            self._literal_focus
            or any((shape, p, None) in graph for p in (SH.target, SH.targetObjectsOf))
            or any(isinstance(node, Literal) for node in graph.objects(shape, SH.targetNode))
        )

    def _sees(self, node, predicate, value, literal, waiting):
        """Look at one statement of a shape, and add to `waiting` what it leads to."""
        if predicate in self._functions:
            waiting.append((predicate, True))
        for component in self._components.get(predicate, ()):
            waiting.append((component, True))
        if predicate == RDF.type:
            # A target type has a query.
            if value not in _SHAPES and (value, None, None) in self._graph:
                waiting.append((value, True))
            return None
        if predicate == _TARGET_WHERE:
            return "a shape has sh:targetWhere"
        if predicate == SH.closed:
            # In a property shape, it is about the values.
            literal = literal or (node, SH.path, None) in self._graph
            return "a closed shape can apply to a literal" if literal and value.value else None
        if predicate in _NAMES_ONLY or predicate in RDFS or predicate in OWL:
            return None
        if predicate in _QUERIES:
            return self._query(str(value), literal, waiting)
        if predicate == _SPARQL_EXPRESSION:
            return "a shape has sh:sparqlExpr"
        if value in _ABOUT_LITERALS and predicate in _COMPARED and not literal:
            return None
        if value in _ABOUT_LITERALS or value in self._classes:
            return f"a shape uses {value.n3()}"
        if not isinstance(value, Literal):
            # Below a path, a shape is about the values, and those can be literals.
            of_focus = (node, SH.path, None) not in self._graph
            same = predicate == SH.sparql or (
                of_focus and (predicate in _SAME_FOCUS or predicate in _OF_VALUES)
            )
            waiting.append((value, literal if same else True))
        return None

    def _query(self, text, literal, waiting):
        # $PATH stands for the path of a shape. If none names rdf:type, it is like any property.
        if not any((None, None, name) in self._graph for name in _ABOUT_LITERALS):
            text = _PATH.sub("<urn:path>", text)
        meanings = [
            [(prefix, namespace) for namespace in sorted(namespaces)]
            for prefix, namespaces in self._prefixes.items()
            if f"{prefix}:" in text
        ]
        if prod(map(len, meanings)) > _MOST_MEANINGS:
            return "a query cannot be read beforehand"
        found = [
            self._judged(_translated(text, dict(prefixes), None), literal, waiting)
            for prefixes in product(*meanings)
        ]
        return next(filter(None, found), None)

    def _judged(self, query, literal, waiting, known=frozenset()):
        """What a translated query can match, in words, or None.

        `known` are variables that have no literal as their value.
        """
        if query is None:
            return "a query cannot be read beforehand"
        try:
            # All of it has to be known before any of it is used.
            found = list(parts(query.algebra, (known,)))
        except UnknownPart:
            return "a query cannot be judged beforehand"
        return self._judged_parts(found, literal, waiting)

    def _judged_parts(self, found, literal, waiting):
        reason = None
        for part, beside in found:
            if part.name == "Function":
                if part.iri in self._functions:
                    waiting.append((part.iri, True))
                elif part.iri in _get_the_data():
                    return "a query calls a function that can read the data"
            elif reason or part.name != "BGP":
                continue
            elif self._matches(part.triples, literal, self._known(beside)):
                reason = "a query can match the type of a literal"
        return reason

    def _known(self, beside):
        """The variables that are no literal in all that stands beside a part."""
        return frozenset().union(*map(self._bound, beside))

    def look(self, text, prefixes, base=None, known=frozenset()):
        """Whether a query of a function in Python can match a missing statement.

        Its names mean what the function says, whatever the shapes call them. Also returns the
        translated query if this was the first look at it, so that RDFLib need not read it again.
        It can be used once only: RDFLib keeps values in it while it runs.
        """
        key = text, tuple(prefixes.items()), base, known, _get_the_data()
        query = None
        if key not in self._looked_at:
            query, called = _translated(text, prefixes, base), []
            if len(self._looked_at) >= _MOST_REMEMBERED:
                self._looked_at.clear()
            sees = self._judged(query, True, called, known) is not None or bool(called)
            self._looked_at[key] = sees
            return sees, query
        return self._looked_at[key], None

    def _bound(self, part):
        """The variables that have a value in every row of this part, and never a literal."""
        if isinstance(part, frozenset):
            return part
        if part.name == "BGP":
            found = self._no_literals([self._simpler(*triple) for triple in part.triples])
            return frozenset(name for name in found if isinstance(name, Variable))
        if part.name == "Join":
            return self._bound(part.p1) | self._bound(part.p2)
        if part.name == "Union":
            return self._bound(part.p1) & self._bound(part.p2)
        if part.name in ("LeftJoin", "Minus"):
            return self._bound(part.p1)
        if part.name in ("Filter", "Extend", "Graph"):
            return self._bound(part.p)
        return frozenset()

    def follows(self, subject, path, value):
        """Whether this path of a function in Python can go by a missing statement."""
        given = (Variable("s") if subject is None else subject, path)
        return self._matches([(*given, Variable("v") if value is None else value)], True)

    def _simpler(self, subject, path, value):
        """The same pattern, without steps from or to a class that no literal has."""
        while isinstance(path, (InvPath, SequencePath)):
            if isinstance(path, InvPath):
                subject, path, value = value, path.arg, subject
                continue
            steps = list(path.args)
            if self._is_other_class(value):
                while len(steps) > 1 and _is_to_superclasses(steps[-1]):
                    steps.pop()
                if steps == [RDF.type]:
                    return subject, RDF.type, value
                if steps[-1] == RDF.type:
                    steps.pop()
                    value = Variable("instance")
                else:
                    steps = list(path.args)
            first = steps[0]
            if (
                len(steps) > 1
                and self._is_other_class(subject)
                and isinstance(first, InvPath)
                and first.arg == RDF.type
            ):
                # Any name will do for its instances: none is a literal.
                steps, subject = steps[1:], URIRef("urn:instance")
            if len(steps) == len(path.args):
                break
            path = steps[0] if len(steps) == 1 else SequencePath(*steps)
        return subject, path, value

    def _no_literals(self, triples):
        """The subjects that are no literal: inference would have said more about that one."""
        return {
            subject
            for subject, predicate, value in triples
            if (isinstance(predicate, URIRef) and predicate not in _ABOUT_LITERALS)
            or (predicate == RDF.type and self._is_other_class(value))
        }

    def _matches(self, triples, literal, known=frozenset()):
        """Whether a basic graph pattern can match a statement about a literal."""
        triples = [self._simpler(*triple) for triple in triples]
        no_literal = self._no_literals(triples) | known | (set() if literal else {_THIS})
        return any(
            not isinstance(subject, URIRef)
            and subject not in no_literal
            and self._reaches(predicate, value)
            or _reaches_backwards(predicate)
            for subject, predicate, value in triples
        )

    def _is_other_class(self, value):
        return isinstance(value, URIRef) and value not in self._classes

    def _reaches(self, predicate, value):
        if isinstance(predicate, SequencePath) and predicate.args[0] == RDF.type:
            # rdf:type/rdfs:subClassOf*: a literal has no class that inference left out.
            supers = all(map(_is_to_superclasses, predicate.args[1:]))
            return not supers or not self._is_other_class(value)
        if predicate == RDF.type:
            return not self._is_other_class(value)
        if isinstance(predicate, URIRef):
            return predicate == OWL.sameAs
        if isinstance(predicate, MulPath) and predicate.zero and not isinstance(value, URIRef):
            return True
        return isinstance(predicate, (Variable, NegatedPath)) or bool(
            _names(predicate) & _ABOUT_LITERALS
        )


_TARGET_WHERE = URIRef(f"{SH}targetWhere")
_SPARQL_EXPRESSION = URIRef(f"{SH}sparqlExpr")


def _is_to_superclasses(step):
    return isinstance(step, MulPath) and step.path == RDFS.subClassOf


def _reaches_backwards(predicate):
    """Whether a path can come at a literal from its class, or at one after its first step."""
    if isinstance(predicate, (URIRef, Variable)):
        return False
    if isinstance(predicate, SequencePath) and predicate.args[0] == RDF.type:
        return any(_names(step) & _ABOUT_LITERALS for step in predicate.args[1:])
    return isinstance(predicate, NegatedPath) or bool(_names(predicate) & _ABOUT_LITERALS)


def _names(path):
    if isinstance(path, URIRef):
        return {path}
    if isinstance(path, InvPath):
        return _names(path.arg)
    if isinstance(path, MulPath):
        return _names(path.path)
    if isinstance(path, (SequencePath, AlternativePath)):
        return set().union(*map(_names, path.args))
    # A negated path matches whatever it doesn't name.
    return set(_ABOUT_LITERALS)


def _get_the_data():
    """The functions that the program registered with RDFLib and that get more than arguments."""
    load("rdflib.plugins.sparql")
    from rdflib.plugins.sparql.operators import _CUSTOM_FUNCTIONS

    # RDFLib registers its casts in the same way.
    return frozenset(
        name for name, (_, raw) in _CUSTOM_FUNCTIONS.items() if raw and name not in XSD
    )


def _translated(text, prefixes, base):
    """The query as RDFLib runs it, or None if RDFLib cannot read it."""
    # Only this needs RDFLib's SPARQL parser, which takes long to load.
    load("rdflib.plugins.sparql")
    from rdflib.plugins.sparql.algebra import translateQuery
    from rdflib.plugins.sparql.parser import parseQuery

    try:
        with READING_SPARQL:
            return translateQuery(parseQuery(text), base, prefixes)
    except Exception:  # noqa: BLE001 - whatever RDFLib cannot read, we cannot judge
        return None


class Watch:
    """Whether JavaScript or Python read something that would show a missing statement."""

    def __init__(self, readers, classes, new=None):
        self._readers = readers
        self._classes = classes
        # A missing statement that is not plain from the literal itself.
        self.new = new
        # They asked for what is missing; or they read everything, which may not matter.
        self.asked = self.seen = False
        # What to do if a function has kept the data and reads it after its call.
        self.afterwards = None

    def pattern(self, subject, predicate, value):
        if subject is predicate is value is None:
            self.anything()
        elif isinstance(predicate, Path):
            if self._readers.follows(subject, predicate, value):
                self._ask()
        elif (
            (subject is None or isinstance(subject, Literal))
            and (not isinstance(predicate, URIRef) or predicate in _ABOUT_LITERALS)
            and (value is None or value in self._classes or isinstance(value, Literal))
        ):
            self._ask()

    def query(self, query, prefixes, base, bindings, processor):
        """Look at a query, and return what RDFLib has to run."""
        load("rdflib.plugins.sparql")
        from rdflib.plugins.sparql import CUSTOM_EVALS

        # A prepared query has names of its own, another processor its own rules, and the
        # program can give RDFLib its own evaluation of a pattern. None of these can be judged.
        if not isinstance(query, str) or processor != "sparql" or CUSTOM_EVALS:
            self._ask()
            return query
        no_literals = (n for n, v in (bindings or {}).items() if isinstance(v, (URIRef, BNode)))
        sees, translated = self._readers.look(
            query, prefixes, base, frozenset(map(Variable, no_literals))
        )
        if sees:
            self._ask()
        return translated or query

    def anything(self):
        self.seen = True
        self._tell()

    def _ask(self):
        self.asked = True
        self._tell()

    def _tell(self):
        if self.afterwards is not None:
            self.afterwards()


class WatchedData(RdfLibDataGraph):
    """The data for JavaScript and Python, which notes whether they look at types of literals."""

    # What says nothing about statements, and what notes for itself what it reads.
    _NAMES = frozenset({"identifier", "bind", "namespaces", "namespace_manager"})
    _QUIET = frozenset(
        {"is_multigraph", "is_oxigraph", "triples", "objects", "subjects", "value", "query"}
        | {"predicate_objects", "subject_objects"}
    )

    def __new__(cls, graph, watch):
        self = super().__new__(cls, graph.store)
        self.is_oxigraph = False
        return self

    def __init__(self, graph, watch):
        super().__init__(graph.store, graph)
        self._watch = watch

    def __getattribute__(self, name):
        own = object.__getattribute__(self, "__dict__")
        if "_watch" in own and not name.startswith("__"):
            if name in type(self)._NAMES:
                return getattr(own["impl"], name)
            if name not in type(self)._QUIET:
                own["_watch"].anything()
        return object.__getattribute__(self, name)

    def triples(self, triple):
        own = object.__getattribute__(self, "__dict__")
        own["_watch"].pattern(*triple)
        return own["impl"].triples(triple)

    def __contains__(self, triple):
        return any(True for _ in self.triples(triple))

    def objects(self, subject=None, predicate=None, unique=False):
        own = object.__getattribute__(self, "__dict__")
        for item in subject if isinstance(subject, (list, tuple)) else [subject]:
            own["_watch"].pattern(item, predicate, None)
            yield from own["impl"].objects(item, predicate, unique=unique)

    def subjects(self, predicate=None, object=None, unique=False):
        own = Dataset.__getattribute__(self, "__dict__")
        for item in object if isinstance(object, (list, tuple)) else [object]:
            own["_watch"].pattern(None, predicate, item)
            yield from own["impl"].subjects(predicate, item, unique=unique)

    def value(self, subject=None, predicate=RDF.value, object=None, *args, **kwargs):
        own = Dataset.__getattribute__(self, "__dict__")
        own["_watch"].pattern(subject, predicate, object)
        return own["impl"].value(subject, predicate, object, *args, **kwargs)

    def predicate_objects(self, subject, unique=False):
        own = object.__getattribute__(self, "__dict__")
        own["_watch"].pattern(subject, None, None)
        return own["impl"].predicate_objects(subject, unique=unique)

    def subject_objects(self, predicate, unique=False):
        own = object.__getattribute__(self, "__dict__")
        own["_watch"].pattern(None, predicate, None)
        return own["impl"].subject_objects(predicate, unique=unique)

    def query(
        self,
        query_object,
        processor="sparql",
        result="sparql",
        initNs=None,
        initBindings=None,
        use_store_provided=True,
        **kwargs,
    ):
        own = object.__getattribute__(self, "__dict__")
        if not use_store_provided:
            StoreQueries.check(own["impl"], query_object, initNs, kwargs)
        # As in RDFLib, initNs replaces the prefixes of the graph.
        prefixes = initNs or dict(own["impl"].namespaces())
        query = own["_watch"].query(
            query_object, prefixes, kwargs.get("base"), initBindings, processor
        )
        return own["impl"].query(
            query, processor, result, initNs, initBindings, use_store_provided, **kwargs
        )
