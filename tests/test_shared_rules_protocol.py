"""Native rule expansion keeps dataset ownership inside its shared runtime."""

import json
from contextlib import contextmanager, nullcontext

import pyshacl_turbo as turbo
import pytest
import rdflib_turbo
from rdflib_turbo import _native as runtime

SHAPES = """@prefix sh: <http://www.w3.org/ns/shacl#> .
<urn:S> sh:targetNode <urn:s>; sh:class <urn:C>."""


REPORT = (
    "_:report <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> "
    "<http://www.w3.org/ns/shacl#ValidationReport> .\n"
    "_:report <http://www.w3.org/ns/shacl#conforms> "
    '"true"^^<http://www.w3.org/2001/XMLSchema#boolean> .\n'
)


@pytest.fixture
def provider(monkeypatch):
    calls = []

    class Failure(ValueError):
        pass

    class Program:
        def __init__(self, *args):
            calls.append(("compile", args))
            self.failure = False
            self.invalid = False

        @classmethod
        def from_compiled(cls, source, *, _comparison_policy):
            assert _comparison_policy is turbo._native._VALUE_COMPARISON_POLICY
            result = cls.__new__(cls)
            calls.append(("share", source))
            result.failure = False
            result.invalid = False
            return result

        def expand(self, source, settings, inplace):
            if self.failure:
                raise Failure("rule expansion failed")
            calls.append((source.store.backend._native, json.loads(settings), inplace))
            result = source if inplace else source.copy()
            if self.invalid:
                result = None if inplace else source
            return result, []

        def validate(self, native, settings, inplace):
            return True, REPORT, "Validation Report\nConforms: True\n", []

    monkeypatch.setattr(runtime, "SHARED_SHACL_PROTOCOL", 1, raising=False)
    monkeypatch.setattr(runtime, "SharedShapes", Program, raising=False)
    monkeypatch.setattr(runtime, "SharedValidationFailure", Failure, raising=False)
    monkeypatch.setattr(
        runtime, "SHACL_ENGINE_FINGERPRINT", turbo._native.SHACL_ENGINE_FINGERPRINT, raising=False
    )
    monkeypatch.setattr(
        rdflib_turbo.Dataset, "namespaces", lambda self: iter([("ex", "urn:")]), raising=False
    )
    monkeypatch.setattr(
        rdflib_turbo.Dataset,
        "_validate_shared_shapes",
        lambda source, program, settings, inplace: nullcontext(
            program.validate(source.store.backend._native, settings, inplace)
        ),
        raising=False,
    )

    @contextmanager
    def expand(source, program, settings, inplace):
        yield program.expand(source, settings, inplace)

    monkeypatch.setattr(rdflib_turbo.Dataset, "_expand_shared_shapes", expand)
    return calls


@pytest.mark.parametrize("inplace", [False, True])
def test_native_rules_preserve_wrapper_ownership_options_and_compilation(provider, inplace):
    data = rdflib_turbo.Dataset()
    program = turbo.compile_shapes(SHAPES)
    original = data.store.backend._native
    result = program.shacl_rules(
        data,
        inplace=inplace,
        iterate_rules=True,
        max_rule_iterations=4,
        max_validation_depth=None,
        focus_nodes=["ex:s"],
        use_shapes=["urn:S"],
    )
    assert isinstance(result, rdflib_turbo.Dataset)
    assert (result is data) is inplace
    assert data.store.backend._native is original
    if not inplace:
        assert result.store.backend._native is not original
    native, settings, actual_inplace = provider[1]
    assert native is original and actual_inplace is inplace
    assert settings == {
        "iterate_rules": True,
        "max_rule_iterations": 4,
        "max_validation_depth": 15,
        "focus_nodes": ["urn:s"],
        "use_shapes": ["urn:S"],
    }
    program.validate(data, use_shapes=["urn:S"])
    program.validate(data)
    program.shacl_rules(data)
    # The selection and the complete program are each shared once.
    shared = [call[1] for call in provider if call[0] == "share"]
    assert len(shared) == 2
    assert shared[1] is program._native is not shared[0]


def test_native_rules_guard_protocol_format_and_engine_before_conversion(provider, monkeypatch):
    program = turbo.compile_shapes(SHAPES)
    data = rdflib_turbo.Dataset()
    monkeypatch.setattr(runtime, "SHARED_SHACL_PROTOCOL", 0)
    # Like pySHACL, a parsed graph ignores data_graph_format; the guard still applies.
    with pytest.raises(RuntimeError, match="protocol 1"):
        program.shacl_rules(data, data_graph_format="turtle")
    with pytest.raises(RuntimeError, match="protocol 1"):
        program.shacl_rules(data)
    monkeypatch.setattr(runtime, "SHARED_SHACL_PROTOCOL", 1)
    monkeypatch.setattr(runtime, "SHACL_ENGINE_FINGERPRINT", "different")
    with pytest.raises(RuntimeError, match="different SHACL engine"):
        program.shacl_rules(data)
    assert not provider


def test_native_rules_translate_failure_without_replacing_dataset(provider):
    data = rdflib_turbo.Dataset()
    program = turbo.compile_shapes(SHAPES)
    program.shacl_rules(data)
    program._shared_program.failure = True
    original = data.store.backend._native
    with pytest.raises(turbo.ValidationFailure, match="rule expansion failed"):
        program.shacl_rules(data, inplace=True)
    assert data.store.backend._native is original


def test_compiled_rules_do_not_transport_native_input(provider, monkeypatch):
    data = rdflib_turbo.Dataset()
    program = turbo.compile_shapes(SHAPES)

    def forbidden(*args, **kwargs):
        raise AssertionError("native rules must stay in the dataset-owning runtime")

    monkeypatch.setattr(turbo, "_input", forbidden)
    for name in ("serialize", "to_rdflib", "from_rdflib"):
        monkeypatch.setattr(rdflib_turbo.Dataset, name, forbidden, raising=False)
    assert program.shacl_rules(data, inplace=True) is data
    assert isinstance(program.shacl_rules(data), rdflib_turbo.Dataset)


def test_public_rules_forward_native_input_without_replacing_wrapper(provider):
    data = rdflib_turbo.Dataset()
    assert turbo.shacl_rules(data, shacl_graph=SHAPES, inplace=True).impl is data


@pytest.mark.parametrize("rdf_format", ["nquads", "json-ld"])
def test_public_native_rules_delegate_requested_serialization(provider, monkeypatch, rdf_format):
    serialized = []

    def serialize(self, *, format):
        serialized.append((self, format))
        return "native output"

    monkeypatch.setattr(rdflib_turbo.Dataset, "serialize", serialize)
    result = turbo.shacl_rules(
        rdflib_turbo.Dataset(),
        shacl_graph=SHAPES,
        serialize_expanded_graph=True,
        serialize_expanded_graph_format=rdf_format,
    )
    assert result == "native output"
    assert len(serialized) == 1 and serialized[0][1] == rdf_format


@pytest.mark.parametrize("inplace", [False, True])
def test_native_rules_reject_invalid_provider_ownership_result(provider, inplace):
    data = rdflib_turbo.Dataset()
    program = turbo.compile_shapes(SHAPES)
    program.shacl_rules(data)
    program._shared_program.invalid = True
    with pytest.raises(RuntimeError, match="expansion result"):
        program.shacl_rules(data, inplace=inplace)
