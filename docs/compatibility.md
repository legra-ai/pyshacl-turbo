# Compatibility and remaining work

The public Python module is `pyshacl_turbo`. Runtime validation, rules, SPARQL,
report construction and inference execute in Rust. The pinned differential
reference is pySHACL 0.40.1. The goal is complete drop-in compatibility,
including SHACL-JS.
See [ADR 0020](adr/0020-measure-the-complete-public-contract.md).

## Measurements

The [direct public-contract report](direct-contract.md) and
[raw observations](direct-contract.json) call both installed engines without
the upstream bridge. They compare API result structure, RDF graph scope, exact
report text, error attributes, warnings, mutations, CLI behavior and public
export availability. Timeouts and reference failures have their own outcomes.
The catalogue is an expanding set of probes, not an overall compatibility
percentage. Class availability is separate from class behavior.

Reproduce it with:

```sh
uv run --locked --extra test python scripts/compare_contract.py --output direct-contract.json
```

CI checks the committed inventory and rejects regressions from equal cases.
It retains known differences as differences. Timings are diagnostic; they are
not CI speed thresholds. See the [workload benchmark](../benchmarks/drop-in.md)
for larger Core, rule, shape-count and SPARQL workloads.

The latest Turbo run passes **411/411 cases (100%)** in the locally corrected
upstream suite: 400 unchanged behavioral cases, eight cases that read their web
files from a local server, one corrected fixture, and two native equivalents.
All cases must pass in CI.
The Turbo run executes twice: with the rdflib-turbo and owlrl-turbo import
aliases off, so the suite's `rdflib.Graph()` is an RDFLib graph, and with every
alias on, so it is a native rdflib-turbo graph. Both runs must pass every case
and reconcile with the divergence ledger.

The complete upstream suite contains 411 parametrized cases (403 without the
SHACL-JS cases, which run where pyduktape2 installs: CPython 3.13 and older), including
functions in package initializers and nonstandard filenames. See
[upstream-coverage.json](upstream-coverage.json) for current case-level outcomes.
The test bridge blocks reference validation and rule execution. Both engines run
with upstream failure allowances disabled. Skips and collection errors never
count as passes.

Current report IDs use repository-relative fixture paths for parametrized cases.
Moving the checkout between macOS and Linux does not change the inventory;
fixture names, parameter values and native-equivalent mappings remain intact.

Two implementation-specific cases have explicit native equivalents, recorded in
the JSON. They verify native SPARQL function invocation and the Store adapter,
instead of a reference Python callback or wrapper class name. See
[ADR 0009](adr/0009-native-af-and-compatibility-audit.md).

The eight locally served cases do not depend on other web servers. Their tests
and assertions are unchanged, and the engines still read the files over HTTP;
only the address leads to a server on the same machine. Six of them read the
copies of pySHACL's own files in this repository. `test_98` and `test_154` read
small files of our own, with what the two pySHACL issues are about: a server
that sends HTML unless Turtle is asked for, RDF/XML without a usable content
type, and a JSON-LD context for organizations inside organizations. The faulty
pySHACL versions 0.17.0.post2 and 0.19.1 fail on them. These two cases no longer
cover the real, large `http://datashapes.org/schema` and schema.org context. See
[local_web.py](../tests/upstream_support/local_web.py). `bad_test_070` also
reads from the local server, but stays a locally corrected case. Its file has no
licence, so this repository has no copy: a CI job downloads it once, with retries,
for the test and its audit.

The reference run passes 409/411 after the same fixture correction: two
`shapesGraph-001` variants fail after disabling upstream allowances. These
reference failures remain in [upstream-reference.json](upstream-reference.json).
Turbo passes the two shapesGraph cases. Reference failures are not relabeled as
Turbo passes.

The [local correction](../vendor/pyshacl-issue-70.patch) fixes `bad_test_070`'s
incorrect expectation that invalid geometry data conforms. It now asserts the
single missing-class violation, including its focus node, path and value, then
supplies `sf:Point rdfs:subClassOf geo:Geometry` and asserts conformance. Its
remote shapes are pinned to the audited immutable revision. The
[fixture audit](reference-fixture-audit.json) runs this actual corrected test
with both engines and requires isomorphic reports for both input states.
Both engines pass the corrected test. The report marks it with `local_correction`;
this is a locally corrected suite result, not a claim that the unmodified
upstream test now passes. The previous uncorrected Turbo result was 402/403.
See [ADR 0018](adr/0018-correct-upstream-geometry-fixture.md).

The pinned W3C suite now runs through both public input paths. Document inputs
pass **120/120 (100%)**: 98 Core and 22 SPARQL. RDFLib Graph inputs still pass
**119/120**: 97/98 Core and 22/22 SPARQL. The `uniqueLang-002` discrepancy remains
a strict expected failure for Graph input. pySHACL's document loader and ordinary
Graph input interpret the numeric boolean spelling differently; see ADR 0007.
The document run adds API coverage without changing engine semantics or the
original Graph measurement. Both runs compare report fields, result multiplicity
and paths. Graph inputs require exact input blank-node identity; document inputs
compare their descriptions and shared references across independent parses.
See [ADR 0014](adr/0014-complete-python-coverage.md). A finite passing suite does
not prove universal compatibility.

The pinned [W3C SHACL 1.2 suite](../tests/w3c12) is graded case by case for
Turbo and plain pySHACL with Graph inputs; the README lists the counts per suite
and per test type. Node-expression, inference-rule and SPARQL-RL cases and
inputs in RDF 1.2 Turtle syntax are counted as not-run with a typed reason.
Every difference from pySHACL in any suite, and the `uniqueLang-002` W3C
expectation above, is an entry in the one
[divergence ledger](../tests/divergences.toml). CI fails on an unlisted
difference and on a stale entry. Only vendored upstream cases count as upstream
passes; the issue-70 fixture is locally corrected, eight other cases are locally
served and the native equivalents are first-party. See [ADR 0047](adr/0047-conformance-divergence-ledger.md).

The complete Python package has **100% line and branch coverage**, enforced by
CI with no omitted package files. The pySHACL 0.40.2 code ported for
`import pyshacl` is a separate package, `pyshacl_turbo_ported`, checked against
pySHACL by the differential drop-in tests rather than by this measurement. This measures executed Python API/CLI code,
not Rust coverage or universal SHACL compatibility. The coverage expansion found
and fixed N-Quads CLI report serialization, lost namespace bindings in combined
inputs, and acceptance of malformed DASH reports missing `sh:conforms`.

## Implemented

- All Core constraint families and all seven property-path forms.
- Count, length and qualified-count parameters use exact arbitrary-precision
  integers with the reference's separate datatype rules. Default messages,
  noncanonical integer forms and qualified empty-batch behavior have 141
  additional regressions; see [ADR 0016](adr/0016-exact-integer-parameters.md).
- Native Core pattern matching supports Python lookarounds, backreferences,
  conditionals, atomic groups, Unicode/ASCII modes and scoped flags. An additional
  82 regressions compare reports, syntax errors, reuse and mutation behavior;
  see [ADR 0013](adr/0013-native-python-patterns.md).
- SPARQL constraints, ASK/SELECT custom components, target queries, parameterized
  target types, prefix declarations and SHACL variable prebinding.
- Native SPARQL REGEX and REPLACE follow the pinned Python/RDFLib behavior,
  including Python constructs, replacement groups and empty matches. Native
  callbacks and query JSON preserve exact literal identity. Default min/max-count
  messages now agree with the reference. An additional 104 regression cases
  exercise these paths; see [ADR 0015](adr/0015-native-sparql-patterns.md).
- SPARQLRules and TripleRules, ordering, conditions and bounded iteration.
- Native ASK/SELECT functions, nested node expressions, function argument products,
  paths, union, intersection and filterShape; expression constraints.
- Native RDFS/OWL-RL inference and selective ontology inoculation. No runtime
  owlrl or reference-validator dependency. Native rdflib-turbo Graphs, Datasets,
  Stores and transactions stage `ont_graph` inoculation privately on their own
  owner and publish it only with `inplace=True` (rdflib-turbo ADR 0082).
- RDFLib Graph/Dataset and optional PyOxigraph Store inputs, including named
  graphs. Rust callers can supply an oxigraph::Store directly.
- Paths, URLs, files, text and bytes; Turtle, TriG, N-Triples, N-Quads, RDF/XML, N3
  and JSON-LD boundary formats; imports, Meta-SHACL, focus/shape selection,
  severity options, multiple input graphs, report serialization and CLI tools.
- N3 text with formulas (`{ ... }`) in data and shapes, and graphs of RDFLib and rdflib-turbo
  that hold formulas and variables. The statements inside a formula are no facts. A graph is validated
  through a copy of its facts, in which each formula and variable is a blank node. When
  pySHACL infers on a Dataset it does count the statements inside formulas, and reports
  violations that are not there. A report names a formula by its blank node, where pySHACL
  makes an invalid IRI from the text of the Python object. `shacl_rules` takes shapes and an
  ontology with formulas, and raises `NotImplementedError` for data with formulas.
- Stable human-readable reports, blank-node descriptions and namespace bindings.
- Exact plain-string versus explicit xsd:string identity for RDFLib and document
  inputs, including Core comparisons, cardinality, SPARQL sameTerm and rule output.
  Store strings retain their adapter's explicit xsd:string identity.
- Dataset, document and Store inference in `urn:pyshacl:inference`. Blank-node
  descriptions retain source graph scope; RDF reports still include inference.
- Reference constraint-path recursion warnings and skipped recursive edges,
  including rule conditions; configurable validation depth (default 15).
  Undefined scalar functions follow SPARQL expression-error semantics. Registered
  SHACL callback errors still propagate. See [ADR 0012](adr/0012-reference-recursion-and-expression-errors.md).
- Native datatype and annotation axioms, datatype subsumption and combined-mode
  RDFS/OWL bindings. Complete inferred-graph comparisons now pass for 21 local
  cases without generalized RDF, covering all three inference modes. Native
  key matching preserves blank-node class identity and checks every key property.

Imported parameter declarations with `sh:node` annotations no longer become
executable shapes solely because of those annotations. Explicit targets, shape
types and incoming shape references still require a supported validator.
The upstream DASH import regression now passes; see
[ADR 0010](adr/0010-parameter-roles-and-native-inference.md).

Store input uses native N-Quads across the independent Python extensions, without
an intermediate RDFLib data graph. It is a copy. With inference, the copy is a
private dataset of rdflib-turbo, filled quad by quad. The direct Rust Store API copies
quads without RDF text. Store commits add only newly derived quads, atomically,
after successful execution. They do not replay the original snapshot over
concurrent deletions. Neither path introduces Tokio or asynchronous I/O.

## Known limits

- Existing `import pyshacl` code runs on Turbo through the start-up alias
  ([ADR 0049](adr/0049-pyshacl-import-alias.md)). `tests/test_dropin_surface.py`
  compares the served modules, public names, class attributes and call signatures
  with the pySHACL 0.40.2 source; `tests/dropin_known_gaps.txt` lists every
  remaining difference and may only shrink; it is now empty. pySHACL's
  constraint, function, rule, target and SHACL-JS modules are served as
  pySHACL's own code. Public `Validator` and `RuleExpandRunner` classes are
  available at the package root and their corresponding modules, using the
  RDFLib-backed `DataGraph` adapter, and honour `USE_FULL_MIXIN` in
  `pyshacl.validator` and `pyshacl.rule_expand_runner`. `Shape` and
  `ShapesGraph` carry pySHACL's members and signatures: `Shape.validate` runs
  natively for IRI and blank-node shapes and for IRI, blank-node and literal
  focus nodes, and returns pySHACL's `(conforms, results)`. For a node that the
  shapes graph has no shape for it raises the `ShapeLoadError` that
  `use_shapes` raises: pySHACL checks nothing and says that the data conforms,
  unless the node has constraints without being declared or used as a shape;
  `value_nodes`, `focus_nodes_sparql`, `advanced_target` and
  `find_custom_constraints` are pySHACL's code. The `ShapesGraph` function and
  target-type registries and `enable_js` behave as in pySHACL, and the native
  engine calls what they hold where pySHACL calls it
  ([ADR 0009 amendment](adr/0009-native-af-and-compatibility-audit.md)):
  registered functions in node expressions, registered target types,
  custom constraint components implemented in Python, and SHACL-JS functions,
  constraints, constraint components, targets, target types and rules. `ValidationFailure` is pySHACL's class, a
  `ReportableRuntimeError` built from a message. `prepare_target_data(graph)` creates an immutable native
  snapshot for repeated `Shape.focus_nodes(snapshot)` calls, sharing parsing and
  cached target sets. Prepare a new snapshot when source mutations should be
  visible. Ordinary Graph calls continue to read fresh data. Top-level
  `shacl_rules()` results expose RDFLib objects rather than the reference's DataGraph wrapper, with observable
  interface differences. A shapes graph that cannot be used raises the class that pySHACL raises, such as `ShapeLoadError`,
  `ConstraintLoadError` or `RuleLoadError`. It is also a `ValueError` (`NotImplementedError` for an unknown type of rule), as in earlier versions.
- A function in Python can query the data with the functions of the shapes graph
  (`sh:SPARQLFunction`, and `sh:JSFunction` with `js=True`) and with the prefixes of the
  data, as in pySHACL
  ([ADR 0052](adr/0052-functions-of-shapes-in-rdflib-queries.md)). This needs
  `advanced=True`. The functions belong to the graph that your function gets. Other graphs
  over the same store have them too, such as those of `get_context()` and `graphs()`, and so
  do copies by `data.clone()` and `data.cbd()`. A graph that you keep after the validation
  keeps them.
  These do not have them:

  - a graph that you make yourself, such as `Graph()`, `data.impl + other` or a
    `ReadOnlyGraphAggregate`, and the shapes graph
  - what RDFLib makes of `data.impl`: `cbd()` and `skolemize()`
  - a graph that was pickled
  - a query by `evalQuery(data, …)` or with `use_store_provided=False`

  RDFLib then takes the call for an error, so a `FILTER` finds nothing, **without a
  message**. In pySHACL these work.
  Query the graph that you got, or a clone of it with your own statements:

  ```python
  def is_known(data, node):
      mine = data.clone()  # not Graph()
      mine.add((node, RDF.type, EX.Candidate))
      return Literal(bool(list(mine.query("SELECT * { ?s a ex:Candidate FILTER(ex:known(?s)) }"))))
  ```

  If the shapes have functions, a `processor=` or `result=` that a function in Python gives
  to `query()` or `update()` is not used, also when the query calls none of them: RDFLib does
  not tell the store of the graph about these. With `use_store_provided=False` they are used,
  but then the functions of the shapes are not found. pySHACL uses them in both cases.

  Seven differences from pySHACL 0.40.2 are on purpose:
  - A function gets its parameters only. In pySHACL, a variable of the calling query has
    its value in the function too, so `ASK { $x a ?t }` is false if the caller uses `?t` for
    something else. SHACL-AF 5.4 pre-binds the parameters only.
  - A `sh:select` without a row, or whose result variable is unbound in that row, gives no
    value. In pySHACL the second is a `KeyError`. Without a row, pySHACL gives an empty Python list, which
    `COALESCE` and `BIND` take for a value. A JavaScript function that returns an RDF term
    gives that term.
  - An optional parameter that is left out has no value, as in SHACL-AF 5.2. In pySHACL the
    call is an error, so a `FILTER` is false.
  - A function without parameters can be called, as in `ex:now()`. SHACL-AF 5 allows it. In
    pySHACL the call is an error, and the query can lose its rows.
  - RDFLib's table of functions stays as it is. pySHACL puts the functions of the shapes
    there. It removes a function of the program with the same name, and `RuleExpandRunner`
    leaves the functions of the shapes there after an error.
  - Validations that run at the same time each use their own functions, also in threads that
    a function starts. In pySHACL, the last one that started decides what a name means for all.
  - A function that fails itself ends the validation. In pySHACL, RDFLib can take its error
    for "no value", or lose it.

  An argument that is an error, such as `1/0`, counts for its own row only: the call has no
  value there, and the other rows stay. An argument that fails, such as a function of your
  own that raises a `KeyError`, ends the validation. RDFLib itself takes a `TypeError` of
  such a function for "no value".
  A function with a `sh:returnType` that cannot be used is an error only when a query names
  it. A call with the wrong number of arguments gives no value, as in pySHACL. In a query of the
  shapes, such as `sh:sparql`, it is a `RuntimeError` here, and no value in pySHACL.
  A query with the same text is translated once in a validation. So call
  `rdflib.term.bind()` before the first query with a literal of that datatype.
- `pyshacl_turbo.graph_abstraction` exposes live `DataGraph` and `RdfLibDataGraph`
  adapters for RDFLib Graph and Dataset inputs, preserving caller stores and
  graph scopes. `DataGraph(store)` over a pyoxigraph `Store` returns pySHACL's
  `OxigraphDataGraph` (served as `pyshacl.graph_abstraction`, ported from pySHACL
  0.40.2), which validation accepts. Native rdflib-turbo Store graphs are rejected
  before conversion.
- SHACL-JS runs through pySHACL's own SHACL-JS code (pyduktape2) called back by
  the native engine. pyduktape2 publishes wheels only for CPython 3.6 to 3.13,
  and its source distribution does not build, so on CPython 3.14 and later
  `js=True` warns, as pySHACL does, that the `js` extra is not satisfied, and
  runs without JavaScript. The upstream `test/test_js` cases run where
  pyduktape2 is installed. With inference and literals in the data,
  JavaScript can stop with an error; see below.
- A constraint in JavaScript that is deactivated itself, such as
  `sh:js [ sh:deactivated true ; … ]`, has no results. SHACL-JS 6.2: "There are no
  validation results if the JavaScript-based constraint has true as a value for the
  property sh:deactivated." pySHACL 0.40.2 runs it, and so did pyshacl-turbo until
  0.10.53. So a node that only such a constraint reports conforms now. To get the
  results, remove `sh:deactivated` from the constraint.
- What needs JavaScript and does not run is named. Without `js=True` or without
  pyduktape2, `sh:js` constraints and functions declared only as `sh:JSFunction`
  have no result, as in pySHACL, so data can conform that was not checked. Each
  call logs a warning for each of them. A `sh:JSTarget` raises a
  `ReportableRuntimeError` that says what is missing; pySHACL raises
  `KeyError: 'type'`.
- `shacl_rules` doesn't look at the constraints of shapes, as in pySHACL: a constraint
  that `validate` can't use is no error there. What the condition of a rule uses is
  checked.
  What makes a shape is still read, and there the two differ for three kinds of wrong
  values, also when the rules are in other shapes:

  | Shape | pySHACL 0.40.2 | Turbo |
  | --- | --- | --- |
  | `ex:S sh:or ( )`, an empty list; also `sh:and` and `sh:xone` | `ShapeLoadError` | the rules run |
  | `ex:S sh:or [ rdf:first ex:A ]`, a list without an end; also `sh:and` and `sh:xone` | the rules run | `ShapeLoadError` |
  | `ex:S sh:deactivated "x"`, or another value that is no boolean, such as `1` | the rules run | `ShapeLoadError` |

- `validate` also accepts an empty list for `sh:and`, `sh:or` and `sh:xone`, which is a
  [well-formed SHACL list](https://www.w3.org/TR/shacl/#dfn-shacl-list), and
  `sh:qualifiedValueShape` without a count, which sets no limit. pySHACL raises a
  `ShapeLoadError` and a `ConstraintLoadError`.
- For a query of `sh:sparql` that can't be parsed, `validate` returns a
  `ValidationFailure`, as it does for every other query that SHACL forbids. pySHACL
  raises the `ParseException` of pyparsing.
- `sh:lessThan` and `sh:lessThanOrEquals` compare values with `<` and `<=` of SPARQL.
  [SHACL section 4.5.3](https://www.w3.org/TR/shacl/#LessThanConstraintComponent) asks
  for a result for each pair where that isn't true or that can't be compared, and SPARQL
  has no order for IRIs and blank nodes. So `sh:lessThan rdf:type` has a violation for
  each type of a node. pySHACL 0.40.2 compares IRIs as texts, also with a string, and
  raises a `ReportableRuntimeError` for a blank node.
- pySHACL ignores options that it doesn't know. Turbo does too, and logs a warning with
  the name of the option.
- The condition of a SHACL rule must be a shape that the shapes graph describes;
  otherwise the rule stops with a `RuleLoadError`, as in pySHACL. Two differences
  are on purpose:
  - Turbo also accepts shapes that pySHACL 0.40.2 overlooks: a node that has only
    a constraint or a parameter, such as `[ sh:nodeKind sh:IRI ]`, and what the
    draft of SHACL 1.2 adds, such as only `a sh:ShapeClass` or only
    `sh:targetWhere`.
  - That draft takes each value of `sh:condition` for a shape, so a misspelled name
    would be an empty shape that every node meets. Turbo reports the error, as
    pySHACL does. The case `rule-condition-only-named` of shacl-conformance
    expects the draft's result.
- Numbers and texts that a SHACL-JS function returns become well-formed literals,
  as [SHACL-JS section 8.2](https://www.w3.org/TR/shacl-js/#syntax-and-semantics-of-javascript-based-functions) requires.
  A number that is no value of its `sh:returnType` becomes an `xsd:decimal`; NaN
  and an infinite number have no result unless the type is `xsd:double` or
  `xsd:float`. pySHACL 0.40.2 keeps malformed literals such as
  `"1e-07"^^xsd:decimal`. In two cases Turbo keeps pySHACL's result instead of the
  specification's:
  - A whole number without `sh:returnType` is an `xsd:integer`. The specification
    says: "If R is a Number that can be converted to a well-formed literal with
    datatype xsd:decimal: return an xsd:decimal literal".
  - A text that is a value of its `sh:returnType` gets that type. The
    specification says: "If R is a String: return an xsd:string literal with the
    string as its lexical form".
- Warnings about a shapes graph, in the log `rdflib_turbo.shacl`, come with each
  call that is given the graph, once per call. `compile_shapes()` logs them when it
  compiles, and using the result again doesn't repeat them. Only the warning that
  JavaScript is ignored comes when compiled shapes are used, because that depends on
  the call. A log handler that raises an error doesn't stop the validation.

- Report formatting is substantially closer but not byte-for-byte identical.
  The upstream blank-node description case and issue 286 now pass; see
  [ADR 0011](adr/0011-literal-identity-and-report-graph-scope.md). Typed literals print pySHACL's
  ` = <converted value>` suffix (date-times, durations, binary values, XML and
  HTML literals), and `sh:and`/`sh:or`/`sh:xone`/`sh:not`/`sh:closed`/
  `sh:hasValue`/`sh:in`/`sh:equals`/`sh:disjoint` results carry pySHACL's
  default messages. Several `sh:or`/`sh:and`/`sh:xone` lists or `sh:not` values
  are listed in RDFLib insertion order, as in pySHACL. One text gap remains in
  the divergence ledger: an invalid `rdf:HTML` literal still prints the
  converted-value suffix.
- Report text cuts a blank-node description off after six nested blank nodes and
  reuses descriptions that earlier results finished, as pySHACL does. A shape with
  several failing constraints can still differ: pySHACL evaluates them in the order
  in which the shapes graph declares them, Turbo in a fixed order. This changes the
  order of nested details and, beyond six levels, which descriptions are cut off.
- `sh:in` messages differ from pySHACL's on purpose. Turbo lists the members in the
  shape's own order; pySHACL 0.40.2 prints them in Python set order, which varies
  between processes. Turbo's report text and canonical report graph are the same in
  every process, within the limits of [ADR 0051](adr/0051-deterministic-reports.md).
  The [divergence ledger](../tests/divergences.toml) records the difference, and
  `tests/test_report_determinism.py` checks both engines.
- `Validator.run()` honours the reference extension hooks. It calls
  `self.make_executor()` and validates with that executor's options
  (`advanced_mode`, `abort_on_first`, `allow_infos`, `allow_warnings`,
  `iterate_rules`, `max_validation_depth`, `focus_nodes`). When a subclass
  overrides the `create_validation_report(sg, conforms, results)` classmethod,
  `run()` passes it pySHACL-shaped `(description, result_node, triples)`
  tuples and returns the override's report graph and text; `conforms` is the
  validation outcome, as in pySHACL. Each description is the native engine's
  rendering of that result. Copied objects (`sh:sourceShape`, `sh:focusNode`,
  `sh:value`, `sh:resultPath`, `sh:sourceConstraint`,
  `sh:sourceConstraintComponent`) arrive as `(source_graph, node)` pairs whose
  source is the native report graph, which holds the copied descriptions.
  Without an override the native report is returned directly; it equals the
  default builder's output over the same tuples.
- Validation and rules use what inference says about literals, for example that
  the value `"x"` of a property is an instance of the class in its `rdfs:range`.
  That holds for every kind of data: text, files, graphs of RDFLib or
  rdflib-turbo and pyoxigraph stores. It also holds for a graph of RDFLib that owlrl has
  inferred before, which has literals as subjects. If a shape calls JavaScript or a
  function in Python, such a graph is an error: validate the graph as it was before, with
  `inference=`.
- Inference and rules add no statement with a literal as subject to a graph that you can
  read afterwards. pySHACL does, with `inplace=True` and in the result of `shacl_rules`.
- A function in Python gets a dataset as one graph with the statements of all its
  graphs, without their names. Queries and patterns without a graph are as in pySHACL.
  Asking for one graph is a `ReportableRuntimeError`, also if that graph is empty or
  missing: `FROM`, `FROM NAMED` and `GRAPH` in a query, `graph()`, `get_context()`,
  `default_graph`, `graphs()`, `contexts()`, `remove_graph()`, `remove_context()`, and
  `quads()` with a graph. So is an update that names a graph, such as `INSERT DATA {
  GRAPH … }`, `WITH`, `CLEAR NAMED` or `CLEAR GRAPH`. In pySHACL these work. A dataset
  is also each file or text, as in pySHACL. If only the default graph has statements,
  and there is no inference or `ont_graph`, you can ask for it by its own name, except
  with `GRAPH`. To read one graph, use your own dataset in the function. It does not
  have what inference and rules added. What goes around the data graph gets no error,
  and can give a wrong answer: `Graph(data.store, name)`, `data.store.contexts()`,
  RDFLib's `evalQuery(data.impl, …)`, `query(…)` and `update(…)` of `data.impl` with
  `use_store_provided=False`, and a pickled copy of `data.impl`.
- An update of such a function without the name of a graph is for all graphs, as in
  pySHACL: `INSERT`, `DELETE WHERE`, `DELETE DATA`, `CLEAR DEFAULT`, `CLEAR ALL` and
  `DROP ALL`. Two are for the default graph only: `DELETE { … } WHERE { … }`, also with
  `INSERT`, and `DROP DEFAULT`. They work if no other graph has statements, and there is
  no inference or `ont_graph`. Otherwise they are the same `ReportableRuntimeError`, and
  no part of the update runs. pySHACL leaves everything at `DROP DEFAULT`, and stops at
  `INSERT DATA` in a dataset. Turbo does what SPARQL says.
- pySHACL copies the graphs of a `ConjunctiveGraph` into one graph without names, so a
  function gets all statements whatever name it asks for. It does so in Turbo too. With
  `inplace=True` pySHACL makes no copy: `FROM`, `GRAPH` and `quads()` with a graph are
  then a `ReportableRuntimeError` in Turbo or an error of RDFLib, as are `graphs()` and
  `contexts()` if there are named graphs, and always `remove_graph()` and
  `remove_context()`. Updates follow the rule above. After `DELETE { … } WHERE { … }`
  with `data.update()`, pySHACL can leave the statements in such a graph; Turbo deletes
  them.
- For one graph, `data.update()` does what SPARQL says: `INSERT` and `DELETE` with `WHERE`,
  `INSERT DATA` and `DROP DEFAULT`. In pySHACL `data` is then a dataset with an empty default
  graph. The first two and `DROP DEFAULT` silently change nothing there, and `INSERT DATA` is
  a `ValueError`. An update that names a graph does the same as in pySHACL.
- What a function in Python adds to its data is also in your own data after
  `inplace=True`, and in the result of `shacl_rules()`, as in pySHACL. It gets there when
  validation or the rules have ended. Functions that run later in the same call get it too.
- Rules, targets and constraints that run after a rule see what the functions in it added, as
  in pySHACL. Three things are missed:
  - The rest of the same rule misses what a function in it changed, for example if a condition
    calls the function and `sh:object` reads the statement.
  - What runs later misses what a function removed, if that was in your data or a rule made it.
  - Constraints miss what a function changed that another constraint calls. This has no fixed
    result in pySHACL either, because it validates shapes in an arbitrary order.

  Which rule runs after which: all rules of a shape run before those of a shape with a higher
  `sh:order`, and the `sh:order` of a rule counts only among the rules of its own shape. If shapes
  have the same `sh:order` or none, or rules of one shape do, don't rely on any order between them.
  pySHACL and Turbo can choose different ones, and then the result can differ without a warning.

  In these cases data can conform where pySHACL reports a violation. So if something can read
  such a statement after the change, you get an `UnseenStatementWarning` with the number of these
  statements, also if the result turns out to be the same. To avoid it, change the data before you
  call `validate()` or `shacl_rules()`.
- pySHACL can call a function in Python more often than Turbo with `iterate_rules=True`, and it
  tests the conditions of a rule for all nodes before it makes the first statement; Turbo does
  one node after the other. So if what a function does depends on earlier calls, such as one that
  adds a statement and removes it the next time, the result can differ without a warning.
- What such a function removes is removed there too, as in pySHACL, but only if no rule can
  run in the call. If the shapes have rules, the statement stays, whether it was in your data
  before, a rule made it, or both. A later rule can make it again, and Turbo doesn't know
  yet in which order that happened. If the last thing that functions did with a statement was
  to remove it, and it is still in the result, you get a `RemovedStatementWarning` with the
  number of these statements. The result may differ from that of pySHACL then. It is the same
  if a rule made the statement after the removal. As with each warning of Python, you can turn
  it into an error: `warnings.simplefilter("error", pyshacl_turbo.errors.ChangeByFunctionWarning)`
  does so for this one and for `UnseenStatementWarning`.
  With `inplace=True` the results of the rules are already in your data when it comes.
  If a function removes a statement from a named graph and adds it again, it is in the default
  graph afterwards, and if a rule can run also still in the named graph, without a warning. In
  pySHACL it is only in the default graph then.
- Rules, targets and constraints that run after a function in Python still see what it removed.
  A later function doesn't, as in pySHACL. It also misses that a rule made the statement again in
  between. If a rule can have done so, you get the `RemovedStatementWarning` too. What only
  functions had added is gone for all that runs later, once the rule has ended.
- After an error in validation or the rules, your data is as it was, with one exception, as
  in pySHACL: with `ont_graph` and `inplace=True`, the statements of the ontology can be in it
  already. Without `inplace=True` your data never changes. If a graph of rdflib-turbo has a
  formula of N3, what a function removes is still in your graph afterwards, without a warning.
- An `INSERT` of a function in Python adds to the default graph that you have chosen for
  your dataset, so that you find the facts there. In pySHACL they go to the graph
  `urn:x-rdflib:default`. `addN()` with the whole dataset as the graph adds to your
  default graph too, and in pySHACL to a graph with a random name.
- RDFLib has no terms for a triple term (`<<( ... )>>`) and a literal with a base direction
  (`"x"@en--ltr`), both new in RDF 1.2, and pySHACL cannot read such data. Turbo can use it in
  a graph or dataset of rdflib-turbo, in a list of these, also together with graphs of RDFLib,
  and in a pyoxigraph store. It is a `ReportableRuntimeError` as soon as a graph of RDFLib is
  needed: if the data is text, if a result of the report has such a term, and at the moment
  that code in Python or JavaScript really gets the data. That is a function, target,
  constraint or rule. A function that is only registered, that only a deactivated shape calls,
  or whose shape has no focus nodes, is no reason for the error, and neither is an
  `sh:SPARQLFunction`, which Turbo runs itself. With inference, a shape without focus nodes
  that calls a function does give the error, because that is known only afterwards. If a query
  calls a function in JavaScript, the error is a `RuntimeError` without the reason.
  `shacl_rules()` on a pyoxigraph store gives the error too, unless there is inference.
  Two cases have an error of another class. If a result of the report has such a term, it is an
  `UnrepresentableTermError` with inference, or if the shapes have no JavaScript and no
  registered function. If an ontology has such a term, there is inference and a shape calls a
  function in Python or JavaScript, it is RDFLib's `ParserError: Invalid line`.
- A function in Python that counts blank nodes can get another number if the ontology has
  lists, such as in `owl:unionOf ( ex:A ex:B )`, and inference is on. pySHACL adds the
  blank nodes of these lists twice, Turbo once.
- JavaScript, and functions, target types and constraint components in Python, get the
  data as a graph of RDFLib. That graph has no place for what inference says about
  literals. When a shape calls one of these, inference is on, and the data or its
  ontology has literals, the call can end in three ways. An answer that can be wrong
  because of this always comes with a warning.

  | Outcome | When |
  | --- | --- |
  | An error, `NotImplementedError` | Inference makes a literal the subject of a property, for example by `owl:inverseOf`. |
  | An error, `NotImplementedError` | Inference gives a literal a class that isn't plain from the literal itself, such as `"x"` an `ex:Val` by `rdfs:range`, and a shape, target, rule or query could match that, or the JavaScript or Python code read the whole graph. |
  | An error, `NotImplementedError` | Inference gives literals classes that all of them have, their own datatype or a wider one, or `owl:sameAs` themselves, and a shape, target, rule or query could match that. Examples are `sh:targetClass rdfs:Resource`, a path that follows `rdf:type` from a literal, `sh:closed` on a literal, and a query with `?value a ?type` or `?s ?p ?o`. A query that can't be judged beforehand counts too: one with `SERVICE`, `FROM` or `DESCRIBE`, one that calls a function registered in RDFLib with `raw=True`, any query while RDFLib's `CUSTOM_EVALS` has an entry, and one with a part that Turbo doesn't know, because a part that is passed over could give a wrong answer. A query that a function runs itself is judged with its own `initNs` and `base`, or with the prefixes of the data. |
  | An error, `NotImplementedError` | No shape can match it, but the JavaScript or Python code asked for the types of literals while it ran. There is no report then, and with `inplace=True` the data stays unchanged. |
  | The answer with a warning | The JavaScript or Python code read the whole data graph, for example with `len(graph)` or a loop over all triples. The answer can be wrong if it counts or lists all statements. |
  | The answer | In all other cases, for example when a function only uses its arguments. `sh:class` never counts a literal as an instance, so it is no reason for an error. |

  Functions declared in SPARQL, JavaScript or functions that no running shape uses,
  deactivated shapes, and JavaScript that isn't run (without `js=True` or without
  pyduktape2) don't count as calls. The error also comes if a shape that calls
  something turns out to have no focus nodes, because that is known only after
  inference. `CompiledShapes.validate` and `CompiledShapes.shacl_rules` on a graph of
  rdflib-turbo, and a store of rdflib-turbo that isn't a graph, give the error whatever
  the data says. To go on, take the JavaScript and the registered functions out of the
  shapes graph, leave out `js=True`, and validate the shapes that need them separately
  and without inference. That second validation misses violations that depend on
  inferred facts.
- With `inplace=True` and inference, a call to a function in Python gives a warning.
  pySHACL adds the inferred facts to the caller's graph before validation, Turbo only
  afterwards. A function that reads the caller's graph itself, instead of the graph
  that it gets as an argument, doesn't see them. Without `inplace=True` the caller's
  graph has no inferred facts in pySHACL either. A function that reads `target_graph`
  of its `Validator` while it runs doesn't see the inferred facts either; that gives a
  warning too.
- An open file or stream is read once, from its start, however often a call needs it:
  for the shapes, the data, the ontology and the check of the shapes with `meta_shacl`.
  The same holds for the name of a pipe, such as `/dev/stdin`.
  pySHACL starts at the beginning of a file too. It never returns if it has to read a
  pipe twice, or if the input is empty.
- The two statements that `ShapesGraph` adds to its graph, `owl:Class rdfs:subClassOf
  rdfs:Class` and `owl:DatatypeProperty rdfs:subClassOf rdf:Property`, are never data.
  When data and shapes are in one input, they are left out.
- When a call with `inplace=True` stops with an error, for example because a rule
  can't be loaded, the caller's data stays unchanged. pySHACL has by then already
  added the ontology or inferred facts to it. Turbo keeps its own behaviour: an
  error must not leave data half changed.
- Native inference deliberately gives you no triples with literal subjects, which
  aren't standard RDF. Reference-generated ones are not written to text, graphs or
  pyoxigraph stores; supporting them there is not a remaining feature goal. See the [inference contract](adr/0021-standard-rdf-inference-output.md).
  Differences involving valid RDF remain compatibility work.
  Native keys require a common value for every key property; the pinned reference
  reasoner omits the last property from its comparison. Turbo does not reproduce
  that incorrect identity inference. Empty key lists are inactive in both.
  Benchmarks compare ordinary RDF and generalized triples separately, retaining
  the raw full-output comparison rather than claiming identical reference output.
  The current RDFS and OWL-RL cases match on all ordinary RDF triples. The
  reference additionally produces 901 and 902 literal-subject triples respectively
  on the 1,000-node cases. Those full-output differences record the intentional
  boundary; the ordinary RDF comparisons pass for those measured cases.
- Core and SPARQL patterns support Python constructs, but exhaustive parser/error
  parity and Unicode database alignment remain unproven. The native backtracking
  limit raises a hard error;
  Python 3.14 regex changes need a version-aware contract. Exhaustive XSD
  lexical-space and SHACL-AF expression coverage remain unproven.
  SPARQL REPLACE deliberately retains RDFLib 7.6.0's flag-as-count behavior;
  correcting that behavior requires a separate reference-version decision.
- Multiple custom parameter values produce all combinations; pySHACL chooses an
  arbitrary single value. Referenced cyclic blank-node descriptions are retained
  in report graphs rather than truncated at a fixed depth.
- `use_shapes` limits a shapes graph as pySHACL does: the listed shapes and the
  blank-node shapes they contain are loaded, a reference to any other named shape
  is skipped, and shapes left out cannot fail to load. pySHACL fails on some
  selections that Turbo validates: a selected shape whose rule has an unselected
  or blank-node `sh:condition`, one with `sh:filterShape`, and more than ten
  levels of nested blank-node shapes.
- SPARQL constraint components give different results where pySHACL 0.40.2 departs
  from [SHACL section 6.3](https://www.w3.org/TR/shacl/#constraint-components-validation).
  Turbo follows the specification in each case; whether to reproduce pySHACL's
  results instead is undecided.
  - pySHACL binds `?value` before it runs a SELECT validator. The specification
    binds `value` only for ASK validators, so a `sh:nodeValidator` that selects
    `?value` finds violations in Turbo and none in pySHACL.
  - pySHACL leaves `$value` unbound in an ASK validator when the value node is
    `0`, `0.0`, `false` or an empty string, and can then report a valid value.
  - pySHACL runs a `sh:propertyValidator` once per value node, which repeats its
    results, and never runs it for a focus node without values.
  - pySHACL adds the messages of a constraint's earlier results to its later ones,
    does not fill in selected variables other than `?this`, `?value` and `?path`,
    and rejects `AS ?value` in a SELECT validator.
  - pySHACL ignores a component whose type is an indirect subclass of
    `sh:ConstraintComponent`.
- Remote SPARQL endpoint inputs are not implemented. The native engine currently
  evaluates constraints against a local dataset or a snapshot of a local Store;
  it has no backend for querying a live endpoint. An endpoint URL passed with
  `sparql_mode=True` raises `NotImplementedError`. HTTP URLs for downloadable
  RDF documents and SPARQL constraints over local data are supported, but neither
  provides remote endpoint validation. Matching pySHACL's remote mode requires
  querying targets and values at the endpoint, preserving its graph scope,
  authentication, errors and read-only restrictions. This is an implementation
  gap in the complete replacement target, not a limitation of Rust or a permanent
  exclusion. The pySHACL HTTP server (`pyshacl --server`, `pyshacl.sh_http`) is
  pySHACL's own service, ported, validating with Turbo; it needs
  `pyshacl-turbo[http]`. Its request's `ontology_graph` is ignored, as in pySHACL.

All five published platform wheels, including Windows, pass installation and
public API/CLI smoke checks. See [release evidence](releasing.md#initial-publication-evidence--2026-10-11).
These checks do not establish full platform-specific compatibility.

Performance is workload-specific. The matrix includes input transfer, report
construction, shape reuse, reasoning and both RDFLib and Store baselines. Full
validation report parity gates every timed path. Inference speedups are
provisional wherever complete inferred graphs differ. Raw samples and source
hashes identify the exact measured checkpoint.
The [current performance report](../benchmarks/current.md) also compares
the ordinary RDF portion separately, while retaining the full-output difference
when generalized triples differ. That difference is intentional under ADR 0021;
ordinary RDF agreement never implies identical generalized reference output.
The matrix predates ADR 0012's recursion and undefined-function changes; source
hashes identify its measured checkpoint.
A [new Core-only matrix](../benchmarks/pattern-core.md) measures the ADR 0013
pattern changes and retains complete report parity as a timing prerequisite.
The [SPARQL pattern matrix](../benchmarks/sparql-patterns.md) measures ADR 0015's
REGEX/REPLACE path, with equivalent typed-string inputs across RDFLib and Store
adapters. It also requires full report parity and records concurrent build load.
