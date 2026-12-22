# Benchmarking the three companion turbo projects

One shared suite measures RDFLib versus rdflib-turbo, OWL-RL versus owlrl-turbo,
pySHACL versus pyshacl-turbo, and the complete parse → infer → convert → validate
pipeline. The other two repositories link here instead of maintaining copies of
the workload definitions. See [ADR 0031](../docs/adr/0031-companion-benchmarks.md).

Run serially on Linux or macOS, with Python 3.13 and uv available:

```sh
make benchmark-companions
```

This creates `benchmarks/.venv`, installs only published binary wheels from the
hash-pinned [uv lockfile](uv.lock), and writes
local `benchmarks/companions-current.json` and `.md` outputs. It does not use
editable sibling checkouts. The current baseline pins rdflib-turbo 0.2.11,
owlrl-turbo 0.2.2 and pyshacl-turbo 0.10.31, alongside RDFLib 7.6.0, OWL-RL 7.6.2
and pySHACL 0.40.1. The checked-in [report](companions-stable-run.md) and its
[compressed raw JSON](companions-stable-run.json.gz) are its evidence. Dependabot
may update supporting utilities; change the product requirements and the recorded
baseline together, from a real run.

The [first baseline report](companions-baseline-run.md) and its
[compressed raw JSON](companions-baseline-run.json.gz) are kept unchanged as history.
They measured rdflib-turbo/owlrl-turbo 0.1.0a2 and pyshacl-turbo 0.2.4. Those alpha
releases are deleted from PyPI, so that run can no longer be reproduced.
Do not mix local build
measurements into this published-artifact baseline.

For a fresh comparison on an isolated runner, use the manual
`published-comparison.yml` workflow. Select three versions that are already
published and whose normal dependency constraints resolve together. The command
prompts for those exact versions:

```sh
gh workflow run published-comparison.yml
```

The job uses the existing versioned companion driver with Python 3.15.2,
RDFLib 7.6.0, OWL-RL 7.6.2 and pySHACL 0.40.2. It measures 100-, 1,000- and
10,000-record RDFS and OWL-RL pipelines, plus the existing closed literal-fanout
cases. Seven retained timing samples and three independent cold RSS samples use
registry wheels with source builds disabled. The Turbo arm retains one native
dataset across loading, inference and validation. Worker failures remain hard
errors, and full-output ratios still require stable, completely equal outputs.
The JSON report retains elapsed and process CPU samples for the same operation,
including CPU used by native threads. Preparation, observation encoding and
call-local capture cleanup stay outside both timers; cold RSS workers are separate.

The artifact retains the exact selected matrix, runner hardware, raw observations,
package/native/harness identities and resolved uv lockfiles, including partial
evidence if a gate fails. This workflow has read-only permissions and no publisher.
It does not modify the historical release matrices or run candidate-wheel builds.

For a smaller run after setup:

```sh
uv run --project benchmarks --locked --no-sync python -I benchmarks/companions.py \
    --nodes 100 --repeats 2 --memory-repeats 1 --output /tmp/companions.json
```

Use `--operations select owlrl pipeline_owlrl` to select phases. Sizes, repetition
counts and worker timeouts must be positive. Missing dependencies, worker crashes,
timeouts and failed conversion/mutation checks raise hard errors; partial evidence
is written to the requested output. There is no alternate backend or retry path.

The deterministic employee fixture has subclass and symmetric-property axioms,
cyclic relationships, integer scores and string names, with 10% missing names.
Sizes 100 and 1,000 contain 392 and 3,902 input statements. The named-graph variant
keeps schema statements in the default graph and records in a named graph.
Queries cover joins, filters, complete SELECT materialization, ASK, CONSTRUCT and
named-graph selection. Parsing covers Turtle and N-Quads; serialization covers
N-Triples and N-Quads. Inference covers RDFS and OWL-RL. Conversion measures both
directions and a round trip, with no invented reference speedup.

Each timing worker performs one warmup, then retains five measured samples.
Mutable inputs are rebuilt outside every timed call. Parsing, serialization,
query result materialization and public report construction are inside their
respective timers. Inference includes the default copy operation for both engines.
The pipeline starts from the same in-memory Turtle text, includes parsing,
in-place inference, the current native-to-RDFLib handoff and validation, and
returns the complete report. Shape parsing is outside that timer. Independent
phase measurements must not be summed into an estimate of end-to-end time.

Each memory sample uses another fresh process, with no warmup and one operation.
`ru_maxrss` is captured immediately afterward, before result comparison. The
reported peak includes interpreter, backend imports, fixture preparation and the
retained result. It is **whole-process peak RSS**, not allocated bytes or an
operation-only delta. Setup high-water marks are retained and never subtracted:
subtracting two peaks does not measure operation memory. Three independent memory
samples are retained by default. RSS units are converted from bytes on macOS and
KiB on Linux. Windows is explicitly unsupported by this memory harness.

Workers use the existing macOS `posix_spawn` launcher and bounded timeouts. They
run serially, with reproducibly shuffled backend order. Timings exclude process
startup, fixture construction, file I/O and observation encoding. Package versions,
native binary hashes, harness/lockfile hashes, platform and raw samples are
recorded. These synthetic cases are a baseline, not a confidence interval or a
prediction of production capacity.

Correctness comparisons retain exact RDF terms, complete graph structure,
dataset scope, blank-node sharing, duplicate query rows, unbound variables,
conformance, complete report graphs and report text. Only generated blank-node
labels and unordered RDF/SELECT iteration are canonicalized. Literal normalization
is disabled explicitly for RDFLib parsing. Generalized reference statements are
retained separately from ordinary RDF, following ADR 0021.

The report distinguishes full equality, ordinary-RDF equality with generalized
differences, report-graph equality with text differences, and unstable output.
Raw observations are retained for each timing and memory call. Full-output speedup
ratios require stable, completely equal observations; a matching report graph
alone never earns a ratio. A completed measurement is not a compatibility pass.
CI checks benchmark correctness without performance thresholds.

[The checked-in baseline](companions-baseline.json) records fingerprints of each
backend's RDF observations, including existing report-message differences; the
compressed raw evidence retains the original observations. The baseline checker
requires the complete operation inventory for each selected size, checks every
warm and cold observation, and prevents previously equal rows losing equality.
Report text is still retained in the raw evidence and gates full-output speedups;
its ordering is not used to classify RDF regressions. Any changed RDF baseline,
including an intentional correction, requires review and an explicit baseline
update. Merely completing a run does not pass this correctness gate.

## Literal fanout in version comparisons

Version comparisons also submit the closed `literal-reflexivity` and
`literal-type` profiles through these same workers, at widths32,128,512,1000.
The latter adds one common range class. Inputs use unique literal words, so the
width of a shared generalized membership prefix cannot hide behind repeated
integer scores. These rows time only the public in-place OWL-RL invocation
through a call-local owner. Stream/warning capture starts at the end of setup;
observation first restores it, then encodes the actual return and effects. The
worker also closes capture in a finally block across RSS reads, clock calls,
invocation and observation failures. Parsing, export and all RDF, cache, namespace,
return and decimal observation encoding remain outside the timer. Existing employee,
copy-by-default inference and full-pipeline cases retain their own boundaries.

The new bounded observations retain complete RDF/generalized facts, literal
cache metadata, public output/warnings, decimal state, raw namespace sequences,
binding maps, input preservation and actual return/container distinctions.
Different namespace sequence or public return state remains a difference even
when graph structure agrees. Native Dataset and reference Graph routes are
labeled separately; their physical containers are not asserted equivalent.
The raw full-API comparison and pipeline gate remain unchanged. A separately
named `logical_inplace_owlrl` column validates each route's Graph/None or native
Dataset/same-source contract, then excludes only `state.container` and the three
return fields from cross-route comparison. Every other field stays strict,
including raw namespace sequence and binding map, complete initial/output facts
and caches, public streams/warnings and decimal flags/traps. Duplicate or malformed
namespace maps fail. Every warm and cold raw observation must be stable before
this scoped ratio is allowed. This is logical transition equality, not full API
or physical container interchangeability; namespace order differences still deny
both ratios.

Unsupported observations and output bounds fail rather than truncate. Historical
`rdflib-v1` fingerprints keep their format. Timings remain informational; the native
indexed-work regression is the deterministic check against fanout scans.

## Current baseline findings

With the stable releases, every paired phase is fully equal to its reference at
both sizes. RDFS and OWL-RL now include the generalized statements that the first
baseline lacked, and validation text matches. The two complete pipelines remain
`different` only in the report: this harness copies the native closure into a new
RDFLib graph without its prefixes, so messages name focus nodes by full IRI
(`<urn:example:p0>`) where the reference writes `ex:p0`. Their closures are equal.

## First baseline findings

The historical correctness catalogue explicitly selects `--observation-encoder
rdflib-v1`, as its Make target and CI do. This retains the original fingerprint
format, so both baselines can be compared. Versioned release comparisons use the scalable
`unique-anchors-v1` encoder instead; its complete-graph digests identify their
method. Encoder selection happens before execution, and unknown versions fail.

The [original macOS run](companions-baseline-run.md) contains five warm timing
samples and three cold RSS samples per backend for each of 32 cases. At 1,000
records, native Turtle parsing was 9.26× faster, SELECT 9.94× faster and CONSTRUCT
1.13× faster on these fixtures, with full observed equality. The tiny ASK case
primarily measures query-planning and Python boundary overhead.

The native-to-RDFLib handoff cost 26.6 ms for 3,902 input statements; a round trip
cost 36.8 ms. The complete OWL-RL pipeline peaked at 116.4 MiB for Turbo versus
56.1 MiB for the reference. Native inference itself also used more peak RSS on
this fixture. These whole-process figures do not isolate Rust allocations or
attribute the entire pipeline peak to conversion.

RDFS and OWL-RL closures matched on ordinary RDF at both sizes. The reference
also emitted generalized statements; therefore inference rows carry no full-output
speedup ratio. Validation-only report graphs matched, but pyshacl-turbo 0.2.4
formats anonymous source-shape literals differently in report text.

The complete pipeline exposed a separate namespace boundary: native parsing does
not currently extract prefix bindings. After conversion, Turbo reports use
`<urn:example:p0>` where the reference uses `ex:p0`, changing message literals in
the report graph as well as report text. A diagnostic binding only `ex` on the
converted graph made the complete report graphs isomorphic, confirming the cause;
that binding is not added to the measured pipeline. Ordinary inferred closures
already agree. Preserve these observations rather than treating the pipelines
as equivalent or publishing a ratio based only on conformance.

The next implementation work should address namespace/report fidelity and
measure the memory/copy costs at the shared-dataset boundary. The benchmark does
not yet establish which internal allocation dominates that peak.

Closed fanout jobs also record explicit `literal-inplace-owlrl-v1` observer
availability against actual resolved versions, lock and installed payload hashes.
The known a2/a2/0.2.4 stack is marked not measured before invocation only after
confirming its public Dataset namespace API is actually absent. No current matrix
selects that stack: its alphas are deleted from PyPI. No namespace observation is invented. Other
versions are not excluded by version number: a strict public-route preflight
must succeed, followed by the real worker's complete schema, return-state and
raw warm/cold stability checks before any comparison. Unknown contracts and
API/observation failures are hard errors, not post-error exclusions. Candidate
artifacts retain their candidate labels. The existing cross-package engine gate
runs first, and configured version pins are unchanged.

## Matched public Graph pipelines

The separately named Graph benchmark uses the same public operation sequence in
both arms: construct and parse a Graph, call
`DeductiveClosure(OWLRL_Semantics).expand(graph, destination=graph)` (returning
`None`), then call public validation with `inplace=True, inference="none"`.
The native arm keeps the same DATA owner through all three products. Its
implementation-qualified factory and owner diagnostics remain in the proofs;
this operation comparison does not equate Python implementation type names or
claim complete API replacement parity.

Use native uv **0.13.5** and CPython **3.13.16** on Linux or macOS:

```sh
uv run --no-project --python 3.13.16 python -I -B benchmarks/matched_graph_driver.py \
    --cohort benchmarks/matched-graph-releases.json \
    --output benchmark-artifacts/matched-graph
```

The cohort file keeps two distinct native roles. `baseline` pins the released
rdflib-turbo **0.2.17**, owlrl-turbo **0.2.5** and pyshacl-turbo **0.10.34**
trio, the oldest one still on PyPI. Reports from before 2026-12-21 used 0.2.0a23,
0.2.0a1 and 0.7.1 here, and reports from before 2026-12-22 used 0.2.1, 0.2.1 and
0.10.27; those releases are deleted from PyPI. `latest-compatible-released` jointly resolves the three published products
with prereleases allowed, respecting their actual dependency constraints. It
records the versions selected by native uv rather than assuming the newest
provider is compatible with an older facade. The reference pins RDFLib7.6.0,
OWL-RL7.6.2 and pySHACL0.40.1. Both roles retain their own lock and installed
identity. Execution is reused only if **every resolved original wheel**, including
transitive dependencies, is identical. No local runtime imports, source builds or
source-derived benchmark wheels are accepted by this selector.

For an exact replay, retain the cohort document and provide the archived locks:

```sh
uv run --no-project --python 3.13.16 python -I -B benchmarks/matched_graph_driver.py \
    --cohort benchmarks/matched-graph-releases.json --roles baseline \
    --lock-input reference=benchmark-artifacts/matched-graph/locks/reference/uv.lock \
    --lock-input baseline=benchmark-artifacts/matched-graph/locks/baseline/uv.lock \
    --output benchmark-artifacts/matched-graph-replay
```

Each case first compares complete facts, physical scopes, generalized terms,
literal cache/assessment metadata, report graph/text, raw namespaces, effects,
warnings and flags. `NORMALIZE_LITERALS=False` is a separate strict diagnostic:
its observed Original validation module-flag side effect differs and earns no
ratio. Only the separately declared `True` scenario may be sampled, after its
complete correctness gates pass. Use `--correctness-only` for this first phase or
`--widths 1000` to select the two largest cases.

Samples run in fresh serial children with one warmup and at least five retained
samples per arm. Arm order alternates each repetition. Imports, fixture text,
SHAPES and capture setup stay outside the interval; Graph construction/parse,
class closure construction/expansion and public validation are inside. No
facts/cache/report scans run between those operations. Absolute process peak RSS
is read immediately afterward, before observation encoding. It includes imports
and setup; setup peaks are never subtracted and peaks are never summed. Raw
per-stage wall/process-CPU clocks, total clocks, setup/startup diagnostics, host,
versions and every complete observation are retained as lossless gzip proofs.
Each timed result must match its correctness authority. Errors, unstable results
or differing outputs cannot earn time or RSS ratios. This is a bounded synthetic
workload measurement, not a universal speed or memory claim.

`summary.json` and `summary.md` are the small report; `proofs/`, `locks/` and
`originals/` retain complete outputs and exact registry artifacts. The existing
shared benchmark workflow uploads these as `matched-graph-reports-*`, separately
from its unchanged twelve pipeline/Dataset cases and their comparators. CI runs
both frozen and latest-compatible roles without performance thresholds. The
older Dataset route differences and null ratios remain intact.
