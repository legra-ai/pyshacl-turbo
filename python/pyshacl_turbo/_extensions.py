"""The extension host the native engine calls back into (ADR 0009 amendment).

Validation stays native. The engine calls this host only at pySHACL's extension
points: a SHACL function registered on the ShapesGraph (or a SHACL-JS function)
called from a node expression or SPARQL, an ``sh:target`` declaration that is
not a SPARQL target, the custom constraints of a shape (Python-registered
constraint components, SHACL-JS constraints and components) and SHACL-JS rules.
Each call uses pySHACL 0.40.2's own objects and argument conventions, and its
exceptions propagate unchanged.

Terms cross the boundary as exact term records ``(kind, value, datatype,
language)``; native blank node identifiers are the RDFLib ones.
"""

from contextlib import contextmanager
from contextvars import ContextVar
from functools import cache, partial

from pyshacl_turbo_ported.consts import SH
from rdflib import BNode, Literal, URIRef
from rdflib.namespace import RDF, RDFS

from ._changes import Changes
from ._javascript import javascript_needs
from ._literal_facts import WatchedData
from ._loading import load
from ._store_queries import StoreQueries
from .errors import ReportableRuntimeError, RuleLoadError, ShapeLoadError
from .graph_abstraction import DataGraph
from .pytypes import SHACLExecutor
from .rdf import decode

# The functions of the shapes of the validation or expansion that runs here.
_AROUND = ContextVar("functions of the running validation", default=None)
_JS_TYPES = frozenset((SH.JSTarget,))


def term(record):
    """The RDFLib term of a native term record."""
    kind, value, datatype, language = record
    if kind == 0:
        return URIRef(value)
    if kind == 1:
        return BNode(value)
    return Literal(value, language, URIRef(datatype) if datatype else None, normalize=False)


def record(node):
    """The native term record of an RDFLib term."""
    if isinstance(node, URIRef):
        return (0, str(node), None, None)
    if isinstance(node, BNode):
        return (1, str(node), None, None)
    if isinstance(node, Literal):
        datatype = str(node.datatype) if node.datatype is not None and not node.language else None
        return (2, str(node), datatype, node.language)
    raise TypeError(f"Extension returned {node!r} where an RDF term is required")


def _has(values):
    return next(iter(values), None) is not None


def _optional_record(node):
    return None if node is None else record(node)


def _node(value):
    # pySHACL result triples carry some objects as (graph, node) pairs.
    return value[1] if isinstance(value, tuple) else value


class ExtensionHost:
    """pySHACL's registered extensions of one ShapesGraph, for one validation."""

    def __init__(self, shapes_graph, *, js=False):
        self.sg = shapes_graph
        self.js = bool(js or shapes_graph.js_enabled)
        if self.js:
            # pySHACL imports its SHACL-JS constraint (and so pyduktape2) as soon as
            # a shape validates with JavaScript enabled; a missing pyduktape2 fails here.
            load("pyshacl_turbo_ported.extras.js.constraint")
        self.executor = SHACLExecutor(advanced_mode=True)
        self._functions = {}
        self._custom = None
        self._rules = {}
        # The prefixes of the data, for the queries of a function in Python.
        self.namespaces = {}
        # The functions of the shapes, for those queries.
        self._shape_functions = None
        # Refuses to look for one graph of a dataset.
        self.one_graph = None
        # Notes what functions change in the data, if that has to reach the caller.
        self.changes = Changes(writes=False)
        # Notes what is read of the data, if statements about literals are missing there.
        self.watch = None
        self._suitable = {}

    @classmethod
    def required(cls, shapes_graph, uses_extensions, *, js=False, advanced=False):
        """A host when validation needs one, else None (fully native validation)."""
        if not (uses_extensions or js or shapes_graph._registered_extensions()):
            return None
        host = cls(shapes_graph, js=js)
        if advanced:
            host._gather_like_reference()
        return host

    def _gather_like_reference(self):
        """Fail where pySHACL's advanced-mode gathering fails before validating."""
        functions = set(self.sg.subjects(RDF.type, SH.SHACLFunction))
        functions -= set(self.sg.subjects(RDF.type, SH.SPARQLFunction))
        if self.js:
            functions -= set(self.sg.subjects(RDF.type, SH.JSFunction))
        if functions:
            # pySHACL 0.40.2 takes len() of a generator for every remaining SHACLFunction.
            raise TypeError("object of type 'generator' has no len()")
        if not self.js:
            self._refuse_javascript_rules()

    def _refuse_javascript_rules(self):
        # pySHACL gathers rules before validating: a JSRule without JavaScript fails then.
        for _, rule in self.sg.subject_objects(SH.rule):
            if (rule, RDF.type, SH.JSRule) in self.sg.graph:
                raise RuleLoadError(
                    "when using sh:rule, the Rule must be defined as either a TripleRule or "
                    f"SPARQLRule. This one is in JavaScript. {javascript_needs()}.",
                    "https://www.w3.org/TR/shacl-af/#rules-syntax",
                )

    # Data
    @contextmanager
    def running(self, namespaces, *, advanced):
        """The context for a validation or expansion with data that has these prefixes."""
        self.namespaces = namespaces
        around = _AROUND.get()
        # Only a query needs them, and RDFLib's SPARQL engine with them, which takes long to load.
        find = partial(self._find_shape_functions, around, advanced=advanced)
        self._shape_functions = cache(find)
        token = _AROUND.set(self._shape_functions)
        try:
            yield
        finally:
            _AROUND.reset(token)

    def _find_shape_functions(self, around, *, advanced):
        """The functions of the shapes that a query can call. There can be none."""
        around = around() if around else None
        kinds = [SH.SPARQLFunction, SH.JSFunction] if self.js else [SH.SPARQLFunction]
        own = advanced and any(_has(self.sg.graph.subjects(RDF.type, k)) for k in kinds)
        load("pyshacl_turbo._shape_functions")
        from ._shape_functions import ShapeFunctions

        # Without any, queries are still read one at a time there.
        return ShapeFunctions(self.sg if own else None, js=self.js, around=around)

    def data(self, converted):
        """The data graph a callback receives, as pySHACL passes it."""
        graph = decode(converted, {}, preserve_ids=True)
        for prefix, namespace in self.namespaces.items():
            graph.bind(prefix, namespace, replace=True)
        StoreQueries.add(graph, self._shape_functions, self.one_graph)
        self.changes.note(graph)
        if self.watch is not None:
            return WatchedData(graph, self.watch)
        return DataGraph.from_rdflib(graph)

    # Functions
    def _function(self, name):
        if name in self._functions:
            return self._functions[name]
        found = None
        registered = self.sg._shacl_functions.get(name)
        node = URIRef(name)
        if registered is not None:
            found = registered
        elif self.js and (node, RDF.type, SH.JSFunction) in self.sg.graph:
            load("pyshacl_turbo_ported.extras.js.function")
            from pyshacl_turbo_ported.extras.js.function import JSFunction

            function = JSFunction(node, self.sg)
            found = (function.execute, function.get_optional_map())
        self._functions[name] = found
        return found

    def function(self, name):
        found = self._function(name)
        return None if found is None else [bool(optional) for optional in found[1]]

    def call_function(self, data, name, arguments):
        function, _ = self._function(name)
        value = function(data, *(_optional_term(a) for a in arguments))
        self.changes.ended(URIRef(name))
        # A SHACL-JS function that returns an RDF term gives the object that stands for the term
        # in JavaScript. pySHACL uses that object itself, and so an IRI made from its repr().
        return _optional_record(getattr(value, "inner", value))

    # Targets
    def targets(self, data, shape, declaration):
        shape, declaration = term(shape), term(declaration)
        # The engine keeps sh:select and sh:SPARQLTarget declarations to itself.
        types = set(self.sg.objects(declaration, RDF.type))
        if _has(self.sg.objects(declaration, SH.jsFunctionName)) or types & _JS_TYPES:
            if not self.js:
                # pySHACL 0.40.2 stops here too, with KeyError: 'type'.
                raise ReportableRuntimeError(
                    f"The target {declaration.n3()} of the shape {shape.n3()} is in JavaScript. "
                    f"{javascript_needs()}."
                )
            load("pyshacl_turbo_ported.extras.js.target")
            from pyshacl_turbo_ported.extras.js.target import JSTarget

            found = JSTarget(self.sg, declaration).find_targets(data)
            self.changes.ended(declaration)
            return [record(node) for node in found]
        for target_type in types:
            registered = self.sg._shacl_target_types.get(str(target_type))
            if registered is not None:
                return self._bound_targets(registered, shape, declaration, data)
            if (target_type, RDFS.subClassOf, SH.Target) not in self.sg.graph:
                continue
            declared = set(self.sg.objects(target_type, RDF.type))
            if SH.SPARQLTargetType in declared:
                return None
            if self.js and SH.JSTargetType in declared:
                load("pyshacl_turbo_ported.extras.js.target")
                from pyshacl_turbo_ported.extras.js.target import JSTargetType

                return self._bound_targets(
                    JSTargetType(target_type, self.sg), shape, declaration, data
                )
        unknown = "None of these types match a TargetType: {}".format(" ".join(types))
        if any((t, RDF.type, SH.JSTargetType) in self.sg.graph for t in types):
            unknown += f". It is in JavaScript. {javascript_needs()}."
        raise ShapeLoadError(
            unknown,
            "https://www.w3.org/TR/shacl-af/#SPARQLTargetType",
        )

    def _bound_targets(self, target_type, shape, declaration, data):
        bound = target_type.bind(self._shape(shape), declaration)
        results = bound.find_targets(data)
        self.changes.ended(declaration)
        if bound.shacl_constraint_class() == SH.JSTargetType:
            return [record(node) for node in results]
        if not results or len(results.bindings) < 1:
            return []
        return [record(row["this"]) for row in results]

    def _shape(self, node):
        return self.sg.shapes_from_uris([node])[0]

    # Constraints
    def _components(self):
        if self._custom is None:
            if self.js and not self.sg.js_enabled:
                self.sg.enable_js()
            self._custom = _python_components(self.sg.custom_constraints)
        return self._custom

    def _applicable(self, shape):
        found = []
        for component in self._suitable_components(shape):
            mandatory = (p for p in component.parameters if not p.optional)
            if all(_has(self.sg.objects(shape, p.path())) for p in mandatory):
                found.append(component)
        return found

    def _suitable_components(self, shape):
        """The components that this host evaluates for this kind of shape."""
        components = self._components()
        if not self.js:
            return components
        property_shape = _has(self.sg.graph.objects(shape, SH.path))
        if property_shape not in self._suitable:
            # DASH alone declares many components, and there can be thousands of shapes.
            others = (c for c in self.sg.custom_constraints if c not in components)
            self._suitable[property_shape] = components + [
                _in_javascript(c) for c in others if self._needs_javascript(c, property_shape)
            ]
        return self._suitable[property_shape]

    def _needs_javascript(self, component, property_shape):
        """Whether a component that has SPARQL has only JavaScript for this kind of shape."""
        role = component.property_validators if property_shape else component.node_validators
        suitable = role | component.validators
        return bool(suitable) and not any(_in_sparql(self.sg.graph, v) for v in suitable)

    def runs_validator(self, shape, component):
        """Whether this host evaluates a component that has only JavaScript for `shape`.

        The engine asks this for each such component. Without JavaScript it is ignored.
        """
        return self.js

    def constrains(self, shape):
        node = term(shape)
        return bool((self.js and _has(self.sg.objects(node, SH.js))) or self._applicable(node))

    def validate(self, data, shape, focus_values):
        node = term(shape)
        shape = self._shape(node)
        focus_value_nodes = {
            term(focus): {term(value) for value in values} for focus, values in focus_values
        }
        reports = []
        if self.js and _has(self.sg.objects(node, SH.js)):
            load("pyshacl_turbo_ported.extras.js.constraint")
            from pyshacl_turbo_ported.extras.js.constraint import JSConstraint

            constraint = JSConstraint(shape)
            reports.extend(
                constraint.evaluate(self.executor, data, focus_value_nodes, [shape, constraint])[1]
            )
        for component in self._applicable(node):
            validator = component.make_validator_for_shape(shape)
            reports.extend(
                validator.evaluate(self.executor, data, focus_value_nodes, [shape, validator])[1]
            )
        self.changes.ended(node)
        return [_result(report) for report in reports]

    def take_changes(self):
        """What functions have added, and removed of that, since the last rule.

        rdflib-turbo asks for it after each rule.
        """
        return tuple(
            [tuple(map(record, triple)) for triple in triples] for triples in self.changes.take()
        )

    # Rules
    def rule(self, data, shape, rule, focus):
        node = term(rule)
        executable = self._rules.get(node)
        if executable is None:
            load("pyshacl_turbo_ported.extras.js.js_executable")
            from pyshacl_turbo_ported.extras.js.js_executable import JSExecutable

            executable = self._rules[node] = JSExecutable(self.sg, node)
        triples = executable.execute(data, {"this": term(focus)}, mode="construct")["_result"]
        self.changes.ended(node)
        if triples is None or not isinstance(triples, (list, tuple)):
            return []
        return [tuple(record(t) for t in triple[:3]) for triple in triples]


def _optional_term(value):
    return None if value is None else term(value)


def _python_components(components):
    """Custom constraint components the native engine does not evaluate itself.

    The engine evaluates each component that has a validator in SPARQL, in whatever role. The
    class that pySHACL gives a component cannot tell: it depends on the order of a set when a
    component, as in DASH, has validators in SPARQL and in JavaScript.
    """
    return [c for c in components if not any(_in_sparql(c.sg.graph, v) for v in _validators(c))]


def _in_javascript(component):
    """The same component with its validators in JavaScript only."""
    load("pyshacl_turbo_ported.extras.js.constraint_component")
    from pyshacl_turbo_ported.extras.js.constraint_component import JSConstraintComponent

    graph = component.sg.graph
    roles = (component.validators, component.node_validators, component.property_validators)
    return JSConstraintComponent(
        component.sg,
        component.node,
        component.parameters,
        *({v for v in role if not _in_sparql(graph, v)} for role in roles),
    )


def _validators(component):
    # A component registered in Python may have lists.
    yield from component.validators
    yield from component.node_validators
    yield from component.property_validators


def _in_sparql(graph, validator):
    """Whether a validator is in SPARQL, read as pySHACL's component factory does."""
    types = set(graph.objects(validator, RDF.type))
    if types & {SH.SPARQLAskValidator, SH.SPARQLSelectValidator}:
        return True
    return SH.JSValidator not in types and (
        _has(graph.objects(validator, SH.ask)) or _has(graph.objects(validator, SH.select))
    )


def _result(report):
    text, result, triples = report
    values = {}
    messages = []
    for subject, predicate, value in triples:
        if subject != result:
            continue
        if predicate == SH.resultMessage:
            messages.append(record(_node(value)))
        else:
            values[predicate] = _node(value)
    return (
        record(values[SH.focusNode]),
        record(values[SH.sourceConstraintComponent]),
        _optional_record(values.get(SH.value)),
        _optional_record(values.get(SH.resultPath)),
        _optional_record(values.get(SH.sourceConstraint)),
        messages,
        text,
    )
