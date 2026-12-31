# pyshacl-turbo

[![PyPI version](https://img.shields.io/pypi/v/pyshacl-turbo?style=flat)](https://pypi.org/project/pyshacl-turbo/)
[![PyPI downloads](https://img.shields.io/pypi/dm/pyshacl-turbo?style=flat)](https://pypi.org/project/pyshacl-turbo/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white&style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/pyproject.toml)
[![Rust](https://img.shields.io/badge/Rust-1.99.1%2B-DEA584?logo=rust&logoColor=black&style=flat)](https://github.com/legra-ai/rdflib-turbo/blob/main/rust-toolchain.toml)
[![License: MIT OR Apache-2.0](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue?style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-MIT)
[![pySHACL suite: 100% (411/411)](https://img.shields.io/badge/pySHACL%20suite-100%25-brightgreen?style=flat)](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md#measurements)
[![Tests and wheels](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/ci.yml?branch=main&label=Tests%20and%20wheels&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/ci.yml)
[![Compatibility](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/compatibility.yml?branch=main&label=Compatibility&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/compatibility.yml)
[![Regex](https://img.shields.io/github/actions/workflow/status/legra-ai/pyshacl-turbo/regex.yml?branch=main&label=Regex&logo=github&style=flat)](https://github.com/legra-ai/pyshacl-turbo/actions/workflows/regex.yml)
[![Python line coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Fpython-lines.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/coverage/)
[![Python branch coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Fpython-branches.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/coverage/)
[![Rust line coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-lines.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/coverage/)
[![Rust region coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-regions.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/coverage/)
[![Rust function coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Flegra-ai.github.io%2Fpyshacl-turbo%2Frust-functions.json&style=flat)](https://legra-ai.github.io/pyshacl-turbo/coverage/)

## Performance

### SHACL validation

On five realistic Core shape sets with 10,000 nodes, unchanged pySHACL code with
the turbo imports validates **10–70× faster than pySHACL**, and a sixth set of SPARQL
constraints validates **265–393×** faster. A real RDFLib graph validated again gets
**9.6–68×**, and **264–414×** on SPARQL constraints. Property paths gain least.

| Shapes (10,000 nodes) | Data | pySHACL (ms) | Turbo imports (ms) | Speedup | Real RDFLib graph (ms) | Speedup |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Core constraints | conforming | 3,262.0 | 96.8 | **33.7×** | 113.6 | **28.7×** |
| Core constraints | violating | 3,366.2 | 165.6 | **20.3×** † | 183.7 | **18.3×** † |
| Nested shapes | conforming | 5,222.5 | 103.4 | **50.5×** | 128.9 | **40.5×** |
| Nested shapes | violating | 5,510.7 | 248.0 | **22.2×** † | 291.6 | **18.9×** † |
| Property paths | conforming | 2,812.2 | 97.8 | **28.8×** | 102.5 | **27.4×** |
| Property paths | violating | 3,083.9 | 301.9 | **10.2×** † | 321.5 | **9.6×** † |
| Logical constraints | conforming | 3,323.0 | 65.5 | **50.7×** | 68.0 | **48.9×** |
| Logical constraints | violating | 3,472.5 | 134.2 | **25.9×** | 146.4 | **23.7×** |
| SPARQL constraints | conforming | 56,949.4 | 145.1 | **392.6×** | 137.7 | **413.5×** |
| SPARQL constraints | violating | 57,953.8 | 218.7 | **265.0×** | 219.3 | **264.3×** |
| DCAT-AP 3.0.0 | conforming | 42,365.6 | 601.7 | **70.4×** | 619.0 | **68.4×** |
| DCAT-AP 3.0.0 | violating | 42,503.7 | 682.8 | **62.2×** | 727.5 | **58.4×** |

Median CPU time per `validate()` call, including shape compilation and the report.
No mark: the complete report graph equals pySHACL's. †: only the wording of some
`sh:resultMessage` values differs, on purpose: Turbo lists `sh:in` members in the
shape's own order, while pySHACL lists them in Python `set` order, which changes
from run to run ([deterministic reports](#deterministic-reports)).

Real RDFLib graph: the same RDFLib `Graph` validated again without changes. Turbo
keeps a native copy of the graph, in the same store layout a native graph uses, and
validates from that copy when the graph is unchanged (rdflib-turbo 0.2.21; native
layout since 0.2.29). The first call on a graph, or a call after the graph has
changed, builds a new copy. That call took 164–1,165 ms here, 1.4–4.1× the time
with the turbo imports, and it is still 6.7–282× faster than pySHACL
([repeated-call table](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/realistic-validation-ci-2026-12-24.md)).

At 100,000 nodes the target for validating an unchanged RDFLib graph again is at most
1.3× the time with the turbo imports. Ten of the twelve cells met it, at 0.98–1.21×;
two did not:

| Shapes (100,000 nodes) | Data | First run | Second run |
| --- | --- | ---: | ---: |
| Nested shapes | conforming | **1.51×** | 1.19× |
| Property paths | violating | **1.71×** | **1.43×** |

The first call, or a call after a change, took 1.5–4.9× the time with the turbo imports.
Since rdflib-turbo 0.2.52 the copy takes its rows subject by subject, which makes first and
repeated calls faster; for repeated calls the gain is smaller than the earlier diagnosis suggested
([separate comparison of that change](https://github.com/legra-ai/rdflib-turbo/pull/435)).
Measured in CI on 28 December 2026 with **rdflib-turbo 0.2.52** / pyshacl-turbo 0.10.43 /
owlrl-turbo 0.2.11 ([all cells](https://github.com/legra-ai/pyshacl-turbo/actions/runs/52320234439),
[core, nested and paths again](https://github.com/legra-ai/pyshacl-turbo/actions/runs/52320290533)). pySHACL was not run at this size, so
these runs give no speedup over it and no check against its reports; the turbo inputs'
reports were identical to one another
([all cells and causes](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/realistic-validation.md#repeated-calls-at-100000-nodes)).

Measured **24 December 2026** in CI
([run 51670545607](https://github.com/legra-ai/pyshacl-turbo/actions/runs/51670545607)) on a
GitHub `ubuntu-24.04` runner (4 vCPU Intel Xeon 6975P-C), CPython 3.13.18:
**rdflib-turbo 0.2.29 / pyshacl-turbo 0.10.39 / owlrl-turbo 0.2.6** against
**RDFLib 7.6.0 / OWL-RL 7.6.2 / pySHACL 0.40.2**, registry wheels only.
[Raw samples](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/realistic-validation-ci-2026-12-24.json) ·
[all tables](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/realistic-validation-ci-2026-12-24.md) ·
[earlier local runs, sizes and method](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/realistic-validation.md).

#### One small constraint

For a single property shape the drop-in setup is **2.6×–4.3×** faster than pySHACL,
with an identical report. Handing pyshacl-turbo a new graph from the original
RDFLib (aliases off) on every call gains only **1.3×–1.7×**: that cost is the copy
of the whole graph into the native store, which the drop-in default avoids
because the graph is already native. Validating the same unchanged RDFLib graph
again reuses its copy ([rdflib-turbo ADR 0091](https://github.com/legra-ai/rdflib-turbo/blob/main/docs/adr/0091-reuse-unchanged-exact-memory-copies.md));
this table rebuilds every input and does not measure that.

| Validation | pySHACL (ms) | Drop-in, aliases on (ms) | Speedup | Original RDFLib graph, aliases off (ms) | Speedup | pySHACL peak (MiB) | Drop-in peak (MiB) | Aliases-off peak (MiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 nodes | 3.68 | 1.42 | **2.60×** | 2.22 | **1.32×** | 61.12 | 72.10 | 72.18 |
| 1,000 nodes | 32.19 | 7.56 | **4.26×** | 18.39 | **1.47×** | 66.71 | 74.34 | 77.48 |
| 10,000 nodes | 330.45 | 81.22 | **4.07×** | 163.84 | **1.65×** | 128.77 | 115.12 | 138.65 |

Each call validates one public `validate()` input against a property shape with
`sh:minCount`/`sh:maxCount`, without inference, and builds the full report graph
and text. Shapes are parsed before timing. The two turbo arms come from two runs
on different runner hardware, each with its own pySHACL arm; pySHACL times and
peaks are from the drop-in run (the other run measured 2.93 / 27.12 / 270.27 ms),
and each speedup is against its own run. The drop-in setup uses 8–11 MiB more
peak memory than pySHACL up to 1,000 nodes and 14 MiB less at 10,000; with
aliases off turbo uses 10–11 MiB more.

Measured **22 December 2026** on GitHub-hosted Ubuntu 24.04 x86-64 runners with
4 vCPUs (drop-in: Intel Xeon 6975P-C; aliases off: AMD EPYC 9V45), CPython
**3.15.2**, uv **0.13.7**. Originals: **RDFLib 7.6.0 / OWL-RL 7.6.2 / pySHACL
0.40.2**. Turbo: **rdflib-turbo 0.2.21 / owlrl-turbo 0.2.6 / pyshacl-turbo
0.10.35**. Each arm installs registry wheels in its own isolated uv project; the
pySHACL arm never uses the turbo aliases. Times are medians of seven calls after
one warmup; inputs are rebuilt outside the timer. Peak memory is the median
whole-process RSS of three separate cold processes, including imports and
retained results. Every speedup requires complete, stable output equality with
the original package. These synthetic fixtures do not establish universal
speedups.
Drop-in: [samples](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/published-phases-2026-12-22-alias-on.md),
[raw evidence](https://github.com/legra-ai/pyshacl-turbo/raw/refs/heads/main/benchmarks/published-phases-2026-12-22-alias-on.json.gz),
[run](https://github.com/legra-ai/pyshacl-turbo/actions/runs/51084608711).
Aliases off: [samples](https://github.com/legra-ai/pyshacl-turbo/blob/main/benchmarks/published-phases-2026-12-22-alias-off.md),
[raw evidence](https://github.com/legra-ai/pyshacl-turbo/raw/refs/heads/main/benchmarks/published-phases-2026-12-22-alias-off.json.gz),
[run](https://github.com/legra-ai/pyshacl-turbo/actions/runs/51084602479).

### With the other turbo packages

pyshacl-turbo runs on the native dataset of
[rdflib-turbo](https://github.com/legra-ai/rdflib-turbo#performance), which
parses 6–12× and runs SPARQL 4–13× faster than RDFLib, and works with
[owlrl-turbo](https://github.com/legra-ai/owlrl-turbo#performance), which infers
RDFS/OWL-RL closures 8–34× faster than OWL-RL. Measurements of all three used
together — load, infer and validate on one shared dataset — are in
[rdflib-turbo's whole-stack comparison](https://github.com/legra-ai/rdflib-turbo#load-infer-and-validate).
More validation-only benchmarks are [below](#more-performance-benchmarks).

## Overview

SHACL validation for Python, powered by Rust. The goal is a **complete drop-in
replacement for pySHACL**, with additional features and better performance.

Companion turbo projects are
[rdflib-turbo](https://github.com/legra-ai/rdflib-turbo), for native RDF datasets,
parsing and SPARQL, and [owlrl-turbo](https://github.com/legra-ai/owlrl-turbo), for
native RDFS/OWL-RL inference using that dataset runtime. Both begin with limited
APIs. They currently connect to pyshacl-turbo through explicit RDFLib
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

## Deterministic reports

The same data and shapes give the same report text and the same report graph in
every run. pySHACL's vary: it keeps `sh:in` values in a Python `set`, whose order
changes with each process's hash seed. For `sh:in ( "red" "green" "blue" "white"
"black" )` and the value `"pink"`, two runs of pySHACL 0.40.2 print:

```text
Value Literal("pink") not in list ['Literal("white")', 'Literal("green")', 'Literal("red")', 'Literal("black")', 'Literal("blue")']
Value Literal("pink") not in list ['Literal("blue")', 'Literal("red")', 'Literal("white")', 'Literal("green")', 'Literal("black")']
```

pyshacl-turbo keeps the order written in the shape, every time:

```text
Value Literal("pink") not in list ['Literal("red")', 'Literal("green")', 'Literal("blue")', 'Literal("white")', 'Literal("black")']
```

So with the same package versions and apart from the limits below, a changed
report means that the data or the shapes changed. You can diff reports in CI,
compare them with stored snapshots, cache them and keep them as audit records.

[A test](https://github.com/legra-ai/pyshacl-turbo/blob/main/tests/test_report_determinism.py)
validates in fresh processes with different hash seeds and requires identical text
and an identical canonical graph. It covers Core, nested, logical, closed and
property-path shapes, SPARQL constraints, blank nodes, RDFS and OWL-RL inference,
and SHACL-AF rules, functions and targets, with native graphs, original RDFLib
graphs and Turtle documents as input.

What can still differ between runs:

- **Blank-node labels**, and so serialized report files (Turtle, N-Triples,
  JSON-LD). Compare report graphs with `rdflib.compare.isomorphic`, or compare the text.
- A SPARQL constraint message whose placeholder, such as `{?value}`, is bound to a
  blank node: it prints that node's label, as in pySHACL.
- SPARQL queries with an open answer: `LIMIT` without `ORDER BY`, `GROUP_CONCAT`,
  `RAND()`, `NOW()` or `UUID()`.
- Graphs built in a different order: some messages list values in the order in which
  the triples were added. Parsing the same file always gives the same order.

See [ADR 0051](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0051-deterministic-reports.md).

## Compatibility

The adapted pySHACL 0.40.1 regression suite, including its SHACL-JS cases, passes **411/411 cases (100%)**,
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
| W3C SHACL 1.2 | 933 | 5 error, 44 fail, 670 not-run, 214 pass | 11 error, 69 fail, 670 not-run, 183 pass | 31 / 2 |
| pySHACL upstream | 411 | first-party: 2 passed; locally-corrected: 1 passed; locally-served: 8 passed; vendored: 400 passed | locally-corrected: 1 passed; locally-served: 8 passed; vendored: 2 failed, 400 passed | 2 / 0 |
| Direct API/CLI contract | 66 | 3 different, 61 equal, 1 reference_error, 1 reference_timeout (compared with pySHACL) | — | 5 / 0 |
| pySHACL commands (exit codes) | 30 | 6 different, 24 same (compared with pySHACL) | — | 6 / 0 |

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
| VALIDATE | 274 | 5 error, 44 fail, 11 not-run, 214 pass | 11 error, 69 fail, 11 not-run, 183 pass |

SHACL 1.2 relations to pySHACL: 31 beyond-pyshacl, 2 different-failure, 900 pyshacl-parity. Not-run reasons: 276 NODE_EXPRESSIONS, 11 RDF12_SYNTAX, 41 RULE_INFERENCE, 342 SPARQL_RL.
Upstream outcomes are split by origin: only vendored cases are upstream
passes; the issue-70 fixture is locally corrected, eight other cases read
their web files from a local server and two cases run first-party native
equivalents. Every difference from pySHACL is listed in
[tests/divergences.toml](https://github.com/legra-ai/pyshacl-turbo/blob/main/tests/divergences.toml) ([ADR 0047](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/adr/0047-conformance-divergence-ledger.md)).
<!-- conformance:end -->

Current releases use the `pyshacl_turbo` import and `pyshacl-turbo` command.
Remote SPARQL endpoint inputs are not implemented, and some
public APIs, complete inference output and report text still differ from
pySHACL. SHACL-JS runs with `js=True` when pyduktape2 is installed. Review the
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
`pyshacl_turbo.compat`, which serves pySHACL 0.40.2's modules at their import
paths. `pyshacl.__version__` is that mirrored API version, `0.40.2`;
`pyshacl.__turbo_version__` is the installed pyshacl-turbo version.
`import pyshacl_turbo` keeps working unchanged.

The served surface is checked against the pySHACL 0.40.2 source on every test
run: every module, public name, class attribute and call signature (parameter
names, kinds and defaults). What does not match yet is listed, item by item, in
[tests/dropin_known_gaps.txt](https://github.com/legra-ai/pyshacl-turbo/blob/main/tests/dropin_known_gaps.txt);
that list may only shrink, and it is empty. pySHACL's constraint, function,
rule, target and SHACL-JS modules (`pyshacl.constraints`, `pyshacl.functions`,
`pyshacl.rules`, `pyshacl.target`, `pyshacl.extras`) are served as pySHACL's own
code. Extensions registered in Python on a `ShapesGraph` (SHACL functions, target
types, custom constraint components) and SHACL-JS (`js=True` with pyduktape2,
which publishes wheels for CPython up to 3.13) are called back by the native engine
where pySHACL calls them. Validation with nothing registered never calls Python.

Validation, rules, data-graph wrappers (including pyoxigraph `Store` data graphs),
pre-inference and the expected-result checkers run on Turbo's engine. pySHACL's
pure helper modules (`consts`, `rdfutil.*`, `helper.*`, `monkey`, `parameter`,
`inference`, `sh_http`) are ported from pySHACL 0.40.2 under its Apache-2.0
license into the wheel's `pyshacl_turbo_ported` package, which
`pyshacl_turbo.compat` serves under the pySHACL names; each ported file names its
source. `pyshacl.inference` subclasses `owlrl`'s
closures, so it needs `owlrl` (install `pyshacl-turbo[owlrl]`); Turbo's own
inference does not use it. The HTTP server (`pyshacl --server`,
`pyshacl.sh_http`) needs `pyshacl-turbo[http]`, the same Sanic stack as
`pyshacl[http]`.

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
`owlrl` is never a runtime backend: only the reference-test extra and the `owlrl`
extra (for the ported `pyshacl.inference` closures) install it.

JavaScript and what is registered in Python can't see what inference says about
literals. When a shape calls them and that could change the answer, inference stops
with a `NotImplementedError`, or the answer comes with a warning. The
[compatibility notes](https://github.com/legra-ai/pyshacl-turbo/blob/main/docs/compatibility.md)
say exactly when, and what to do instead.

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

If another thread is loading a module of a validation or reading a SPARQL query when your program
forks, the fork waits for that, up to 10 seconds for each of the two. After that it goes on with a
`RuntimeWarning`, and a validation in the child can then wait for ever.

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
| Compatibility | Pinned W3C Core/SPARQL cases through document and Graph APIs, the adapted pySHACL suite (SHACL-JS cases where pyduktape2 installs), and direct API/CLI comparisons. Suite adaptations are independently checked against both engines. Detailed reports are uploaded as artifacts. |
| Regex | The attested native provider runs its patched matcher's upstream suite, default and Unicode profiles, Python-mode VM regressions and pinned formatting. |

The [coverage reports](https://legra-ai.github.io/pyshacl-turbo/coverage/) update after
successful main-branch CI, including the daily scheduled run. Python lines and
branches are measured separately across the complete `pyshacl_turbo` package;
the pySHACL code ported for `import pyshacl` lives in `pyshacl_turbo_ported`,
outside that measurement, and is tested against pySHACL instead.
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

## Shameless plugs

Other open-source tools for RDF that we work on:

- [Triplify](https://ekgf.org/triplify/) turns CSV files, spreadsheets and other data dumps into RDF, without a mapping first.
- [GraphArch](https://ekgf.org/grapharch/) makes a documentation website or PDF from an ontology, SHACL shapes or a knowledge graph.
- [graphfmt](https://ekgf.org/graphfmt/) formats graph files so that a small change is a small diff, and converts them to other formats.
- [inference-engine](https://legra-ai.github.io/inference-engine/) finds what follows from your data with RDFS, OWL 2 RL and your own rules in SPARQL 1.2 RL, and checks it with SHACL 1.2, from the command line, Python or Rust.

## License

Original project code is dual-licensed under [MIT](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-MIT) or
[Apache-2.0](https://github.com/legra-ai/pyshacl-turbo/blob/main/LICENSE-APACHE), at your option (`MIT OR Apache-2.0`).
Copyright 2026 DataRoad Inc, Delaware, USA, trading as Legra.
Vendored code and assets retain their licenses and provenance.
