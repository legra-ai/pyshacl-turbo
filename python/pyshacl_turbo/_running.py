"""The part of a shapes graph that one call can run.

Inference cannot go on when a shape calls JavaScript or Python for data with literals. What
only a deactivated shape or a shape outside ``use_shapes`` calls is not called, and rules
don't run the constraints of shapes. When in doubt a statement stays: a statement too many
costs an answer, but one too few could hide a call.
"""

from rdflib import BNode, Literal, URIRef
from rdflib.graph import Graph
from rdflib.namespace import RDF, RDFS, SH

# What people read; a function that is named there is not called.
_ANNOTATIONS = {
    *(RDFS.comment, RDFS.isDefinedBy, RDFS.label, RDFS.seeAlso),
    *(SH.description, SH.message, SH.name),
}
_RULES = {SH.JSRule, SH.TripleRule, SH.SPARQLRule}
_SHAPES = {SH.NodeShape, SH.PropertyShape}
_TARGETS = {
    *(SH.target, SH.targetNode, SH.targetClass, SH.targetSubjectsOf, SH.targetObjectsOf),
    URIRef(f"{SH}targetWhere"),
}
# What rules read of the shape that they belong to. A deactivated shape still has its rules.
_FOR_RULES = _TARGETS | {
    *(RDF.type, RDFS.subClassOf, SH.path, SH.rule, SH.order, SH.deactivated),
}

# What pySHACL reads of each shape while it loads them, besides its targets.
_OF_ANY_SHAPE = {
    *(SH.path, SH["and"], SH["or"], SH.xone, SH.deactivated),
    *(SH.alternativePath, SH.inversePath),
    *(SH.oneOrMorePath, SH.zeroOrMorePath, SH.zeroOrOnePath),
}


def is_deactivated(graph, node):
    return any(value.toPython() is True for value in graph.objects(node, SH.deactivated))


def is_idle_rule(graph, rule, kinds=frozenset({SH.JSRule})):
    """Whether a rule of these kinds, normally one in JavaScript, is deactivated."""
    types = set(graph.objects(rule, RDF.type)) & _RULES
    # A rule of two kinds is an error, also when it is deactivated.
    return len(types) == 1 and types <= kinds and is_deactivated(graph, rule)


def running_part(graph, selected=(), *, rules=False):
    """What validation can run of these shapes, or with `rules` the rules alone."""
    result = Graph(bind_namespaces="none")
    for prefix, namespace in graph.namespaces():
        result.bind(prefix, namespace)
    declared, whole, for_rules = _starts(graph, {URIRef(name) for name in selected}, rules)
    for shape in for_rules:
        _copy(graph, shape, _FOR_RULES, result, whole)
    whole += declared
    seen = set()
    while whole:
        node = whole.pop()
        if node in seen:
            continue
        seen.add(node)
        only = _FOR_RULES if node not in declared and is_deactivated(graph, node) else None
        _copy(graph, node, only, result, whole)
    return result


def without_constraints(graph, selected=()):
    """These shapes for rules alone, which don't look at the constraints of a shape.

    What makes a node a shape stays everywhere, as pySHACL loads all shapes before the rules run.
    """
    result = running_part(graph, selected, rules=True)
    for subject, predicate, value in graph.triples((None, None, None)):
        if predicate in _OF_ANY_SHAPE or predicate in RDF:
            result.add((subject, predicate, value))
    return result


def _starts(graph, selected, rules):
    """The declarations, the shapes that run, and those of which only the rules run."""
    typed = {shape for kind in _SHAPES for shape in graph.subjects(RDF.type, kind)}
    entries = {s for p in (*_TARGETS, SH.rule) for s in graph.subjects(p, None)}
    nodes, referenced = set(), set()
    # The graph can be one of our wrappers, whose subjects and objects need a pattern.
    for subject, _, value in graph.triples((None, None, None)):
        nodes.add(subject)
        referenced.add(value)
    declared, whole, for_rules = set(), [], []
    for node in nodes:
        if node not in typed and node not in entries:
            # A declaration, or a shape that only its use makes one.
            if node not in referenced or not isinstance(node, BNode):
                declared.add(node)
        elif selected and node not in selected:
            continue
        elif not rules or node not in typed:
            if node in entries or node not in referenced or not isinstance(node, BNode):
                whole.append(node)
        elif selected or (node, SH.rule, None) in graph:
            for_rules.append(node)
    return declared, whole, for_rules


def _copy(graph, node, only, result, whole):
    for _, predicate, value in graph.triples((node, None, None)):
        if predicate in _ANNOTATIONS or (only is not None and predicate not in only):
            continue
        if predicate == SH.js and is_deactivated(graph, value):
            continue
        if predicate == SH.rule and is_idle_rule(graph, value, _RULES):
            continue
        result.add((node, predicate, value))
        if not isinstance(value, Literal):
            whole.append(value)
