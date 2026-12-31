"""pySHACL compatibility layer. All SHACL execution happens in Rust."""

import json
import logging
import sys
import warnings
from collections.abc import Iterable, Sequence
from contextlib import nullcontext
from copy import copy
from dataclasses import replace
from functools import lru_cache, partial, wraps
from importlib.metadata import version
from pathlib import Path, PurePath

from rdflib import BNode, Literal, URIRef
from rdflib.graph import Dataset, Graph
from rdflib.namespace import SH
from rdflib.util import from_n3

from . import _native, _shape_warnings
from ._callbacks import (
    HiddenJavaScript,
    after_callbacks,
    already_inferred,
    calls_javascript,
    for_callbacks,
    inference_refused,
    mentions_javascript,
)
from ._changes import Changes
from ._extensions import ExtensionHost
from ._extensions import record as term_record
from ._failures import native_failures
from ._inference import inference_mode
from ._inferred import (
    InferredData,
    LiteralSubjects,
    OwnDefaultGraph,
    first_literal_subject,
    native_graph,
    refuses_literal_subject,
    without_literal_subjects,
)
from ._javascript import javascript_available
from ._later_readers import Readers
from ._loading import load
from ._one_graph import Given
from ._profiles import (
    _UNSET,
    ConformanceInfo,
    inspect_conformance,
    resolve_conformance,
    result_policy,
    select,
)
from ._running import is_deactivated, running_part, without_constraints
from ._sources import Source, reads_once
from ._writing import write_graph
from .errors import ConstraintLoadError as ConstraintLoadError
from .errors import (
    ReportableRuntimeError,
    ShapeRecursionWarning,
    ValidationFailure,
    ValidationWarning,
)
from .errors import ShapeLoadError as ShapeLoadError
from .graph_abstraction import DataGraph, _reject_native_store_graph
from .rdf import (
    Input,
    commit_serialized,
    graph_for,
    is_oxigraph_store,
    load_from_source,
    merge_graph,
    shape_batches,
    shape_graphs,
    union,
)
from .rdf import decode as _graph
from .rdf import input_graph as _input
from .rule_expand_runner import RuleExpandRunner
from .shape import Shape
from .shapes_graph import ShapesGraph
from .target_data import TargetData, prepare_target_data
from .term_input import NO_TERM, new_term
from .validator import Validator

__version__ = version("pyshacl-turbo")
SHARED_DATASET_PROTOCOL = 1


def _shared_runtime(data):
    runtime = sys.modules.get("rdflib_turbo")
    # rdflib-turbo loads its graphs when something asks for them.
    load("rdflib_turbo.graph")
    if runtime is not None and (
        isinstance(data, runtime.Dataset)
        or callable(getattr(data, "_validate_shared_shapes", None))
    ):
        return runtime
    return None


def _check_rule_output(runtime, source, result, inplace):
    while isinstance(source, DataGraph):
        source = source._view
    if inplace:
        valid = result is source
    elif isinstance(source, runtime.Dataset):
        valid = isinstance(result, runtime.Dataset)
    elif isinstance(source, runtime.Graph):
        valid = isinstance(result, runtime.Graph) and not isinstance(result, runtime.Dataset)
        if valid:
            valid = result.identifier == source.identifier
    elif isinstance(source, (runtime.Store, runtime.Transaction)):
        valid = isinstance(result, runtime.Store)
    else:
        valid = False
    if valid and not inplace:
        source_owner = source.store.backend if isinstance(source, Graph) else source
        result_owner = result.store.backend if isinstance(result, Graph) else result
        valid = result_owner._native is not source_owner._native
    if not valid:
        raise RuntimeError("Invalid native rule expansion result ownership or graph scope")


def _facts_of(data):
    """The facts of a graph that rdflib-turbo moved to RDFLib's Memory for its N3 formulas."""
    load("rdflib_turbo._facts")
    from rdflib_turbo._facts import facts_of

    while isinstance(data, DataGraph):
        if data.is_oxigraph:
            # A pyoxigraph store holds no formulas.
            return None
        data = data._view
    return facts_of(data)


def _native_facts(options):
    """For shapes and an ontology with N3 formulas that rdflib-turbo keeps, their facts."""
    facts = {name: _facts_of(options.get(name)) for name in ("shacl_graph", "ont_graph")}
    return {name: found.graph for name, found in facts.items() if found is not None}


def _validate_facts(function):
    """Validate the facts of graphs with N3 formulas: not the statements inside them."""

    @wraps(function)
    def wrapped(data_graph, *args, **kwargs):
        facts = _facts_of(data_graph)
        kwargs |= _native_facts(kwargs)
        with _shape_warnings.one_call():
            if facts is None:
                try:
                    return function(data_graph, *args, **kwargs)
                except Exception as error:
                    # A formula in a graph of RDFLib is an error when the graph is read, so
                    # nothing has changed yet. To look for one before each run takes as long
                    # as a small validation.
                    if not _says_no_term(error):
                        raise
                    facts, kwargs = _facts_of_rdflib(data_graph, kwargs)
                    if kwargs is None:
                        raise
            result = function(data_graph if facts is None else facts.graph, *args, **kwargs)
        if facts is not None and kwargs.get("inplace"):
            facts.write_back()
        return result

    return wrapped


def _rules_of_facts(function):
    """Run the rules of shapes, with an ontology, that have N3 formulas. The data can't have any."""

    @wraps(function)
    def wrapped(data_graph, *args, **kwargs):
        kwargs |= _native_facts(kwargs)
        with _shape_warnings.one_call():
            try:
                return function(data_graph, *args, **kwargs)
            except Exception as error:
                if not _says_no_term(error):
                    raise
                facts, kwargs = _facts_of_rdflib(data_graph, kwargs)
                if facts is not None:
                    load("rdflib_turbo._formulas")
                    from rdflib_turbo._formulas import FormulaGraphError

                    raise FormulaGraphError("shacl_rules") from error
                if kwargs is None:
                    raise
            return function(data_graph, *args, **kwargs)

    return wrapped


def _says_no_term(error):
    """Whether a graph of RDFLib has a term that RDF does not have."""
    load("rdflib_turbo._formulas")
    from rdflib_turbo._formulas import FormulaGraphError

    if isinstance(error, _native.SelectedSourceInterruption):
        error, _ = error.args
    return isinstance(error, FormulaGraphError) or error.args == (NO_TERM,)


def _facts_of_rdflib(data, options):
    """The facts of the data, and options with those of the ontology; None twice without formulas."""
    load("pyshacl_turbo._formulas")
    from ._formulas import facts_of

    facts, ontology = facts_of(data), facts_of(options.get("ont_graph"))
    if facts is None and ontology is None:
        return None, None
    return facts, options if ontology is None else {**options, "ont_graph": ontology.graph}


def _restore_selected_failure(function):
    @wraps(function)
    def wrapped(*args, **kwargs):
        failure = None
        try:
            return function(*args, **kwargs)
        except _native.SelectedSourceInterruption as carrier:
            failure, traceback = carrier.args
        raise BaseException.with_traceback(failure, traceback)

    return wrapped


def _on_selected_shapes(method):
    """Run a compiled program's method on the program that these options need.

    ``use_shapes`` limits it to those shapes. ``_all_references`` keeps references to
    unselected shapes, for pySHACL's ``Shape.validate``, which starts at one shape of a
    complete shapes graph and also validates literals and blank nodes. Inference on a graph
    of rdflib-turbo needs a program that calls neither JavaScript nor Python.
    """

    @wraps(method)
    def selected(
        program,
        data_graph,
        *args,
        use_shapes=None,
        inference=None,
        _js=False,
        _all_references=False,
        _private=False,
        **kwargs,
    ):
        if use_shapes and not _all_references:
            program = program._select(use_shapes)
        if _all_references:
            program._require_shapes(use_shapes)
            kwargs["_exact_terms"] = True
        if inference_mode(inference) is not None and _shared_runtime(data_graph) is not None:
            plain = program._without_callbacks(_js, rules=method.__name__ == "shacl_rules")
            if plain is None:
                raise inference_refused(inference, program)
            program, _js = plain, False
        rules = method.__name__ == "shacl_rules"
        about_literals = own_default = None
        if (rules or kwargs.get("inplace")) and _shared_runtime(data_graph) is not None:
            own_default = OwnDefaultGraph(data_graph)
            # Nobody reads them in a private copy: InferredData leaves them out itself.
            if inference_mode(inference) is not None and not _private:
                about_literals = LiteralSubjects(data_graph)
        result = method(
            program,
            data_graph,
            *args,
            use_shapes=use_shapes,
            inference=inference,
            _js=_js,
            **kwargs,
        )
        if about_literals is not None:
            about_literals.take_out(result if rules else data_graph)
        if own_default is not None:
            own_default.put_right(result if rules else data_graph)
        if program._hidden is not None and isinstance(result, tuple):
            return program._hidden.restore(*result)
        return result

    return selected


def _with_literal_subjects(method):
    """Use statements about literals that the data has already, because owlrl added them.

    The engine refuses a graph of RDFLib with them before anything runs, and then the method runs
    on a private graph of rdflib-turbo, which has a place for them. If a shape calls JavaScript or
    Python, the engine refuses both kinds of graph.
    """

    @wraps(method)
    def wrapped(program, data_graph, *, inplace=False, _js=False, **kwargs):
        try:
            return method(program, data_graph, inplace=inplace, _js=_js, **kwargs)
        except (ValueError, _native.SelectedSourceInterruption) as error:
            statement = None
            # A graph that is read during validation reports its errors in such a carrier.
            failure = error if isinstance(error, ValueError) else error.args[0]
            if refuses_literal_subject(failure):
                statement = first_literal_subject(data_graph)
            if statement is None:
                raise
        rules = method.__name__ == "shacl_rules"
        plain = program._without_callbacks(_js, kwargs.get("use_shapes"), rules=rules)
        if plain is None:
            raise already_inferred(program, statement)
        inferred = InferredData(data_graph)
        result = method(plain, inferred.graph, inplace=inplace or rules, **kwargs)
        if inplace:
            inferred.write_back(data_graph)
        if not rules:
            return result
        return result_policy(data_graph if inplace else inferred.facts(), program.conformance)

    return wrapped


def _validate_compiled_facts(method):
    """`_validate_facts` for a compiled program."""

    @wraps(method)
    def wrapped(program, data_graph, **kwargs):
        return _validate_facts(partial(method, program))(data_graph, **kwargs)

    return wrapped


def _failure_result(function):
    @wraps(function)
    def wrapped(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except ValidationFailure as failure:
            return False, failure, f"Validation Failure - {failure}"

    return wrapped


__all__ = [
    "CompiledShapes",
    "ConformanceInfo",
    "ReportableRuntimeError",
    "RuleExpandRunner",
    "Shape",
    "ShapeRecursionWarning",
    "ShapesGraph",
    "TargetData",
    "ValidationFailure",
    "ValidationWarning",
    "Validator",
    "__version__",
    "compile_shapes",
    "evaluate_query_testcase",
    "extract_query_and_expected_result",
    "inspect_conformance",
    "load_from_source",
    "meta_validate",
    "prepare_target_data",
    "release",
    "resolve_conformance",
    "shacl_rules",
    "validate",
    "validate_each",
]


def release(graph):
    """Release the native copy kept for an exact RDFLib ``Graph``; whether one was kept.

    Validating an exact ``rdflib.Graph`` on its own ``Memory`` store keeps its
    native copy and reuses it while the graph holds the very same rows
    (rdflib-turbo ADR 0091). The copy is otherwise released with its store or
    when newer graphs replace it.
    """
    return _native.release_input_copy(graph)


@lru_cache(maxsize=128)
def _compile_native(
    source,
    advanced,
    numeric_booleans,
    namespaces,
    conditional_shapes=False,
    conformance="current",
    policy_id=None,
    use_shapes=(),
):
    with native_failures(), _shape_warnings.kept_warnings() as kept:
        return (
            _native.CompiledShapes.from_input(
                source,
                advanced,
                numeric_booleans,
                list(namespaces),
                _policy=_native._REGEX_POLICY,
                conformance=conformance,
                **({"conditional_shapes": True} if conditional_shapes else {}),
                **({"use_shapes": list(use_shapes)} if use_shapes else {}),
            ),
            source,
            kept,
        )


def _check_shared_engine(shared):
    if getattr(shared, "SHARED_SHACL_PROTOCOL", None) != 1:
        raise RuntimeError("rdflib-turbo does not implement shared SHACL protocol 1")
    if shared.SHACL_ENGINE_FINGERPRINT != _native.SHACL_ENGINE_FINGERPRINT:
        raise RuntimeError("rdflib-turbo and pyshacl-turbo have different SHACL engine sources")


def _compile_for_data(
    shacl_graph,
    data_graph,
    shacl_graph_format,
    advanced,
    *,
    rules=False,
    conditional_shapes=False,
    conformance=_UNSET,
    use_shapes=None,
):
    if type(conditional_shapes) is not bool:
        raise TypeError("conditional_shapes must be a bool")
    runtime = _shared_runtime(data_graph)
    if runtime is not None and (not rules or isinstance(data_graph, runtime.Dataset)):
        _check_shared_engine(runtime._native)
    options = {
        "advanced": advanced,
        "conditional_shapes": conditional_shapes,
        "conformance": conformance,
        "_use_shapes": use_shapes,
        "_warn_later": True,
    }
    try:
        return CompiledShapes(shacl_graph, shacl_graph_format=shacl_graph_format, **options)
    except (ReportableRuntimeError, ValidationFailure):
        if not rules:
            raise
    # Rules don't look at the constraints of shapes, so one that cannot be used is no error.
    # What else is wrong gives its error again.
    graph = shacl_graph.graph
    selected = _expand_names(graph, use_shapes) if use_shapes else ()
    part = without_constraints(graph, selected)
    return CompiledShapes(shacl_graph._with_graph(part), **options)


def _document_source(data):
    return (
        not isinstance(data, (Graph, DataGraph, Input))
        and _shared_runtime(data) is None
        and not is_oxigraph_store(data)
    )


def _dataset_preparation(operation, *args):
    try:
        return operation(*args)
    except RuntimeError as failure:
        # Preserve the first selected-source interruption across the public
        # boundary without inspecting user error attributes.
        raise _native.SelectedSourceInterruption(failure, sys.exc_info()[2]) from None


def _dataset_view(data):
    if (
        not isinstance(data, DataGraph)
        and issubclass(type(data), Dataset)
        and _shared_runtime(data) is None
    ):
        return _dataset_preparation(DataGraph.from_rdflib_dataset, data)
    return data


def _prepare_public_shapes(
    data,
    shapes,
    data_format,
    shapes_format,
    ontology,
    inference,
    imports,
    *,
    dataset_preparation=False,
):
    if _document_source(data):
        data = load_from_source(
            data,
            rdf_format=data_format,
            multigraph=ontology is not None or inference not in (None, "none"),
        )
    if dataset_preparation:
        data = _dataset_view(data)
    if isinstance(shapes, ShapesGraph):
        return data, shapes
    graph_input = isinstance(shapes, Graph)
    if callable(getattr(shapes, "_compile_shared_shapes", None)) and not imports:
        graph = shapes
    else:
        # A native shapes graph with owl:imports is read into a merged copy, like
        # any other source, so the caller's graph is never written.
        _reject_native_store_graph(shapes)
        graph = load_from_source(shapes, rdf_format=shapes_format, do_owl_imports=imports)
    prepared = ShapesGraph(graph)
    prepared._numeric_booleans = graph_input
    return data, prepared


# The standalone bindings read N-Quads, which cannot hold inferred facts about literals: a shape
# that targets such a literal would wrongly conform.


class CompiledShapes:
    """Reusable immutable shapes; native Dataset validation borrows its runtime."""

    def __init__(
        self,
        shacl_graph,
        *,
        shacl_graph_format=None,
        advanced=False,
        conditional_shapes=False,
        conformance=_UNSET,
        _use_shapes=None,
        _warn_later=False,
    ):
        source_graph = shacl_graph.graph if isinstance(shacl_graph, ShapesGraph) else shacl_graph
        self._conformance = select(
            conformance,
            source_graph,
            retained=shacl_graph.conformance if isinstance(shacl_graph, ShapesGraph) else None,
        )
        if type(conditional_shapes) is not bool:
            raise TypeError("conditional_shapes must be a bool")
        self._conditional_shapes = conditional_shapes
        # Whether this program holds only the shapes of one use_shapes selection.
        self._selected = bool(_use_shapes)
        self._use_shapes = _use_shapes
        # The JavaScript that this program was compiled without, if any.
        self._hidden = None
        # Whether it is known that no shape calls JavaScript or Python.
        self._calls_nothing = False
        # With inference and a callback: what the callback reads, and the error if no other comes.
        self._watch = self._refused = None
        self._shares_data = False
        self._selection = None
        self._warnings = ()
        self._prepare(shacl_graph, shacl_graph_format, advanced, _use_shapes)
        if self._native is None:
            source, advanced, namespaces, numeric_booleans = self._shared_spec
            self._native, source, self._warnings = _compile_native(
                source,
                advanced,
                numeric_booleans,
                namespaces,
                conformance=self.conformance.canonical,
                policy_id=self.conformance.policy_id,
                **({"conditional_shapes": True} if self._conditional_shapes else {}),
                **(
                    {"use_shapes": tuple(_expand_names(dict(namespaces), _use_shapes))}
                    if _use_shapes
                    else {}
                ),
            )
            self._shared_spec = (source, advanced, namespaces, numeric_booleans)
        # Whether validation needs an extension host even with nothing registered.
        self._uses_extensions = self._native.uses_extensions
        # Now, since the caller can change or close the source afterwards.
        self._ignored_javascript = (
            _shape_warnings.ignored_javascript(self.graph, advanced)
            if self._uses_extensions
            else []
        )
        if not _warn_later:
            # Whoever compiles shapes is warned now, not again each time they are used.
            _shape_warnings.log(self._warnings)
            self._warnings = ()

    @property
    def conformance(self):
        """Immutable policy captured before shape preparation and compilation."""
        return self._conformance

    def _prepare(self, shacl_graph, shacl_graph_format, advanced, use_shapes):
        self._advanced = advanced
        numeric_booleans = isinstance(shacl_graph, Graph)
        self._shapes_graph = None
        if isinstance(shacl_graph, ShapesGraph):
            self._shapes_graph = shacl_graph
            numeric_booleans = shacl_graph._numeric_booleans
            shacl_graph = shacl_graph.graph
        self._numeric_booleans = numeric_booleans
        compile_native = getattr(shacl_graph, "_compile_shared_shapes", None)
        if callable(compile_native):
            self.graph = shacl_graph
            self._blank_nodes = {}
            with native_failures(), _shape_warnings.kept_warnings() as self._warnings:
                self._native, self._shape_namespaces = compile_native(
                    advanced,
                    **({"conditional_shapes": True} if self._conditional_shapes else {}),
                    **(
                        {"use_shapes": _expand_names(shacl_graph, use_shapes)} if use_shapes else {}
                    ),
                )
            self._shared_spec = None
            self._shared_program = None
            return
        _reject_native_store_graph(shacl_graph)
        self.graph = load_from_source(shacl_graph, rdf_format=shacl_graph_format)
        self._blank_nodes = {}
        source = _native.ShapesInput(
            shape_batches(self.graph, self._blank_nodes),
            self.graph.context_aware,
            shape_graphs(self.graph, self._blank_nodes),
        )
        namespaces = tuple((p, str(ns)) for p, ns in self.graph.namespaces())
        self._shape_namespaces = namespaces
        self._native = None
        self._shared_spec = (
            source,
            advanced,
            namespaces,
            numeric_booleans,
        )
        self._shared_program = None

    def targeting(
        self,
        data_graph,
        node: URIRef | BNode | Literal,
        *,
        skip: Iterable[URIRef | BNode] = (),
        conformance=_UNSET,
    ) -> list[URIRef | BNode]:
        """Return active node-shape identifiers whose declared targets include node.

        Reuse TargetData to share a native reverse index across node lookups.
        Excluded shapes are not evaluated. Graph inputs read fresh data per call.
        """
        if conformance is _UNSET and isinstance(data_graph, TargetData):
            return data_graph._targeting(self, node, skip)
        info = select(conformance, data_graph, retained=self.conformance)
        return prepare_target_data(data_graph, conformance=info.requested)._targeting(
            self, node, skip
        )

    @reads_once
    @_validate_compiled_facts
    @_with_literal_subjects
    @_on_selected_shapes
    def validate(
        self,
        data_graph,
        *,
        data_graph_format=None,
        inplace=False,
        inference=None,
        iterate_rules=False,
        max_rule_iterations=100,
        max_validation_depth=15,
        allow_infos=False,
        allow_warnings=False,
        abort_on_first=False,
        focus_nodes=None,
        use_shapes=None,
        _normalize_report_literals=None,
        _prepare_dataset=None,
        _ontology=None,
        _js=False,
        _exact_terms=False,
        _given=None,
        conformance=_UNSET,
    ):
        select(conformance, data_graph, retained=self.conformance)
        changes = Changes(writes=inplace) if _given is None else None
        if _given is None:
            _given = Given(
                data_graph,
                copied=self._advanced and not inplace,
                added=_ontology is not None,
                changes=changes,
            )
        runtime = _shared_runtime(data_graph)
        if _ontology is not None and runtime is None:
            raise TypeError("Native ontology inoculation requires a native source")
        extensions = self._extensions(_js)
        self._warn(extensions)
        staged = None
        if runtime is not None and extensions is not None:
            # Borrowed native validation never leaves Rust; extension callbacks
            # validate through the standalone bindings instead.
            runtime = None
            if _ontology is not None:
                staged = _staged_input(data_graph, _ontology)
        if runtime is not None:
            # Like pySHACL, a parsed graph ignores data_graph_format.
            from rdflib_turbo import _native as shared

            _check_shared_engine(shared)
            if self._shared_program is None:
                self._shared_program = shared.SharedShapes.from_compiled(
                    self._native, _comparison_policy=_native._VALUE_COMPARISON_POLICY
                )
            execute = getattr(data_graph, "_validate_shared_shapes", None)
            if not callable(execute):
                raise RuntimeError("Native source does not implement borrowed SHACL validation")
            data_namespaces = (
                dict(data_graph.namespaces())
                if isinstance(data_graph, (runtime.Dataset, Graph))
                else dict(self._shape_namespaces)
            )
            inference = inference_mode(inference)
            settings = {
                "iterate_rules": iterate_rules,
                "max_rule_iterations": max_rule_iterations,
                "max_validation_depth": 15
                if max_validation_depth is None
                else max_validation_depth,
                "allow_infos": allow_infos,
                "allow_warnings": allow_warnings,
                "abort_on_first": abort_on_first,
            }
            names = _expand_names(data_namespaces, focus_nodes, exact=_exact_terms)
            shapes = _expand_names(dict(self._shape_namespaces), use_shapes, exact=_exact_terms)
            settings["focus_terms" if _exact_terms else "focus_nodes"] = names
            settings["shape_terms" if _exact_terms else "use_shapes"] = shapes
            if inference not in (None, "none"):
                settings["inference"] = inference
            ontology = () if _ontology is None else (_ontology.inoculation(),)
            with (
                native_failures(),
                execute(self._shared_program, json.dumps(settings), inplace, *ontology) as result,
            ):
                conforms, report, text, recursion_warnings = result
                if type(conforms) is not bool:
                    raise TypeError("Native report conformance must be a boolean")
                _emit_recursion_warnings(recursion_warnings)
                report_graph = _graph(
                    report,
                    self._blank_nodes,
                    preserve_ids=True,
                    report=True,
                    normalize=_normalize_report_literals,
                    _report_conforms=conforms,
                )
                for prefix, namespace in self._shape_namespaces:
                    report_graph.bind(prefix, namespace)
            return conforms, result_policy(report_graph, self.conformance), text
        inference = inference_mode(inference)
        if inference not in (None, "none"):
            raise NotImplementedError(
                "CompiledShapes.validate pre-inference requires a native source; use validate for serialized inputs"
            )
        if inplace and not (
            isinstance(data_graph, (Graph, Input)) or is_oxigraph_store(data_graph)
        ):
            raise TypeError("inplace=True requires an RDFLib Graph or pyoxigraph Store")
        if extensions is not None and _document_source(data_graph):
            # A function can ask which graphs it has.
            data_graph = load_from_source(data_graph, rdf_format=data_graph_format)
        dataset_factory = None
        if _prepare_dataset is None:
            _prepare_dataset = self._shared_spec is not None and not self._shared_spec[1]
        if _prepare_dataset:
            data_graph = _dataset_view(data_graph)
            if isinstance(data_graph, DataGraph) and data_graph.is_multigraph():
                _dataset_preparation(setattr, data_graph, "default_union", True)
                if issubclass(type(data_graph.impl), Dataset):
                    dataset_factory = Dataset
        if staged is not None:
            before, data = staged
        else:
            before = data = _input(
                data_graph,
                data_graph_format,
                direct=True,
                observe_booleans=True,
                _dataset_factory=dataset_factory,
                _borrow=not self._advanced and self._native.selected_frames_only,
            )
        # Core validation cannot execute rules, so its input relation is unchanged.
        write_data = inplace and self._advanced

        with (
            native_failures(),
            _running(extensions, _given, data_graph, data, advanced=self._advanced),
        ):
            conforms, report, text, expanded, recursion_warnings = self._native.validate(
                data.source,
                data.format,
                data.base,
                iterate_rules,
                max_rule_iterations,
                15 if max_validation_depth is None else max_validation_depth,
                write_data,
                allow_infos,
                allow_warnings,
                abort_on_first,
                _expand_names(
                    data.namespaces or dict(self._shape_namespaces), focus_nodes, exact=_exact_terms
                ),
                _expand_names(dict(self._shape_namespaces), use_shapes, exact=_exact_terms),
                [(p, str(ns)) for p, ns in data.namespaces.items()],
                _comparison_policy=_native._VALUE_COMPARISON_POLICY,
                extensions=extensions,
            )
        if type(conforms) is not bool:
            raise TypeError("Native report conformance must be a boolean")
        _emit_recursion_warnings(recursion_warnings)
        nodes = self._blank_nodes | data.blank_nodes
        report_graph = _graph(
            report,
            nodes,
            preserve_ids=True,
            report=True,
            normalize=_normalize_report_literals,
            _report_conforms=conforms,
        )
        for prefix, namespace in self._shape_namespaces:
            report_graph.bind(prefix, namespace)
        if write_data:
            commit_serialized(data_graph, expanded, nodes, before=before)
        elif inplace and staged is not None:
            commit_serialized(data_graph, data.source, nodes, before=before)
        if inplace and staged is not None:
            _bind_missing(data_graph, _ontology)
        if changes is not None:
            changes.finish(
                data_graph, **self._after_changes(use_shapes, validates=True, repeats=iterate_rules)
            )
        return conforms, result_policy(report_graph, self.conformance), text

    _validate = validate
    validate = _restore_selected_failure(validate)

    def _require_shapes(self, nodes):
        """Raise pySHACL's error for a node that this program has no shape for.

        The engine finds nothing to check for such a node, so that the data would
        seem to conform.
        """
        terms = self._native.shape_nodes()
        for node in nodes:
            # Reading every term costs more than finding one: only an unusual
            # spelling, or a shape that doesn't exist, needs that.
            text = f"_:{node}" if isinstance(node, BNode) else f"<{node}>"
            spelled = text in terms and not isinstance(node, Literal)
            if not spelled and node not in map(from_n3, terms):
                raise ShapeLoadError(
                    f"Shape {node.n3()} does not exist in the SHACL ShapesGraph.",
                    "https://www.w3.org/TR/shacl/#shapes-graph",
                )

    def _select(self, use_shapes):
        """This program limited to ``use_shapes``, as pySHACL loads a selection.

        References to other named shapes are skipped. The most recent selection
        is kept, so repeated validation does not compile it again.
        """
        if self._selected:
            return self
        names = tuple(_expand_names(dict(self._shape_namespaces), use_shapes))
        if self._selection is None or self._selection[0] != names:
            program = copy(self)
            with native_failures():
                program._native = self._native.select(list(names), _policy=_native._REGEX_POLICY)
            program._selected = True
            program._use_shapes = names
            program._shared_program = None
            program._uses_extensions = program._native.uses_extensions
            if not program._uses_extensions:
                program._ignored_javascript = []
            self._selection = (names, program)
        return self._selection[1]

    def _extensions(self, js):
        """The extension host of this validation; None keeps it fully native."""
        if self._calls_nothing:
            return None
        shapes_graph = self._shapes_graph
        if shapes_graph is None:
            if not (js or self._uses_extensions):
                return None
            shapes_graph = self._shapes_graph = ShapesGraph._of(self.graph)
        host = ExtensionHost.required(
            shapes_graph, self._uses_extensions, js=js, advanced=self._advanced
        )
        if host is not None:
            host.watch = self._watch
        return host

    def _without_callbacks(self, js, use_shapes=None, *, rules=False):
        """This program if it calls neither JavaScript nor Python, else None.

        What the shapes graph only declares, registers or deactivates is no use of it, nor
        what only shapes outside `use_shapes` call. JavaScript that isn't run is left out,
        because pySHACL ignores it. With `rules`, only the rules of the program will run.
        """
        program = self._select(use_shapes) if use_shapes else self
        # A shapes graph that pySHACL refuses to load is an error here too.
        if program._extensions(js) is None:
            return self
        shapes_graph = program._shapes_graph
        js = js or shapes_graph.js_enabled
        in_javascript = program._uses_extensions and mentions_javascript(self.graph)

        def calls_none(shapes):
            graph = shapes.graph
            if shapes_graph._registered_in_use(graph) or (js and calls_javascript(graph)):
                return False
            shapes = shapes._select(use_shapes) if use_shapes else shapes
            return not (shapes._uses_extensions and shapes._needs_callbacks(rules))

        plain = self._without_javascript() if in_javascript and not js else copy(self)
        if not calls_none(plain):
            running = self._compiled_again(
                running_part(plain.graph, program._selected_names(), rules=rules)
            )
            if not calls_none(running):
                return None
            if rules:
                plain = running
            elif in_javascript and js:
                plain = self._without_javascript()
        plain._shapes_graph = plain._selection = None
        plain._calls_nothing = True
        return plain

    def _selected_names(self):
        """The IRIs of the shapes that this program is limited to, if it is."""
        return _expand_names(dict(self._shape_namespaces), self._use_shapes)

    def _has_rules(self, use_shapes):
        """Whether a rule can run in a call with these shapes."""
        if not self._advanced:
            return False
        selected = _expand_names(dict(self._shape_namespaces), use_shapes or self._use_shapes)
        return any(
            (not selected or str(shape) in selected) and not is_deactivated(self.graph, rule)
            for shape, _, rule in self.graph.triples((None, SH.rule, None))
        )

    def _after_changes(self, use_shapes, *, validates, repeats):
        """What `Changes.finish` has to know about a call with these shapes."""

        def readers():
            selected = _expand_names(dict(self._shape_namespaces), use_shapes or self._use_shapes)
            return Readers(
                self.graph,
                [str(name) for name in selected or ()],
                rules=self._has_rules(use_shapes),
                validates=validates,
                repeats=repeats,
            )

        return {"has_rules": partial(self._has_rules, use_shapes), "readers": readers}

    def _needs_callbacks(self, rules):
        """Whether the engine refuses to run this program by itself.

        It counts each function that a node expression calls as a possible callback, also one
        that is declared in SPARQL, which it runs itself. So it is asked with empty data.
        """
        policy = {"_comparison_policy": _native._VALUE_COMPARISON_POLICY, "extensions": None}
        try:
            if rules:
                # Only the shapes that have a rule look for their targets.
                self._native.expand("", "nt", None, False, 1, 15, [], [], False, **policy)
            else:
                nothing = ("", "nt", None, False, 1, 15, False, False, False, False, [], [], [])
                self._native.validate(*nothing, **policy)
        except NotImplementedError:
            return True
        except (ValueError, RuntimeError):
            # Validation itself gives this error.
            return False
        return False

    def _without_javascript(self):
        """The same shapes compiled without what is written in JavaScript."""
        hidden = HiddenJavaScript(self.graph)
        program = self._compiled_again(hidden.graph)
        program._hidden = hidden
        return program

    def _compiled_again(self, graph):
        """A changed copy of the shapes graph, compiled with the same options."""
        shapes = ShapesGraph._of(graph, conformance=self.conformance.requested)
        shapes._numeric_booleans = self._numeric_booleans
        program = CompiledShapes(
            shapes,
            advanced=self._advanced,
            conditional_shapes=self._conditional_shapes,
            conformance=self.conformance.requested,
            _use_shapes=self._use_shapes,
            _warn_later=True,
        )
        # Whatever is suspicious is said about all of the shapes.
        program._warnings = self._warnings
        program._ignored_javascript = self._ignored_javascript
        return program

    def _warn(self, extensions):
        """Log what is suspicious about these shapes and was not logged yet."""
        _shape_warnings.log(self._warnings)
        if extensions is None or not extensions.js:
            _shape_warnings.log(self._ignored_javascript)

    @reads_once
    @_with_literal_subjects
    @_on_selected_shapes
    def shacl_rules(
        self,
        data_graph,
        *,
        data_graph_format=None,
        inplace=False,
        iterate_rules=False,
        max_rule_iterations=100,
        max_validation_depth=15,
        focus_nodes=None,
        use_shapes=None,
        inference=None,
        _return_dataset=False,
        _ontology=None,
        _js=False,
        _given=None,
        conformance=_UNSET,
    ):
        select(conformance, data_graph, retained=self.conformance)
        changes = Changes() if _given is None else None
        if _given is None:
            _given = Given(
                data_graph,
                copied=not inplace,
                added=_ontology is not None,
                changes=changes,
            )
        runtime = _shared_runtime(data_graph)
        inference = inference_mode(inference)
        if _ontology is not None and runtime is None:
            raise TypeError("Native ontology inoculation requires a native source")
        extensions = self._extensions(_js)
        self._warn(extensions)
        staged, searched = None, {}
        if runtime is not None and extensions is not None:
            # Extension callbacks expand through the standalone bindings.
            runtime = None
            if _ontology is not None:
                staged = _staged_input(data_graph, _ontology)
            if not inplace:
                searched["_new_term"] = new_term(data_graph)
                if searched["_new_term"] is not None:
                    # A graph of RDFLib could not have the result.
                    data_graph, inplace = DataGraph.from_rdflib(data_graph).clone().impl, True
        if runtime is not None:
            # Like pySHACL, a parsed graph ignores data_graph_format.
            shared = runtime._native
            _check_shared_engine(shared)
            if self._shared_program is None:
                self._shared_program = shared.SharedShapes.from_compiled(
                    self._native, _comparison_policy=_native._VALUE_COMPARISON_POLICY
                )
            execute = getattr(data_graph, "_expand_shared_shapes", None)
            if not callable(execute):
                raise RuntimeError("Native source does not implement borrowed SHACL rules")
            namespaces = (
                dict(data_graph.namespaces())
                if isinstance(data_graph, Graph)
                else dict(self._shape_namespaces)
            )
            settings = {
                "iterate_rules": iterate_rules,
                "max_rule_iterations": max_rule_iterations,
                "max_validation_depth": 15
                if max_validation_depth is None
                else max_validation_depth,
                "focus_nodes": _expand_names(namespaces, focus_nodes),
                "use_shapes": _expand_names(dict(self._shape_namespaces), use_shapes),
            }
            if inference is not None:
                settings["inference"] = inference
            ontology = () if _ontology is None else (_ontology.inoculation(),)
            with (
                native_failures(),
                execute(self._shared_program, json.dumps(settings), inplace, *ontology) as result,
            ):
                expanded, recursion_warnings = result
                _check_rule_output(runtime, data_graph, expanded, inplace)
                _emit_recursion_warnings(recursion_warnings)
            return result_policy(expanded, self.conformance)
        if inference is not None:
            raise NotImplementedError(
                "CompiledShapes.shacl_rules pre-inference requires a native source; use shacl_rules for serialized inputs"
            )
        if inplace and not (
            isinstance(data_graph, (Graph, Input)) or is_oxigraph_store(data_graph)
        ):
            raise TypeError("inplace=True requires an RDFLib Graph or pyoxigraph Store")
        if extensions is not None and _document_source(data_graph):
            # A function can ask which graphs it has.
            data_graph = load_from_source(data_graph, rdf_format=data_graph_format)
        if staged is not None:
            before, data = staged
        else:
            before = data = _input(data_graph, data_graph_format, direct=True, **searched)
        # Staged additions are not the rules' own, so they need the complete expansion.
        additions_only = inplace and isinstance(data_graph, Graph) and staged is None
        with native_failures(), _running(extensions, _given, data_graph, data, advanced=True):
            expanded, recursion_warnings = self._native.expand(
                data.source,
                data.format,
                data.base,
                iterate_rules,
                max_rule_iterations,
                15 if max_validation_depth is None else max_validation_depth,
                _expand_names(data.namespaces or dict(self._shape_namespaces), focus_nodes),
                _expand_names(dict(self._shape_namespaces), use_shapes),
                additions_only,
                _comparison_policy=_native._VALUE_COMPARISON_POLICY,
                extensions=extensions,
            )
        _emit_recursion_warnings(recursion_warnings)
        if inplace and isinstance(data_graph, Graph):
            commit_serialized(
                data_graph,
                expanded,
                data.blank_nodes,
                before=None if additions_only else before,
            )
            _bind_missing(data_graph, _ontology)
            if changes is not None:
                changes.finish(
                    data_graph,
                    **self._after_changes(use_shapes, validates=False, repeats=iterate_rules),
                )
            return result_policy(data_graph, self.conformance)
        result = _graph(
            expanded,
            data.blank_nodes,
            multigraph=_return_dataset,
            _bind_namespaces="core" if _return_dataset else "rdflib",
            preserve_ids=True,
            identifier=getattr(data_graph, "identifier", None),
        )
        for prefix, namespace in data.namespaces.items():
            result.bind(prefix, namespace)
        if inplace:
            commit_serialized(data_graph, expanded, data.blank_nodes, before=before)
        if changes is not None:
            targets = [result, data_graph] if inplace else [result]
            changes.finish(
                *targets, **self._after_changes(use_shapes, validates=False, repeats=iterate_rules)
            )
        return result_policy(result, self.conformance)


@reads_once
def compile_shapes(
    shacl_graph,
    *,
    shacl_graph_format=None,
    advanced=False,
    conditional_shapes=False,
    conformance=_UNSET,
):
    """Compile shapes, optionally applying SHACL Core 1.2 conditional-shape semantics."""
    return CompiledShapes(
        shacl_graph,
        shacl_graph_format=shacl_graph_format,
        advanced=advanced,
        conditional_shapes=conditional_shapes,
        conformance=conformance,
    )


@reads_once
@_validate_facts
def validate(
    data_graph,
    *args,
    shacl_graph=None,
    data_graph_format=None,
    shacl_graph_format=None,
    advanced=False,
    conditional_shapes=False,
    inplace=False,
    iterate_rules=False,
    max_rule_iterations=100,
    max_validation_depth=None,
    inference=None,
    ont_graph=None,
    js=False,
    debug=False,
    allow_infos=False,
    allow_warnings=False,
    abort_on_first=False,
    focus_nodes=None,
    use_shapes=None,
    multi_data_graphs_mode=None,
    do_owl_imports=False,
    ont_graph_format=None,
    serialize_report_graph=False,
    sparql_mode=False,
    conformance=_UNSET,
    **kwargs,
):
    info = select(conformance, data_graph, shacl_graph, ont_graph)
    report_normalize = kwargs.pop("_normalize_report_literals", True)
    all_references = kwargs.pop("_all_references", False)
    check_dash = kwargs.pop("check_dash_result", False)
    keeps_changes = kwargs.pop("_keeps_changes", None)
    meta_shacl = kwargs.pop("meta_shacl", kwargs.pop("metashacl", False))
    abort_on_first = kwargs.pop("abort_on_error", abort_on_first)
    if sparql_mode and js:
        raise ReportableRuntimeError("Cannot use SHACL-JS in SPARQL Remote Graph Mode.")
    js = _options("validate", js, kwargs)
    # pySHACL accepts None for these.
    advanced, inplace = bool(advanced), bool(inplace)
    if max_validation_depth is not None:
        # The shape itself is always validated.
        max_validation_depth = max(max_validation_depth, 1)
    if debug:
        logging.getLogger("pyshacl-turbo").debug("Validating with the native Rust engine")
    if sparql_mode:
        if inference not in (None, "none") or ont_graph is not None or inplace:
            raise ReportableRuntimeError(
                "SPARQL Remote Graph Mode does not support inference, ontology inoculation or inplace"
            )
        if isinstance(data_graph, str) and data_graph.startswith(("http:", "https:")):
            raise NotImplementedError("Remote SPARQL endpoint input")
    adds = ont_graph is not None or inference not in (None, False, "", "none")
    at_hand = _at_hand(data_graph)
    if keeps_changes is None:
        keeps_changes = inplace
    changes = Changes(writes=keeps_changes and at_hand)
    copied = (advanced or adds) and not inplace
    given = Given(data_graph, copied=copied, added=adds, changes=changes)
    # Text has no graph of the caller that could change.
    inplace = inplace and (at_hand or _is_multi_data_graph_input(data_graph))
    if _is_multi_data_graph_input(data_graph):
        if not data_graph:
            raise RuntimeError("No data graphs were provided for validation.")
        if multi_data_graphs_mode == "validate_each":
            return validate_each(
                data_graph,
                *args,
                shacl_graph=shacl_graph,
                advanced=advanced,
                conditional_shapes=conditional_shapes,
                data_graph_format=data_graph_format,
                shacl_graph_format=shacl_graph_format,
                inference=inference,
                ont_graph=ont_graph,
                inplace=inplace,
                allow_infos=allow_infos,
                allow_warnings=allow_warnings,
                abort_on_first=abort_on_first,
                focus_nodes=focus_nodes,
                use_shapes=use_shapes,
                do_owl_imports=do_owl_imports,
                ont_graph_format=ont_graph_format,
                serialize_report_graph=serialize_report_graph,
                iterate_rules=iterate_rules,
                max_rule_iterations=max_rule_iterations,
                max_validation_depth=max_validation_depth,
                debug=debug,
                sparql_mode=sparql_mode,
                conformance=info.requested,
                js=js,
                meta_shacl=meta_shacl,
                check_dash_result=check_dash,
                _normalize_report_literals=report_normalize,
                _all_references=all_references,
            )
        if multi_data_graphs_mode not in (None, "combine"):
            raise ReportableRuntimeError(
                f"Unknown multi_data_graphs_mode: {multi_data_graphs_mode}"
            )
        # bounded: the data that the caller has given.
        sources = [load_from_source(each, rdf_format=data_graph_format) for each in data_graph]
        combined = graph_for(*sources)
        for source_graph in sources:
            given.note(source_graph)
            source_graph = union(source_graph, type(combined)())
            combined += source_graph
            for prefix, namespace in source_graph.namespaces():
                combined.bind(prefix, namespace)
        data_graph, data_graph_format = combined, None
    caller_shapes = shacl_graph is not None
    if shacl_graph is None:
        shacl_graph, shacl_graph_format = data_graph, data_graph_format
    if meta_shacl:
        conforms, _, text = meta_validate(
            shacl_graph, shacl_graph_format=shacl_graph_format, conformance=info.requested
        )
        if not conforms:
            raise ReportableRuntimeError(
                "SHACL File does not validate against the SHACL Shapes SHACL (MetaSHACL) file.\n"
                + text
            )
    native_validation = _shared_runtime(data_graph) is not None
    original = data_graph
    dataset_preparation = not advanced and ont_graph is None and inference in (None, "none")
    if caller_shapes:
        data_graph, shacl_graph = _prepare_public_shapes(
            data_graph,
            shacl_graph,
            data_graph_format,
            shacl_graph_format,
            ont_graph,
            inference,
            do_owl_imports,
            dataset_preparation=dataset_preparation,
        )
    inference = inference_mode(inference)
    ontology = None
    program = inferred = None
    if native_validation and ont_graph is not None:
        ontology = _Ontology(ont_graph, ont_graph_format, do_owl_imports)
    if inference is not None:
        if not native_validation:
            data_graph, shacl_graph = _loaded(data_graph, data_graph_format, shacl_graph)
        program = _compile_for_data(
            shacl_graph,
            data_graph,
            shacl_graph_format,
            advanced,
            conditional_shapes=conditional_shapes,
            conformance=info.requested,
            use_shapes=None if all_references else use_shapes,
        )
        if ont_graph is not None and ontology is None:
            ontology = _Ontology(ont_graph, ont_graph_format, do_owl_imports)
        plain = program._without_callbacks(js, None if all_references else use_shapes)
        if plain is None:
            data_graph, ont_graph, program = for_callbacks(
                data_graph,
                ontology,
                native_validation,
                inference,
                program,
                literal_focus=all_references or _has_literal(focus_nodes),
                shared=inplace and at_hand,
            )
            ont_graph_format, do_owl_imports = "nt", False
            native_validation, ontology = False, None
        else:
            program, js = plain, False
            if not native_validation:
                inferred = InferredData(data_graph, ontology, inplace=inplace)
                data_graph = inferred.graph
                focus_nodes = inferred.expand_names(focus_nodes, program._shape_namespaces)
    elif ontology_and_literals := _ontology_for_inferred(
        data_graph, ont_graph, ont_graph_format, do_owl_imports
    ):
        ontology, statement = ontology_and_literals
        program = _compile_for_data(
            shacl_graph,
            data_graph,
            shacl_graph_format,
            advanced,
            conditional_shapes=conditional_shapes,
            conformance=info.requested,
            use_shapes=None if all_references else use_shapes,
        )
        plain = program._without_callbacks(js, None if all_references else use_shapes)
        if plain is None:
            raise already_inferred(program, statement)
        program, js = plain, False
        inferred = InferredData(data_graph, ontology, inplace=inplace)
        data_graph = inferred.graph
    original_snapshot = None
    if not native_validation and inferred is None:
        if is_oxigraph_store(data_graph):
            original_snapshot = _input(data_graph)
        data_graph = _prepare_data(
            replace(original_snapshot) if original_snapshot is not None else data_graph,
            data_graph_format,
            ont_graph,
            ont_graph_format,
            inference,
            do_owl_imports,
        )
    if check_dash and native_validation:
        # The check looks for what is inferred, also if the caller does not want it in the data.
        data_graph = native_graph(data_graph)
        if not inplace:
            data_graph = DataGraph.from_rdflib(data_graph).clone().impl
    elif check_dash and inferred is None:
        snapshot = _input(data_graph, data_graph_format)
        data_graph = Input(
            snapshot.source,
            snapshot.format,
            snapshot.base,
            snapshot.blank_nodes,
            snapshot.namespaces,
            snapshot.preserve_ids,
        )
    if program is None:
        program = _compile_for_data(
            shacl_graph,
            data_graph,
            shacl_graph_format,
            advanced,
            conditional_shapes=conditional_shapes,
            conformance=info.requested,
            use_shapes=None if all_references else use_shapes,
        )
    if check_dash:
        from .conformance import require_test_cases

        require_test_cases(program.graph)
    result = program._validate(
        data_graph,
        data_graph_format=data_graph_format,
        inplace=(inplace or check_dash) and program._refused is None,
        inference=inference if native_validation or inferred is not None else None,
        iterate_rules=iterate_rules,
        max_rule_iterations=max_rule_iterations,
        max_validation_depth=max_validation_depth,
        allow_infos=allow_infos,
        allow_warnings=allow_warnings,
        abort_on_first=abort_on_first,
        focus_nodes=focus_nodes,
        use_shapes=use_shapes,
        _normalize_report_literals=report_normalize,
        _prepare_dataset=dataset_preparation,
        _ontology=ontology,
        _js=js,
        _all_references=all_references,
        _given=given,
        _private=inferred is not None,
    )
    after_callbacks(inference, program)
    borrowed_original = isinstance(data_graph, DataGraph) and data_graph.impl is original
    if inferred is not None:
        if inplace and (isinstance(original, Graph) or is_oxigraph_store(original)):
            inferred.write_back(original)
        if check_dash:
            data_graph = inferred.facts()
    elif (
        inplace
        and isinstance(original, Graph)
        and original is not data_graph
        and not borrowed_original
    ):
        merge_graph(original, load_from_source(data_graph), changed_copy=True)
    elif inplace and is_oxigraph_store(original) and original is not data_graph:
        snapshot = _input(data_graph)
        commit_serialized(original, snapshot.source, before=original_snapshot)
    changes.finish(
        original, **program._after_changes(use_shapes, validates=True, repeats=iterate_rules)
    )
    if check_dash:
        from .conformance import check_dash_result

        _, report, text = result
        return check_dash_result(report, program.graph, data_graph), report, text
    if serialize_report_graph:
        conforms, report, text = result
        fmt = serialize_report_graph if isinstance(serialize_report_graph, str) else "turtle"
        result = conforms, write_graph(report, fmt, encoding="utf-8"), text
    return result


_validate_direct = _restore_selected_failure(validate)
validate = _restore_selected_failure(_failure_result(validate))


@reads_once
@_rules_of_facts
def shacl_rules(
    data_graph,
    *args,
    shacl_graph=None,
    data_graph_format=None,
    shacl_graph_format=None,
    advanced=True,
    conditional_shapes=False,
    inplace=False,
    iterate_rules=False,
    max_rule_iterations=100,
    max_validation_depth=None,
    inference=None,
    ont_graph=None,
    js=False,
    debug=False,
    do_owl_imports=False,
    ont_graph_format=None,
    focus_nodes=None,
    use_shapes=None,
    serialize_expanded_graph=False,
    serialize_expanded_graph_format=None,
    conformance=_UNSET,
    **kwargs,
):
    info = select(conformance, data_graph, shacl_graph, ont_graph)
    js = _options("shacl_rules", js, kwargs)
    # pySHACL accepts None for `inplace`, and runs rules whatever `advanced` says.
    advanced, inplace = True, bool(inplace)
    if max_validation_depth is None:
        # The limit of pySHACL for the conditions of rules.
        max_validation_depth = 999
    caller_shapes = shacl_graph is not None
    if shacl_graph is None:
        shacl_graph, shacl_graph_format = data_graph, data_graph_format
    original = data_graph
    adds = ont_graph is not None or inference not in (None, False, "", "none")
    changes = Changes()
    given = Given(original, copied=not inplace, added=adds, changes=changes)
    public_input_view = None
    if isinstance(original, DataGraph):
        public_input_view = original
    elif isinstance(original, Graph):
        public_input_view = DataGraph.from_rdflib(original)
    document = _document_source(original)
    if document:
        data_graph = load_from_source(
            original, rdf_format=data_graph_format, multigraph=True, _bind_namespaces="core"
        )
    if caller_shapes:
        data_graph, shacl_graph = _prepare_public_shapes(
            data_graph,
            shacl_graph,
            data_graph_format,
            shacl_graph_format,
            ont_graph,
            inference,
            do_owl_imports,
        )
    native_rules = _shared_runtime(data_graph) is not None
    ontology = program = inferred = None
    if native_rules and ont_graph is not None:
        # The native owner stages inoculation and pre-inference privately (ADR 0082).
        ontology = _Ontology(ont_graph, ont_graph_format, do_owl_imports)
    if inference_mode(inference) is not None:
        if not native_rules:
            data_graph, shacl_graph = _loaded(data_graph, data_graph_format, shacl_graph)
        program = _compile_for_data(
            shacl_graph,
            data_graph,
            shacl_graph_format,
            advanced,
            rules=True,
            conditional_shapes=conditional_shapes,
            conformance=info.requested,
            use_shapes=use_shapes,
        )
        if ont_graph is not None and ontology is None:
            ontology = _Ontology(ont_graph, ont_graph_format, do_owl_imports)
        plain = program._without_callbacks(js, use_shapes, rules=True)
        if plain is None:
            data_graph, ont_graph, program = for_callbacks(
                data_graph,
                ontology,
                native_rules,
                inference,
                program,
                rules=True,
                literal_focus=_has_literal(focus_nodes),
                shared=inplace and _at_hand(original),
            )
            ont_graph_format, do_owl_imports = "nt", False
            native_rules, ontology = False, None
        else:
            program, js = plain, False
        if plain is not None and not native_rules:
            inferred = InferredData(data_graph, ontology, inplace=inplace)
            focus_nodes = inferred.expand_names(focus_nodes, program._shape_namespaces)
            program.shacl_rules(
                inferred.graph,
                _private=True,
                inplace=True,
                iterate_rules=iterate_rules,
                max_rule_iterations=max_rule_iterations,
                max_validation_depth=max_validation_depth,
                focus_nodes=focus_nodes,
                use_shapes=use_shapes,
                inference=inference,
                _ontology=ontology,
            )
            data_graph = inferred.facts("core" if document else "rdflib")
    elif ontology_and_literals := _ontology_for_inferred(
        data_graph, ont_graph, ont_graph_format, do_owl_imports
    ):
        ontology, statement = ontology_and_literals
        program = _compile_for_data(
            shacl_graph,
            data_graph,
            shacl_graph_format,
            advanced,
            rules=True,
            conditional_shapes=conditional_shapes,
            conformance=info.requested,
            use_shapes=use_shapes,
        )
        plain = program._without_callbacks(js, use_shapes, rules=True)
        if plain is None:
            raise already_inferred(program, statement)
        program, js = plain, False
        inferred = InferredData(data_graph, ontology, inplace=inplace)
        program.shacl_rules(
            inferred.graph,
            _private=True,
            inplace=True,
            iterate_rules=iterate_rules,
            max_rule_iterations=max_rule_iterations,
            max_validation_depth=max_validation_depth,
            focus_nodes=focus_nodes,
            use_shapes=use_shapes,
            _ontology=ontology,
        )
        data_graph = inferred.facts("core" if document else "rdflib")
    original_snapshot = None
    if not native_rules and inferred is None:
        if is_oxigraph_store(data_graph):
            original_snapshot = _input(data_graph)
        data_graph = _prepare_data(
            replace(original_snapshot) if original_snapshot is not None else data_graph,
            data_graph_format,
            ont_graph,
            ont_graph_format,
            inference,
            do_owl_imports,
            _bind_namespaces="core" if document else "rdflib",
        )
    expand_inplace = inplace
    rdflib_object = isinstance(original, Graph) and _shared_runtime(original) is None
    if rdflib_object:
        owns_preparation = data_graph is not original
        if owns_preparation:
            prepared = public_input_view.clone()
            merge_graph(prepared, data_graph, changed_copy=True)
            data_graph = prepared
        elif not isinstance(data_graph, DataGraph):
            data_graph = public_input_view
        if not inplace and not owns_preparation:
            data_graph = data_graph.clone()
        expand_inplace = True
    if inferred is not None:
        # The rules have run on the private graph, together with the inference.
        result = result_policy(data_graph, program.conformance)
    else:
        if program is None:
            program = _compile_for_data(
                shacl_graph,
                data_graph,
                shacl_graph_format,
                advanced,
                rules=True,
                conditional_shapes=conditional_shapes,
                conformance=info.requested,
                use_shapes=use_shapes,
            )
        result = program.shacl_rules(
            data_graph,
            data_graph_format=data_graph_format,
            inplace=expand_inplace,
            iterate_rules=iterate_rules,
            max_rule_iterations=max_rule_iterations,
            max_validation_depth=max_validation_depth,
            focus_nodes=focus_nodes,
            use_shapes=use_shapes,
            inference=inference if native_rules else None,
            _ontology=ontology,
            _js=js,
            _given=given,
            **({"_return_dataset": True} if document else {}),
        )
        after_callbacks(inference, program)
    borrowed_result = isinstance(result, DataGraph) and result.impl is original
    if (
        inplace
        and isinstance(original, Graph)
        and original is not data_graph
        and not borrowed_result
    ):
        merge_graph(original, result, changed_copy=True)
        result = original
    elif inplace and is_oxigraph_store(original) and original is not data_graph:
        if inferred is not None:
            inferred.write_back(original)
        else:
            commit_serialized(original, _input(data_graph).source, before=original_snapshot)
    targets = [result, original] if inplace else [result]
    changes.finish(
        *targets, **program._after_changes(use_shapes, validates=False, repeats=iterate_rules)
    )
    if document:
        result = DataGraph.from_rdflib(result)
    if serialize_expanded_graph:
        if isinstance(result, DataGraph):
            result = result._view
        rdf_format = serialize_expanded_graph_format or "trig"
        if (
            rdf_format in {"json-ld", "nquads"}
            and isinstance(result, Graph)
            and not result.context_aware
        ):
            dataset = Dataset()
            context = dataset.graph(result.identifier)
            context += result
            for prefix, namespace in result.namespaces():
                dataset.bind(prefix, namespace)
            result = dataset
        return write_graph(result, rdf_format)
    if inplace and public_input_view is not None:
        return public_input_view
    if isinstance(original, Graph) and not isinstance(result, DataGraph):
        result = DataGraph.from_rdflib(result)
    return result


def _emit_recursion_warnings(messages):
    # Emit before committing rule/inference additions. A warnings-as-errors
    # policy must leave the caller's Graph or Store untouched.
    for message in messages:
        warnings.warn(ShapeRecursionWarning.reported(message), stacklevel=3)


def _options(function, js, kwargs):
    """Warn about options without effect; return whether SHACL-JS runs, as pySHACL decides it.

    pySHACL ignores what it doesn't know, which hides a misspelled name.
    """
    _shape_warnings.log(
        ("%s() has no option %s, so it has no effect.", function, name)
        for name, value in sorted(kwargs.items())
        if value not in (None, False)
    )
    return bool(js) and javascript_available()


def _at_hand(data):
    """Whether a function in Python can have the graph that validation adds facts to.

    It can't for a text or stream, nor for several graphs, which are combined in a new one.
    """
    return not (
        isinstance(data, (str, bytes, PurePath, Source)) or _is_multi_data_graph_input(data)
    )


def _has_literal(nodes):
    return any(isinstance(node, Literal) for node in nodes or [])


def _running(extensions, given, prepared, data, *, advanced):
    """The context of a run, in which code in Python can query the data as with pySHACL."""
    if extensions is None:
        return nullcontext()
    extensions.one_graph = given.one_graph(prepared)
    extensions.changes = given.changes
    return extensions.running(data.namespaces, advanced=advanced)


def _expand_names(graph, names, *, exact=False):
    """The IRIs of names, prefixed or not; with ``exact`` also literals and blank nodes.

    pySHACL reads its options as text: a literal or blank node counts as the IRI
    that its text is, and is an error otherwise.
    """
    result = []
    namespaces = graph if isinstance(graph, dict) else dict(graph.namespaces())
    for name in names or []:
        if isinstance(name, (BNode, Literal)):
            if exact:
                result.append(term_record(name))
            elif name.lower().startswith(("http:", "https:", "urn:", "file:")):
                result.append(str(name))
            else:
                raise TypeError(f"Argument must be a string, not {type(name).__name__}.")
            continue
        prefix, sep, local = str(name).partition(":")
        result.append(
            str(namespaces[prefix]) + local if sep and prefix in namespaces else str(name)
        )
    return result


def _loaded(data, rdf_format, shapes):
    """Read a document that holds data and shapes once. Other data is loaded already."""
    if isinstance(data, (Graph, DataGraph)) or is_oxigraph_store(data):
        return data, shapes
    data = load_from_source(data, rdf_format=rdf_format, multigraph=True)
    shapes = ShapesGraph._of(data)
    shapes._numeric_booleans = False
    return data, shapes


def _prepare_data(
    data, rdf_format, ontology, ontology_format, inference, imports, *, _bind_namespaces="rdflib"
):
    inference = inference_mode(inference)
    if ontology is None and inference in (None, "none"):
        return data
    multigraph = not isinstance(data, Graph) or data.context_aware
    if not isinstance(data, (Graph, Input)) and not is_oxigraph_store(data):
        data = load_from_source(data, rdf_format=rdf_format, multigraph=True)
    snapshot = _input(data, rdf_format)
    source, source_format = snapshot.source, snapshot.format
    namespaces = dict(snapshot.namespaces)
    if ontology is not None:
        ont = _input(
            without_literal_subjects(
                load_from_source(
                    ontology,
                    rdf_format=ontology_format,
                    do_owl_imports=imports,
                    _bind_namespaces=_bind_namespaces,
                )
            ),
            flatten=True,
        )
        for prefix, namespace in ont.namespaces.items():
            namespaces.setdefault(prefix, namespace)
        source = _inoculated(source, source_format, ont.source, multigraph)
        source_format = "nquads"
    if inference not in (None, "none"):
        source = _native.infer(
            source, source_format, inference, "urn:pyshacl:inference" if multigraph else None
        )
        source_format = "nquads"
    if is_oxigraph_store(data) or isinstance(data, Input):
        return Input(
            source, source_format, None, snapshot.blank_nodes, namespaces, preserve_ids=True
        )
    result = _graph(
        source, snapshot.blank_nodes, preserve_ids=True, _bind_namespaces=_bind_namespaces
    )
    for prefix, namespace in namespaces.items():
        result.bind(prefix, namespace)
    return result


def _inoculated(source, source_format, ontology, multigraph):
    """The serialized data with the axioms of an N-Triples ontology added, as N-Quads."""
    if not multigraph:
        return _native.inoculate(source, source_format, ontology)
    # Like pySHACL, a dataset holds the copied axioms in a graph of their own.
    copied = _native.inoculate("", "nquads", ontology)
    return _native.inoculate(source, source_format, "") + "".join(
        f"{line.removesuffix(' .')} <urn:pyshacl:inoculation> .\n"
        for line in copied.split("\n")
        if line
    )


def _bind_missing(data_graph, ontology):
    """Give the caller's graph the ontology's prefixes that it does not bind itself."""
    if ontology is None:
        return
    bound = {prefix for prefix, _ in data_graph.namespaces()}
    for prefix, namespace in ontology.namespaces:
        if prefix not in bound:
            data_graph.bind(prefix, namespace)


def _staged_input(data_graph, ontology):
    """A native source as input for the standalone bindings, before and with the ontology.

    Extensions call back into Python, so they validate a copy of the data. The caller's graph is
    not changed here: ``inplace`` writes the additions back after validation succeeded.
    """
    before = _input(data_graph)
    multigraph = not isinstance(data_graph, (Graph, DataGraph)) or (
        data_graph.is_multigraph()
        if isinstance(data_graph, DataGraph)
        else data_graph.context_aware
    )
    return before, replace(
        before,
        source=_inoculated(before.source, before.format, ontology.source, multigraph),
        format="nquads",
        base=None,
        namespaces=before.namespaces | dict(ontology.namespaces) | before.namespaces,
    )


class _Ontology:
    """An ont_graph, parsed once, as one flattened N-Triples document and its prefixes.

    It is schema, read by random access while copying; the data graph is never copied or
    serialized for it on a native owner.
    """

    __slots__ = ("namespaces", "source")

    def __init__(self, ontology, ontology_format, imports):
        ont = _input(
            without_literal_subjects(
                load_from_source(ontology, rdf_format=ontology_format, do_owl_imports=imports)
            ),
            flatten=True,
        )
        self.source = ont.source
        self.namespaces = tuple(ont.namespaces.items())

    def missing(self, bound):
        """The prefixes and namespaces that are not in `bound`."""
        prefixes = {prefix for prefix, _ in bound}
        return [item for item in self.namespaces if item[0] not in prefixes]

    def inoculation(self):
        """The pySHACL inoculation staged on a native owner."""
        load("rdflib_turbo._inoculation")
        from rdflib_turbo._inoculation import OntologyInoculation

        return OntologyInoculation(self.source, self.namespaces)


def _ontology_for_inferred(data, ontology, ontology_format, imports):
    """The ontology, and a statement about a literal that a graph of RDFLib has already.

    None if there is no ontology or no such statement.
    """
    if ontology is None or _shared_runtime(data) is not None:
        return None
    statement = first_literal_subject(data)
    return statement and (_Ontology(ontology, ontology_format, imports), statement)


def _is_multi_data_graph_input(value):
    return not isinstance(value, (str, bytes, Graph)) and isinstance(
        value, (Sequence, set, frozenset)
    )


@reads_once
def validate_each(
    data_graphs,
    *args,
    shacl_graph=None,
    ont_graph=None,
    advanced=False,
    inference=None,
    inplace=False,
    abort_on_first=False,
    allow_infos=False,
    allow_warnings=False,
    max_validation_depth=None,
    sparql_mode=False,
    focus_nodes=None,
    use_shapes=None,
    **kwargs,
):
    info = select(kwargs.get("conformance", _UNSET), data_graphs)
    kwargs["conformance"] = info.requested
    if not _is_multi_data_graph_input(data_graphs):
        raise ReportableRuntimeError("validate_each expects a sequence of data graphs to validate.")
    data_graphs = list(data_graphs)
    if not data_graphs:
        raise ReportableRuntimeError("No data graphs were provided for validate_each.")
    kwargs.update(
        shacl_graph=shacl_graph,
        ont_graph=ont_graph,
        advanced=advanced,
        inference=inference,
        inplace=inplace,
        abort_on_first=abort_on_first,
        allow_infos=allow_infos,
        allow_warnings=allow_warnings,
        max_validation_depth=max_validation_depth,
        sparql_mode=sparql_mode,
        focus_nodes=focus_nodes,
        use_shapes=use_shapes,
    )
    with _shape_warnings.one_call():
        return {index: validate(data, *args, **kwargs) for index, data in enumerate(data_graphs)}


@reads_once
def meta_validate(shacl_graph, inference="rdfs", **kwargs):
    info = select(kwargs.get("conformance", _UNSET), shacl_graph)
    kwargs["conformance"] = info.requested
    kwargs.pop("meta_shacl", None)
    kwargs.pop("metashacl", None)
    source_format = kwargs.pop("shacl_graph_format", None)
    source = load_from_source(shacl_graph, rdf_format=source_format)
    return validate(
        source,
        shacl_graph=Path(__file__).parent / "assets/shacl-shacl.ttl",
        inference=inference,
        **kwargs,
    )


from .conformance import evaluate_query_testcase, extract_query_and_expected_result
