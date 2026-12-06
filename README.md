# pyshacl-turbo

[![PyPI version](https://img.shields.io/pypi/v/pyshacl-turbo?style=flat)](https://pypi.org/project/pyshacl-turbo/)
[![PyPI downloads](https://img.shields.io/pypi/dm/pyshacl-turbo?style=flat)](https://pypi.org/project/pyshacl-turbo/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white&style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/pyproject.toml)
[![Rust](https://img.shields.io/badge/Rust-1.99.1%2B-DEA584?logo=rust&logoColor=black&style=flat)](https://github.com/legra-ai/rdflib-turbo/blob/main/rust-toolchain.toml)
[![License: MIT OR Apache-2.0](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue?style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-MIT)
[![pySHACL non-JS suite: 100% (403/403)](https://img.shields.io/badge/pySHACL%20non--JS%20suite-100%25-brightgreen?style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md#measurements)
[![Tests and wheels](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/ci.yml?branch=main&label=Tests%20and%20wheels&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/ci.yml)
[![Compatibility](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/compatibility.yml?branch=main&label=Compatibility&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/compatibility.yml)
[![Regex](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/regex.yml?branch=main&label=Regex&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/regex.yml)
[![Python line coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Fpython-lines.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/)
[![Python branch coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Fpython-branches.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/)
[![Rust line coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-lines.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/)
[![Rust region coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-regions.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/)
[![Rust function coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-functions.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/)

## Performance

### Load, infer and validate

**7.1×–29.9× faster across these six synthetic workloads**, using the published packages below.

Each run loads RDF, infers additional facts using RDFS or OWL-RL rules, then
checks the result against SHACL shapes. The turbo packages reuse the same
in-memory dataset across all three steps.

| Workflow | Python (s) | Turbo (s) | Speedup | Python peak (MiB) | Turbo peak (MiB) | Python CPU (s) | Turbo CPU (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| RDFS · 100 nodes | 0.058 | 0.008 | **7.3×** | 61.46 | 83.34 | 0.058 | 0.008 |
| OWL-RL · 100 nodes | 0.136 | 0.017 | **7.8×** | 61.64 | 84.57 | 0.136 | 0.017 |
| RDFS · 1,000 nodes | 0.592 | 0.051 | **11.5×** | 66.97 | 86.92 | 0.592 | 0.051 |
| OWL-RL · 1,000 nodes | 0.929 | 0.105 | **8.9×** | 68.11 | 88.19 | 0.929 | 0.105 |
| RDFS · 10,000 nodes | 16.383 | 0.547 | **29.9×** | 133.12 | 127.53 | 16.377 | 0.547 |
| OWL-RL · 10,000 nodes | 9.228 | 1.302 | **7.1×** | 142.30 | 119.67 | 9.226 | 1.302 |

Closures, including generalized RDF facts, report graphs and report text matched
for all six cases. Turbo uses **more peak memory on small inputs** (100 and
1,000 nodes). At 10,000 nodes it uses **4.2% less for RDFS** and **15.9% less for
OWL-RL**. These finite fixtures do not establish universal speedups or full API parity.

Measured **4 December 2026**, Ubuntu 24.04 x86-64 / Intel Xeon 6975P-C (4 vCPUs),
CPython **3.15.2**, uv **0.13.7**. Originals: **RDFLib 7.6.0 / OWL-RL 7.6.2 /
pySHACL 0.40.2**. Turbo: **rdflib-turbo 0.2.0a55 / owlrl-turbo 0.2.0a2 /
pyshacl-turbo 0.10.15**. Both arms install registry wheels in isolated uv projects.

Times are medians of seven retained calls after one warmup in a fresh worker per
case and arm. They include data parsing, inference and public validation/report
construction; imports and shapes parsing are outside timing. CPU time covers all
process threads. Peak RSS is the median of three separate cold processes, including
imports and retained results, captured before correctness encoding.

Eight supplementary literal-inference API cases report differences in return
values, containers or contexts; they have **no full-output speedup claim**.
See [all samples and comparisons](https://github.com/legra-ai/rdflib-turbo/blob/main/docs/benchmarks/published-trio-2026-12-04.json),
[the original compressed artifact, including complete outputs and locks](https://github.com/legra-ai/rdflib-turbo/raw/refs/heads/main/docs/parity-evidence/published-trio-2026-12-04.zip),
[the measured run](https://github.com/legra-ai/pyshacl-turbo/actions/runs/47277294327)
and [the exact harness](https://github.com/legra-ai/pyshacl-turbo/blob/32fe86ac5d83350e9a394d49cf1ee4ed3fe545d9/benchmarks/companions.py).


### Matched public Graph pipeline

**Parse → OWL-RL → SHACL: about 11× in this measured synthetic run.**
Both arms use public Graph APIs, expand into the same source Graph and validate
in place. The Turbo trio keeps one RDF dataset in memory throughout; a separate
[non-timed ownership regression](https://github.com/legra-ai/pyshacl-turbo/blob/main/tests/test_matched_graph_sampling.py)
checks the actual shared route without adding spies to timed children.

| 1,000-literal case | Python trio (ms) | Turbo trio (ms) | Time ratio | Python peak (MiB) | Turbo peak (MiB) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Literal reflexivity | 285.2 | 25.5 | 11.2× | 88.0 | 86.1 |
| Literal typing | 362.7 | 31.5 | 11.5× | 100.5 | 98.8 |

Measured **31 October 2026**, macOS 27.0.1 (arm64), CPython **3.13.16**, native uv **0.13.5**:
original registry wheels of **rdflib-turbo 0.2.0a23 / owlrl-turbo 0.2.0a1 /
pyshacl-turbo 0.7.1**, versus **RDFLib 7.6.0 / OWL-RL 7.6.2 / pySHACL 0.40.1**.
These are medians of five fresh children per arm after a separate warmup.
The total includes Graph construction/parsing, OWL-RL closure construction/expansion and public
validation/report construction; imports, fixture text and SHAPES preparation are
outside. Complete scoped/generalized facts, literal metadata, report/text,
namespace/effect/flag gates passed for `rdflib.NORMALIZE_LITERALS=True`.
The separate `NORMALIZE_LITERALS=False` check differs in a global-setting side
effect and has no performance ratio.

Peak RSS is absolute whole-process memory captured before correctness encoding;
it includes imports, setup and retained results. This single-host result is not
a universal speed or memory claim. See the portable
[numeric provenance](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/matched-graph-macos-2026-10-31.json)
and [method/locked replay](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/companions.md#matched-public-graph-pipelines).
From a pyshacl-turbo checkout, use a fresh output directory:

```sh
uv run --no-project --python 3.13.16 python -I -B benchmarks/matched_graph_driver.py \
    --cohort benchmarks/matched-graph-releases.json --roles baseline --widths 1000 \
    --repeats 5 --output benchmark-artifacts/matched-graph-readme
```

### Historical measurements and provenance

Compare **RDFLib + OWL-RL + pySHACL** with
[rdflib-turbo](https://github.com/legra-ai/rdflib-turbo),
[owlrl-turbo](https://github.com/legra-ai/owlrl-turbo) and
[pyshacl-turbo](https://github.com/legra-ai/pyshacl-turbo) used together.
The Turbo pipeline keeps **one native dataset** through parsing, in-place
inference and SHACL validation.

**End-to-end measurements for 1,000 synthetic nodes:**

| Platform | Inference | Python trio (ms) | Turbo trio (ms) | Python peak (MiB) | Turbo peak (MiB) |
| --- | --- | ---: | ---: | ---: | ---: |
| Linux x86-64 | RDFS | 522.5 | **47.6** | 47.15 | 68.66 |
| Linux x86-64 | OWL-RL | 801.3 | **56.4** | 48.69 | 69.29 |
| macOS ARM64 | RDFS | 702.8 | **80.7** | 55.38 | 59.94 |
| macOS ARM64 | OWL-RL | 1,028.5 | **72.5** | 55.91 | 60.42 |

**Turbo uses more memory in these runs: 8–46% higher whole-process peak RSS.**
Ordinary RDF inference closures and complete SHACL report graphs match.
Generalized RDF statements and report text differ, so these timings are
**not a full-output speedup claim** or a claim of complete drop-in parity.

Measured in CI on **21 October 2026**, using source-built wheels and Python 3.13:
`rdflib-turbo 0.2.0a7`, `owlrl-turbo 0.1.0a3`, `pyshacl-turbo 0.6.0` versus
`rdflib 7.6.0`, `owlrl 7.6.2`, `pyshacl 0.40.1`.
Times are medians of seven samples after warmup and include data parsing,
shape compilation, inference, validation and full report construction. Shapes
are parsed before timing. Memory is the median peak RSS of three fresh processes,
including the interpreter, imports and retained output. Shared CI hosts and small
synthetic cases do not establish universal speedups or large-dataset capacity.

See the complete [Linux measurements](https://github.com/legra-ai/pyshacl-turbo/blob/bc3082b44e680d8c8193407c2d1c826d80bc51d5/runs/39687798434-1/ubuntu-latest/releases.md),
[macOS measurements](https://github.com/legra-ai/pyshacl-turbo/blob/bc3082b44e680d8c8193407c2d1c826d80bc51d5/runs/39687798434-1/macos-latest/releases.md) and
[continuously recorded benchmark history](https://github.com/legra-ai/pyshacl-turbo/tree/benchmark-results)
for all samples, source identities, dependency locks and other dataset sizes.

## Overview

SHACL validation for Python, powered by Rust. The goal is a **complete drop-in
replacement for pySHACL**, with additional features and better performance.

Companion turbo projects are
[rdflib-turbo](https://github.com/legra-ai/rdflib-turbo), for native RDF datasets,
parsing and SPARQL, and [owlrl-turbo](https://github.com/legra-ai/owlrl-turbo), for
native RDFS/OWL-RL inference using that dataset runtime. Both begin with limited
alpha APIs. They currently connect to pyshacl-turbo through explicit RDFLib
conversion on the initial releases. The shared-dataset releases accept an
rdflib-turbo Dataset directly: parse with rdflib-turbo, infer with owlrl-turbo's
`inplace=True`, then call `validate(data, shacl_graph=...)` on that same object.
Ordinary validation borrows the native dataset; only the report becomes an RDFLib
graph. The runtime protocol and canonical engine-source fingerprint must match.
See [versioned pipeline benchmarks](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/releases.md).
The [inference memory report](https://github.com/legra-ai/pyshacl-turbo/blob/ff8e693488115e4a1920308b35e5927084b9a9d2/benchmarks/inference-memory.md) includes measured
before/after heap, process memory and runtime for the shared pipeline.

In our [benchmarks](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/drop-in.md), Turbo was **27–31× faster for SHACL
rules** and **123–126× faster for SPARQL pattern workloads** than pySHACL 0.40.1
with RDFLib inputs. These measurements include shape compilation, input
conversion and report construction, and require equivalent RDF validation
reports. **Some sparse workloads remain slower.** Results depend on the data,
shapes and input backend; the report includes all workloads, raw samples and
measurement conditions.

Shape compilation, Core validation, SPARQL constraints, targets, rules and
inference execute in Rust. Compile shapes once and reuse them across datasets;
pass RDFLib graphs or PyOxigraph Stores directly. There is no runtime dependency
on pySHACL or owlrl. Native execution releases the Python GIL.

## Compatibility

The adapted pySHACL 0.40.1 non-JS regression suite passes **403/403 cases (100%)**,
both with RDFLib graphs and with every turbo import alias on (native rdflib-turbo graphs).
The W3C SHACL 1.0 suite passes **120/120 with RDF document inputs** and **119/120 with
RDFLib Graph inputs**. See the [compatibility report](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md#measurements)
for test methodology, suite adaptations and individual results. Passing these
suites does not establish complete drop-in compatibility.

Per-suite counts for Turbo and the pinned plain pySHACL, generated from the
harness and the divergence ledger:

<!-- conformance:begin (generated by scripts/conformance_report.py) -->
| Suite | Cases | pyshacl-turbo | pySHACL | Ledger intentional / gap |
| --- | --- | --- | --- | --- |
| W3C SHACL 1.0 (Graph inputs) | 120 | 1 fail, 119 pass | 1 error, 1 fail, 118 pass | 2 / 0 |
| W3C SHACL 1.2 | 933 | 15 error, 51 fail, 670 not-run, 197 pass | 11 error, 69 fail, 670 not-run, 183 pass | 14 / 6 |
| pySHACL upstream (non-JS) | 403 | first-party: 2 passed; locally-corrected: 1 passed; vendored: 400 passed | locally-corrected: 1 passed; vendored: 2 failed, 400 passed | 2 / 0 |
| Direct API/CLI contract | 62 | 4 different, 56 equal, 1 reference_error, 1 reference_timeout (compared with pySHACL) | — | 5 / 1 |
| pySHACL commands (exit codes) | 28 | 4 different, 24 same (compared with pySHACL) | — | 4 / 0 |

W3C SHACL 1.2 by test type (not-run cases are counted, with a typed reason):

| Type | Cases | pyshacl-turbo | pySHACL |
| --- | --- | --- | --- |
| EVAL_NODE_EXPR | 276 | 276 not-run | 276 not-run |
| INFER | 41 | 41 not-run | 41 not-run |
| SRL_EVAL | 76 | 76 not-run | 76 not-run |
| SRL_NEGATIVE_STRATIFICATION | 10 | 10 not-run | 10 not-run |
| SRL_NEGATIVE_SYNTAX | 66 | 66 not-run | 66 not-run |
| SRL_NEGATIVE_WELL_FORMEDNESS | 19 | 19 not-run | 19 not-run |
| SRL_POSITIVE_STRATIFICATION | 11 | 11 not-run | 11 not-run |
| SRL_POSITIVE_SYNTAX | 146 | 146 not-run | 146 not-run |
| SRL_POSITIVE_WELL_FORMEDNESS | 14 | 14 not-run | 14 not-run |
| VALIDATE | 274 | 15 error, 51 fail, 11 not-run, 197 pass | 11 error, 69 fail, 11 not-run, 183 pass |

SHACL 1.2 relations to pySHACL: 14 beyond-pyshacl, 6 different-failure, 913 pyshacl-parity. Not-run reasons: 276 NODE_EXPRESSIONS, 11 RDF12_SYNTAX, 41 RULE_INFERENCE, 342 SPARQL_RL.
Upstream outcomes are split by origin: only vendored cases are upstream
passes; the issue-70 fixture is locally corrected and two cases run
first-party native equivalents. Every difference from pySHACL is listed in
[tests/divergences.toml](https://github.com/legra-ai/pyshacl-turbo/blob/main/tests/divergences.toml) ([ADR 0047](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0047-conformance-divergence-ledger.md)).
<!-- conformance:end -->

Current releases use the `pyshacl_turbo` import and `pyshacl-turbo` command.
Remote SPARQL endpoint inputs and the HTTP server are not implemented, and some
public APIs, complete inference output and report text still differ from
pySHACL. **SHACL-JS is planned.** Review the
[known limits](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md#known-limits) and
[direct API and CLI comparison](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/direct-contract.md) before migrating.

## Install

Requires Python 3.11–3.15. New shared-runtime wheels target Linux x86-64/ARM64
(glibc 2.28+), macOS Apple Silicon, and Windows x86-64. Intel macOS wheels remain
available for older releases. Installing supported native wheels requires no Rust
toolchain. The compatibility measurements and remaining limits above apply to the
current release.

Add the package to your [uv project](https://docs.astral.sh/uv/guides/projects/):

```sh
uv add pyshacl-turbo
```

For optional PyOxigraph Store input, use:

```sh
uv add 'pyshacl-turbo[oxigraph]'
```

## Drop-in for `import pyshacl`

Installing pyshacl-turbo makes existing pySHACL code use Turbo without edits,
even when the real `pyshacl` distribution is installed too (for example as
another package's dependency):

```python
import pyshacl
from pyshacl import validate
from pyshacl.errors import ConstraintLoadError

assert pyshacl.__turbo__  # True only when pyshacl-turbo serves the import
conforms, report, text = validate(data, shacl_graph=shapes)
```

A start-up hook in the wheel (`pyshacl_turbo_alias.pth`, standard library only,
about 0.7 ms per interpreter start) points `import pyshacl` and its submodules at
`pyshacl_turbo.compat`, which mirrors pySHACL 0.40.2's public import paths.
`pyshacl.__version__` is that mirrored API version, `0.40.2`;
`pyshacl.__turbo_version__` is the installed pyshacl-turbo version. A pySHACL
module that Turbo does not provide, such as `pyshacl.sh_http`, raises
`pyshacl_turbo_alias.TurboAliasError`, never a mixture of the two packages.
`import pyshacl_turbo` keeps working unchanged.

To use the real pySHACL instead, set either switch before Python imports
`pyshacl`:

```sh
PYSHACL_TURBO_ALIAS=0 python app.py   # this package only
TURBO_ALIAS=0 python app.py           # every turbo package's alias
```

`0`, `false`, `no` and `off` turn an alias off. The hook does not run under
`python -S` or in interpreters that skip `site-packages` `.pth` files; there
`import pyshacl` loads the real pySHACL if it is installed. See
[ADR 0049](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0049-pyshacl-import-alias.md).

## Command line

Run validation or rules in your uv project:

```sh
uv run pyshacl-turbo data.ttl -s shapes.ttl
uv run pyshacl-turbo-rules data.ttl -s rules.ttl
```

Or run directly in an isolated [uv tool environment](https://docs.astral.sh/uv/guides/tools/):

```sh
uv tool run pyshacl-turbo data.ttl -s shapes.ttl
uv tool run --from pyshacl-turbo pyshacl-turbo-rules data.ttl -s rules.ttl
```

To install both commands for regular use:

```sh
uv tool install pyshacl-turbo
pyshacl-turbo data.ttl -s shapes.ttl
```

The wheel also installs pySHACL's command names, `pyshacl` and `pyshacl_rules`,
which accept pySHACL's options and exit codes and follow the alias switch. If the
real pySHACL is installed as well, the two distributions write the same script
files and the one installed last owns them; both route through the switch, so
`pyshacl` runs Turbo unless `PYSHACL_TURBO_ALIAS=0`. `pyshacl-turbo` and
`pyshacl-turbo-rules` always run Turbo.

If uv reports that its tool directory is missing from `PATH`, run
`uv tool update-shell` and restart your shell. Tool environments are isolated;
use `uv add` for Python imports in your uv project.
Validation exits with status 0 for conforming data and 1 for violations.

## Build

Requires Python 3.11+ and uv. Development uses Python 3.13. This repository
builds a pure Python wheel; its exact declared rdflib-turbo dependency owns the
native engine and extension. Native development and its pinned Rust toolchain
live in [rdflib-turbo](https://github.com/legra-ai/rdflib-turbo).

```sh
make dev
make check
```

## Python

Use `conformance="current"` to select the release's existing behavior explicitly
on validation, rule expansion, shape compilation and targeting. Compiled shapes,
snapshots and reports retain the native policy identity. Other recognized profiles
are refused until their conformance gates pass. See the
[conformance guide](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/conformance-profiles.md) for API, cache and CLI behavior.

Shape inspection is available through `pyshacl_turbo.shapes_graph.ShapesGraph`
and `pyshacl_turbo.shape.Shape`. `ShapesGraph(graph).shapes` exposes shape
identities and metadata. Call `shape.set_advanced(True)` before
`shape.focus_nodes(data_graph)` to include SHACL-AF targets. Target discovery
uses the native engine. For repeated calls, prepare the data once and reuse both
the shapes graph and snapshot:

```python
from pyshacl_turbo import ShapesGraph, prepare_target_data

shapes = ShapesGraph(shapes_graph)
targets = prepare_target_data(data_graph)
for shape in shapes.shapes:
    shape.set_advanced(True)
    focus_nodes = shape.focus_nodes(targets)
```

The snapshot parses data once and caches target sets per compiled shape and
advanced-mode setting. Prepare a new snapshot after changing the source data.
See the [snapshot guide](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/targeting.md) for a complete example, mutation
semantics and measured first-use versus repeated-use costs.
Ordinary `shape.focus_nodes(data_graph)` calls always read fresh data and still
pay copying costs. These classes expose inspection and
targeting; their complete reference validation/plugin interfaces remain
compatibility work.

To find shapes targeting one node, use the public reverse lookup:

```python
from rdflib import URIRef
from pyshacl_turbo import compile_shapes

program = compile_shapes(shapes_graph, advanced=True)
matching_shapes = program.targeting(targets, URIRef("urn:example:alice"), skip=())
```

It returns active node-shape identifiers and excludes property shapes. Reusing
prepared data shares a native reverse index across node lookups. See the
[targeting guide](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/targeting.md#which-shapes-target-a-node)
for supported targets and exclusion semantics. Built packages include `py.typed`
so type checkers can discover inline type information.

```python
from pyshacl_turbo import compile_shapes, validate

conforms, report_graph, report_text = validate(
    "data.ttl", shacl_graph="shapes.ttl", advanced=True
)

# Compile once and reuse across independent datasets.
program = compile_shapes("shapes.ttl", advanced=True)
conforms, report_graph, report_text = program.validate("data.ttl")
```

Conditional shapes from the [SHACL 1.2 Core Working Draft of 26 November 2026](https://www.w3.org/TR/2026/WD-shacl12-core-20261126/#condition)
are available explicitly with `conditional_shapes=True` on `validate()`,
`compile_shapes()` and `shacl_rules()`. Conditions test the focus node before
constraints, including property paths, and their results stay out of the report.
All conditions must conform under the selected severity policy; evaluation
failures propagate. Conditional class shapes include eligible superclass shapes.
The default remains pySHACL behavior, where shape conditions are annotations;
`advanced=True` alone does not select Core conditional semantics. This option
selects conditional-shape coverage, rather than a complete SHACL 1.2 profile.

Repeated calls automatically reuse native compilation for matching shapes content,
namespace bindings and compilation options. SPARQL execution also reuses optimized
algebra for matching statements and initially bound variable names. Both caches
retain at most 128 entries; each execution reads current data and bindings.
Explicit `compile_shapes()` still avoids loading and serializing unchanged shapes
on every call. See [automatic preparation](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/preparation.md).

Inputs include RDFLib Graph/Dataset objects, paths, URLs, file objects, RDF text
and bytes. Supported formats include Turtle, N-Triples, N-Quads, TriG, RDF/XML,
N3 and JSON-LD. Named graphs remain available to SPARQL GRAPH clauses; Core
validation sees their union. Reports are RDFLib graphs by default.

PyOxigraph Store input is also supported. Install the optional `oxigraph` extra
when PyOxigraph is not already installed:

```python
from pyoxigraph import RdfFormat, Store
from pyshacl_turbo import validate

store = Store()
store.load(path="data.trig", format=RdfFormat.TRIG)
conforms, report, text = validate(store, shacl_graph="shapes.ttl", advanced=True)
```

The Store input path avoids an intermediate RDFLib data graph. Independent
Python extensions exchange a native N-Quads snapshot, so it is **not zero-copy**.
See [Store input details](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/store-inputs.md).
Named graphs and blank-node labels are preserved. Literal spellings already
normalized by a caller's Store cannot be recovered. Store rule and inference additions commit
atomically only with `inplace=True`, after successful execution. Only new quads
are committed; concurrent deletion of input quads is not undone.

RDFS and OWL-RL inference are implemented natively and selected with
`inference="rdfs"`, `"owlrl"` or `"both"`. Inferred graphs contain standard RDF:
literal values remain objects, and triples with literal subjects are intentionally
excluded. This is a documented
[inference contract](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0021-standard-rdf-inference-output.md);
differences involving valid RDF remain subject to compatibility testing.
`owlrl` is installed only by the reference-test extra, not as a runtime backend.

Core and SPARQL patterns support Python-compatible regexes, including
lookarounds and backreferences. Count and length bounds retain exact
arbitrary-precision values. See the compatibility details for
[regexes](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0015-native-sparql-patterns.md) and
[integer parameters](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0016-exact-integer-parameters.md).

The engine also supports `sh:singleLine` from the
[SHACL 1.2 Core Working Draft of 14 October 2026](https://www.w3.org/TR/2026/WD-shacl12-core-20261014/#SingleLineConstraintComponent).
When true, it reports literal values containing U+000A through U+000D; false
disables this constraint. The draft marks this declaration at risk. This is
selected draft coverage, separate from pySHACL parity and complete SHACL 1.2
conformance.

The same draft's four list constraints (`sh:memberShape`, `sh:minListLength`,
`sh:maxListLength`, `sh:uniqueMembers`) compile through shared model 6.2.0.
They validate list structure before members, reject cycles and malformed
`rdf:nil`, and preserve arbitrary-precision length bounds. False uniqueness
still requires a valid list. Member-shape failures include nested details.
List reports reference the list head without copying its whole collection.
Traversal retains cursors and counters; uniqueness uses pairwise exact-term
checks with quadratic worst-case time instead of a list-sized in-memory set.

## Rust

The `pyshacl-turbo-engine` crate in
[rdflib-turbo](https://github.com/legra-ai/rdflib-turbo/tree/main/crates/engine)
accepts exact-term oxrdf Dataset
values and `oxigraph::Store` inputs. `CompiledShapes::validate_transaction`
borrows an open transaction, including pending writes, and leaves commit or
abort to its caller. `validate_store` owns a transaction; `expand_store` returns
only rule additions. Neither copies the base dataset.
Compiled programs are shareable across threads; parallelism is caller-controlled.

### Borrowed SPARQL graph architecture

![An in-memory Dataset or open Oxigraph transaction supplies GraphRead; optional union and shapes-overlay views feed QueryGraph and the SPARQL evaluator.](https://raw.githubusercontent.com/legra-ai/rdflib-turbo/main/crates/engine/src/architecture.svg)

`GraphRead` streams indexed quads and named-graph metadata from a borrowed Dataset
or an open native transaction. `UnionGraph` exposes the data union in the default
graph and preserves named contexts. `OverlayGraph` then adds a separate borrowed
shapes graph; shapes stay outside the data union. Both views are optional.

`QueryGraph` adapts that logical dataset to the existing SPARQL evaluator's
`QueryableDataset` interface. Parsing, plans, joins, filters and property paths
remain in the evaluator. The adapter preserves empty named graphs, translates
SPARQL's named-graph-only wildcard matching and propagates storage errors.
Transaction reads see pending writes and deletions; the caller owns commit and
rollback. No whole-base snapshot or graph-name collection is introduced by the
adapter. Query execution and result construction retain their own memory costs.

Targets, constraints, reports, rules and scoped function callbacks now use the
borrowed source. Read-only rule execution stores only additions. Target sets,
per-rule results, reports and query intermediates retain their own memory costs.

Both Python facades share one compiled engine. Compiled shapes also validate a
native `Store` or its open `Transaction` directly:

```python
from pyshacl_turbo import compile_shapes
from rdflib_turbo import Store

shapes = compile_shapes('''@prefix sh: <http://www.w3.org/ns/shacl#> .
  <urn:S> sh:targetNode <urn:s>;
    sh:property [sh:path <urn:name>; sh:minCount 1].''')
with Store() as store:
    with store.transaction(shapes=shapes, iterate_rules=True) as tx:
        tx.parse(data='<urn:s> <urn:name> "Alice".')
        tx.infer(inference="rdfs")
```

The gate validates after the body, finishes report construction, and commits on
conformance. `rdflib_turbo.ValidationError` carries the nonconforming report;
failure aborts original writes, inference and rule additions together. Direct
`shapes.validate(tx)` returns a report and leaves the acceptance decision to the
caller. Native execution failures and report-processing errors abort the owner
even when caught inside the scope. No base serialization is used.
See the [native engine API and examples](https://github.com/legra-ai/rdflib-turbo/tree/main/crates/engine).

Shape compilation uses [shacl-structural-model](https://github.com/legra-ai/shacl-structural-model)
with Turbo's exact RDF terms, then prepares native queries, regexes and indexes
for execution. The original graph remains available for reports and source
identity. See [ADR 0017](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0017-shared-structural-compiler.md).

## More performance benchmarks

The [companion-project benchmark suite](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/companions.md) measures
rdflib-turbo, owlrl-turbo and pyshacl-turbo together against their reference
packages, including parsing, queries, inference, RDFLib conversion costs and
complete validation pipelines. Run `make benchmark-companions` for the pinned
published-wheel baseline with raw timing samples and separate peak RSS workers.

The [benchmark results](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/drop-in.md) compare Core validation,
increasing shape counts, SHACL rules and SPARQL patterns through both RDFLib
and Store inputs. Timings are medians of five interleaved samples on macOS
Apple Silicon with Python 3.13. They include input conversion and report
construction; full RDF report parity is required before timing. File I/O,
process startup and fixture construction are excluded. Background build
activity was observed and is documented in the report.

Fresh RDFLib inputs include shape compilation. Separate measurements show
the effect of reusing compiled shapes and using an already loaded Store.
Sparse targeting can be slower because Turbo copies the input graph even
when few nodes need validation. Small API-call timings with stricter output
and interface checks are in the [direct comparison](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/direct-contract.md).

```sh
make benchmark
```

For repeated focus-node inspection, `make benchmark-targeting` compares ordinary
graph calls with fresh and reused `TargetData` snapshots. The local
[targeting samples](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/targeting.json) cover ten shapes over 1,000 nodes:

| Target kind | pySHACL | Turbo, ordinary graph | Turbo, fresh snapshot including preparation | Turbo, reused snapshot |
| --- | ---: | ---: | ---: | ---: |
| Core class | 4.487 ms | 196.451 ms | 164.510 ms | 0.059 ms |
| SPARQL | 74.319 ms | 201.575 ms | 167.767 ms | 0.052 ms |

These are medians of five samples after warmup, with every target set checked.
Reused snapshots return cached target sets; the fresh-snapshot column includes
initial evaluation. Reuse helps repeated reads of unchanged data, while ordinary
graph calls and initial preparation still have conversion costs. The samples
record source and native-module hashes for the local working-tree release build.

Earlier measurements cover [inference](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/current.md),
[compiler integration](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/structural-model.md),
[Core patterns](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/pattern-core.md) and
[SPARQL patterns](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/sparql-patterns.md). Each report records the source
revision or hashes and measurement conditions. Inference timings remain
provisional wherever complete inferred graphs differ, even when validation
reports agree. Reference backend errors are recorded without assigning a
speedup. Benchmark your own workloads before drawing capacity estimates.

```sh
# Run alone, separately from builds and other tests.
uv run --locked --extra test python benchmarks/check_core.py

# Full-report-gated SPARQL regex and replacement comparison.
uv run --locked --extra test python benchmarks/matrix.py --kinds sparql-patterns --repeats 7 --output benchmarks/sparql-patterns.json

# Original SPARQL pipeline comparison, including both reference backends.
make benchmark-pipeline
```

## Verification and architecture

Development uses native uv project commands and the committed `uv.lock`.
Run `make dev` to sync the project and test tools, then `make check`. Add or update
Python dependencies with `uv add`; run Ruff, mypy and pytest through `uv run`.
Build wheels and source distributions with `uv build`. The coverage and release
harnesses create isolated uv projects and install the exact built wheels.

Local regressions compare full reports, rule output, graph mutation, blank-node
identity, namespace handling, Store inputs and errors. Pinned W3C and pySHACL
assets live under tests/w3c and vendor/pyshacl respectively.

```sh
make coverage
make test-compatibility
make test-coverage
uv run --locked --extra test python scripts/run_upstream.py
uv run --locked --extra test python scripts/run_upstream.py --native-graphs
uv run --locked --extra test python scripts/run_upstream.py --reference
uv run --locked --extra test python scripts/audit_reference_fixture.py
```

The three workflow badges report required CI checks on `main`. Each workflow also runs on
pull requests, daily, and on manual dispatch:

| Workflow | What it verifies |
| --- | --- |
| Tests and wheels | One original source archive rebuilt into one universal Python wheel. Full installed-wheel suites run on Linux Python 3.11/3.13, macOS Python 3.13 and Windows Python 3.13 against the exact declared published native provider. Isolated uv projects verify source, installed payloads, class identity and independent engine fingerprints. Compatibility, Regex and the native owner collector remain required at the same prepared revision. |
| Compatibility | Pinned W3C Core/SPARQL cases through document and Graph APIs, the adapted non-JS pySHACL suite, and direct API/CLI comparisons. Suite adaptations are independently checked against both engines. Detailed reports are uploaded as artifacts. |
| Regex | The attested native provider runs its patched matcher's upstream suite, default and Unicode profiles, Python-mode VM regressions and pinned formatting. |

The [coverage reports](https://legra-ai.github.io/pyshacl-turbo/) update after
successful main-branch CI, including the daily scheduled run. Python lines and
branches are measured separately across the complete `pyshacl_turbo` package;
CI requires **100% line and branch coverage**. Rust lines, regions and functions
measure the native provider's owned source exercised by Rust and Python
integration tests. The measurement binds the current façade source and original
wheel to that provider's source archive, native payload and compiler profile.
Rust branches and dependency/vendored-patch coverage are not measured.
Each published snapshot records its tested revision and measurement date.

Run `make test-coverage` for Python reports in `htmlcov/`. The native owner
driver produces combined native reports from the provider's sole collector.
See [native coverage](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/native-coverage.md)
for measurement scope and provenance. Code coverage is separate from SHACL
compatibility.

A green Compatibility badge means the documented suite baselines hold. The
[compatibility report](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md) records suite adaptations and the
expected W3C Graph difference. CI also runs direct API and CLI comparisons:
previously matching cases and fields must remain equal, while known differences
and reference failures stay visible. These badges do not claim complete pySHACL
compatibility.

Architectural decisions are in [docs/adr](https://github.com/legra-ai/pyshacl-turbo/tree/main/docs/adr). The native provider owns
the exact-term dataset and Rust dependency patches preserving RDFLib term
identity and SHACL SPARQL prebinding.

PRs use conventional titles and squash merges; `main` requires signed commits,
passing `prepare`, `test`, `compatibility`, `regex`, and `Conventional Commit`
checks, and the configured owner review. Repository maintenance follows the public Legra
release policy and the shared `legra-ai/github-actions` pipeline. Release
artifacts and recovery are described in [releasing](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/releasing.md).

## License

Original project code is dual-licensed under [MIT](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-MIT) or
[Apache-2.0](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-APACHE), at your option (`MIT OR Apache-2.0`).
Copyright 2026 DataRoad Inc, Delaware, USA, trading as Legra.
Vendored code and assets retain their licenses and provenance.
