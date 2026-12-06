# Conformance selection

`conformance=` selects a policy through the shared native provider. Python has
no separate parser or standards table. Only `current` is available: it preserves
the release's existing behavior, including its documented differences from
pySHACL. It does not certify exact reference compatibility or a complete
standards level.

```python
from rdflib import Graph, URIRef
from pyshacl_turbo import compile_shapes, prepare_target_data

shapes_graph = Graph().parse(data="""
    @prefix sh: <http://www.w3.org/ns/shacl#> .
    <urn:shape> a sh:NodeShape ; sh:targetNode <urn:focus> .
""", format="turtle")

compiled = compile_shapes(shapes_graph, conformance="current")
snapshot = prepare_target_data(Graph(), conformance="current")
assert compiled.targeting(snapshot, URIRef("urn:focus")) == [URIRef("urn:shape")]
conforms, report, text = compiled.validate(Graph(), conformance="current")
assert conforms
assert report.conformance.policy_id == compiled.conformance.policy_id
```

The keyword is accepted by `CompiledShapes`/`compile_shapes`, `validate`,
`validate_each`, `meta_validate`, `shacl_rules`, compiled validation/rule/targeting
methods, `ShapesGraph`, `ShapesGraph.targeting`, `Shape.focus_nodes`,
`TargetData` and `prepare_target_data`. `Validator` and `RuleExpandRunner`
accept it directly or through their `options` dictionary.

Omission inherits an existing compiled artifact or native data owner's policy;
fresh reference inputs select the native default. An explicit selection must
agree with all native owners and retained artifacts. Passing `None` is an error.
Conflicting runner options are rejected rather than overriding one another.

Compiled shapes, shape inspection objects, runners and targeting snapshots expose
read-only `.conformance` metadata. Its immutable `ConformanceInfo` preserves the
original request, canonical selection and release-specific policy identity.
Graph reports and rule results retain the effective operation policy. Metadata
does not add RDF statements or change the validation tuple. Serialized report
and rule output remains bytes/text; inspect the compiled object for its policy.

## Reuse and failure behavior

Shape compilation keys include semantic policy identity. Target caches belong
to a policy-bound snapshot and key on the immutable compiled artifact, retaining
its policy and original RDF term objects. Native compatibility is checked before
evaluating a new artifact/snapshot pair; cache hits need no repeated parsing.
Equal
request spellings can share an immutable native program while their public
objects retain separate request diagnostics. A target snapshot retains its
actual policy and data for its entire lifetime. Preparing that snapshot again
checks an explicit selection and returns the same object. Prepare a new snapshot
after changing data, and explicitly recompile after changing shapes.

The native bindings check program/snapshot and program/native-owner compatibility.
An artifact cannot reinterpret another owner's terms. Unsupported selections fail
before source loading, compilation, inference, validation or rule writes. A
selection failure on a native transaction aborts preceding staged writes even
when its exception is caught; subsequent operations fail as closed.

## Inspection and command line

`inspect_conformance`, `resolve_conformance` and `ConformanceInfo` are exported
from `pyshacl_turbo` as the same native authority used by the provider.
Inspection can describe a declared but unavailable target. Resolution and
execution raise `NotImplementedError` for it. Invalid syntax and unknown values
raise `ValueError`; non-string inputs raise `TypeError`.

```console
pyshacl-turbo --conformance current --shapes shapes.ttl data.ttl
pyshacl-turbo-rules --conformance current --shapes rules.ttl data.ttl
```

Both CLI paths preflight the profile before opening input or output files.
Unsupported profiles return exit status 3; malformed selections return 2.

The exact-reference bundle and dated standards vectors in
[the shared contract](https://github.com/legra-ai/rdflib-turbo/blob/main/docs/adr/0085-explicit-conformance-profiles.md)
remain unavailable until their complete implementation and conformance gates
pass. Existing extensions such as `conditional_shapes=True` retain their
behavior under `current`; they do not activate a complete SHACL 1.2 profile.
