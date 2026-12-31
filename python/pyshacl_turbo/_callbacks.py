"""Inference together with JavaScript or Python functions that a shape calls.

Inference says something about literals, such as that ``"x"`` is an ``ex:Val``. The data that
JavaScript and Python get has no place for that, so validation could miss violations without
a word. Until rdflib-turbo can call them on its own graphs, such a call stops with an error
if a shape could see the difference; `_literal_facts` decides that.
"""

from copy import copy
from uuid import uuid4

from rdflib import Literal, URIRef
from rdflib.graph import Dataset, Graph
from rdflib.namespace import RDF, SH
from rdflib_turbo import DirectionalLiteral, TripleTerm

from . import _native
from ._inferred import _add, _rows
from ._literal_facts import Readers, Watch, lost_facts
from ._running import is_idle_rule
from ._shape_warnings import warn
from .graph_abstraction import DataGraph
from .rdf import _decoded_dataset
from .term_input import new_term, no_term_in_rdflib

_VALIDATORS = (SH.validator, SH.nodeValidator, SH.propertyValidator)


def mentions_javascript(graph):
    """Whether a shapes graph has a constraint in JavaScript or names such a function."""
    return (None, SH.js, None) in graph or (None, SH.jsFunctionName, None) in graph


def calls_javascript(graph):
    """Whether a node expression calls a function that has JavaScript, by its name."""
    return any((None, name, None) in graph for name in graph.subjects(RDF.type, SH.JSFunction))


def _registered(program):
    shapes_graph = program._shapes_graph
    return shapes_graph._registered_in_use() if shapes_graph is not None else []


def _called(program):
    """What the shapes call, in words, or None for a component or target type of nobody."""
    called = []
    if program._uses_extensions and mentions_javascript(program.graph):
        called.append("JavaScript")
    names = _registered(program)
    if names:
        called.append(f"what is registered in Python as {', '.join(names)}")
    return " and ".join(called) or None


def inference_refused(inference, program, *, literals=None):
    """The error for inference with a program whose shapes call JavaScript or Python."""
    called = _called(program) or "a constraint component or target type in Python"
    return NotImplementedError(
        f"Inference ({inference}) is not supported yet when validation has to call "
        f"{called}{' and the data has literals' if literals else ''}: the inferred "
        f"data would be incomplete{f' ({literals})' if literals else ''}. Take the JavaScript "
        "and the registered functions out of the "
        "shapes graph and leave out js=True; shapes that need them must be validated separately. "
        "Without inference, violations that depend on inferred facts are missed."
    )


def already_inferred(program, statement):
    """The error for data with a literal as subject, if a shape calls JavaScript or Python."""
    called = _called(program) or "a constraint component or target type in Python"
    return NotImplementedError(
        f"The data has a literal as subject: {' '.join(term.n3() for term in statement)}. "
        "Inference by owlrl adds such statements. They are not supported yet when validation has "
        f"to call {called}. Validate the graph as it was before that inference, with inference=, "
        'for example inference="owlrl".'
    )


def _no_place_for(statement):
    return f"it has no place for {' '.join(term.n3() for term in statement)}"


class HiddenJavaScript:
    """A shapes graph whose JavaScript the engine doesn't notice.

    ``sh:js``, and ``sh:rule`` for a deactivated rule in JavaScript, get a name that the
    engine doesn't know, because a report describes a blank node with all its properties:
    `restore` puts the right name back there. Validators and functions in JavaScript are
    left out, as no report describes them.
    """

    def __init__(self, graph):
        self._names = {name: URIRef(f"{name}{uuid4().hex}") for name in (SH.js, SH.rule)}
        self.graph = Graph(bind_namespaces="none")
        for prefix, namespace in graph.namespaces():
            self.graph.bind(prefix, namespace)
        in_javascript = set(graph.subjects(RDF.type, SH.JSValidator))
        for s, p, o in graph.triples((None, None, None)):
            if (p in _VALIDATORS and o in in_javascript) or (p, o) == (RDF.type, SH.JSFunction):
                continue
            if p == SH.js or (p == SH.rule and is_idle_rule(graph, o)):
                p = self._names[p]
            self.graph.add((s, p, o))

    def restore(self, conforms, report, text):
        for name, hidden in self._names.items():
            for s, p, o in list(report.triples((None, hidden, None))):
                report.remove((s, p, o))
                report.add((s, name, o))
            text = text.replace(*(str(n).removeprefix(str(SH)) for n in (hidden, name)))
        return conforms, report, text


def _is_literal(term):
    if isinstance(term, TripleTerm):
        return any(map(_is_literal, (term.subject, term.predicate, term.object)))
    return isinstance(term, (Literal, DirectionalLiteral))


def has_literals(data, ontology=None):
    """Whether the data or its ontology has a literal; reading stops at the first one."""
    # Only a literal has a quotation mark in N-Triples.
    if ontology is not None and '"' in ontology.source:
        return True
    return any(any(map(_is_literal, row[:3])) for row in _rows(data))


def as_rdflib(data):
    """A graph of rdflib-turbo as one of RDFLib, which JavaScript and Python functions get."""
    if (kind := new_term(data)) is not None:
        raise no_term_in_rdflib(kind)
    if isinstance(data, Dataset):
        result = _decoded_dataset("none")
    else:
        result = Graph(identifier=data.identifier, bind_namespaces="none")
    _add(result, _rows(data))
    for prefix, namespace in data.namespaces():
        result.bind(prefix, namespace)
    return result


def for_callbacks(
    data, ontology, native, inference, program, *, rules=False, literal_focus=False, shared=False
):
    """The data, ontology and program for shapes that call JavaScript or Python, or an error.

    The program watches what they read, if inference said something about a literal. With
    `shared`, inferred facts will go into the caller's own graph, but only afterwards.
    """
    if isinstance(data, DataGraph):
        data = data.impl
    # A store of rdflib-turbo that is no graph has no form that they can get.
    if native and not isinstance(data, Graph):
        raise inference_refused(inference, program)
    if has_literals(data, ontology):
        program = copy(program)
        axioms = "" if ontology is None else _native.inoculate("", "nquads", ontology.source)
        classes, new, telling = lost_facts(data, axioms, inference)
        readers = Readers(
            program.graph,
            classes,
            program._selected_names(),
            rules=rules,
            literal_focus=literal_focus,
        )
        if telling is not None:
            reason = _no_place_for(telling)
        else:
            reason = readers.reason()
        if reason:
            refused = inference_refused(inference, program, literals=reason)
            if _called(program) is not None:
                raise refused
            # Nothing can run what these shapes ask for, so validation gives a clearer error.
            program._refused = refused
        program._watch = Watch(readers, classes, new)
    if shared and _registered(program) and not program._shapes_graph._for_private_data:
        program = copy(program)
        program._shares_data = True
    if ontology is not None:
        graph = Graph(bind_namespaces="none").parse(data=ontology.source, format="nt")
        for prefix, namespace in ontology.namespaces:
            graph.bind(prefix, namespace)
        ontology = graph
    return (as_rdflib(data) if native else data), ontology, program


def warn_about_target_graph(inference):
    """A function in Python has read the graph of its Validator, not the one that it gets."""
    warn(
        "Inference (%s): a function in Python read target_graph of the Validator or rule runner "
        "while it ran. The inferred facts are only in the graph that the function gets as its "
        "argument, so its result can be incomplete.",
        inference,
    )


def _warn_about_kept_data(inference, called):
    warn(
        "Inference (%s): %s read the data of an earlier call. What inference says about literals "
        "is missing there, so the answer can be wrong.",
        inference,
        called,
    )


def after_callbacks(inference, program):
    """Give the error or warning that belongs to the answer of such a program."""
    if program._refused is not None:
        raise program._refused
    if program._watch is not None:
        called = _called(program)
        program._watch.afterwards = lambda: _warn_about_kept_data(inference, called)
    if program._watch is not None and program._watch.asked:
        raise inference_refused(
            inference, program, literals="it was asked for the classes of literals"
        )
    if program._watch is not None and program._watch.seen:
        if program._watch.new is not None:
            reason = f"it was read as a whole, and {_no_place_for(program._watch.new)}"
            raise inference_refused(inference, program, literals=reason)
        warn(
            "Inference (%s): %s read the whole data graph. What inference says about literals is "
            "missing there: that each is an instance of rdfs:Resource, rdfs:Literal, owl:Thing or "
            "a datatype, and owl:sameAs itself. If all statements are counted or listed, the "
            "answer can be wrong.",
            inference,
            _called(program),
        )
    if program._shares_data:
        warn(
            "Inference (%s) with inplace=True: the inferred facts are added to your graph after "
            "validation. If a function in Python (%s) reads that graph itself instead of the one "
            "that it gets, it does not see them, and its result can be incomplete.",
            inference,
            ", ".join(_registered(program)),
        )
