# Realistic validation workloads: pySHACL 0.40.2 vs pyshacl-turbo

Measured 2026-12-21 on an Apple M3 Max (16 cores, 128 GiB), macOS 27.0.1 arm64,
CPython 3.13.18, by `benchmarks/realistic_validation.py`. Raw samples, loads and identities:
[realistic-validation-2026-12-21.json](realistic-validation-2026-12-21.json); phase timings:
[realistic-validation-phases-2026-12-21.json](realistic-validation-phases-2026-12-21.json).
The earlier run of [2026-12-18](realistic-validation-2026-12-18.json) (rdflib-turbo 0.2.7,
pyshacl-turbo 0.10.28, owlrl-turbo 0.2.1; same machine, Python, pySHACL, workloads) is the
"before" in [Change since 2026-12-18](#change-since-2026-12-18).

| Arm | Environment | Code under test |
|---|---|---|
| pySHACL (reference) | rdflib 7.6.0, pyshacl 0.40.2, owlrl 7.6.2 | `pyshacl.validate(rdflib.Graph, shacl_graph=rdflib.Graph)` |
| drop-in | rdflib-turbo 0.2.13, pyshacl-turbo 0.10.31, owlrl-turbo 0.2.2, rdflib 7.6.0; aliases on (default) | the *same unchanged* pySHACL user code: `import rdflib` is rdflib-turbo, `import pyshacl` is `pyshacl_turbo.compat` |
| RDFLib Graph | same wheels, `TURBO_ALIAS=0` | `pyshacl_turbo.validate(real rdflib.Graph, …)` |
| native Dataset | same wheels, `TURBO_ALIAS=0` | `pyshacl_turbo.validate(rdflib_turbo.Dataset, …)` |

## Bottom line

CPU time per call against pySHACL, 1,000–100,000 nodes, conforming and violating:

| Input | core, nested, logical, DCAT-AP | property paths | SPARQL constraints |
|---|---:|---:|---:|
| Unchanged pySHACL code with the aliases on (drop-in) | 18–88× (was 11–58×) | 4.9–12× (was 3.4–6.9×) | 246–373× (was 125–181×) |
| Real RDFLib graphs (`TURBO_ALIAS=0`) | 4.8–50× (was 1.7–6.0×) | 3.2–6.8× (was 1.7–3.3×) | 113–232× (was 59–105×) |

- Every report graph equals pySHACL's apart from the wording of some `sh:resultMessage`
  literals (marked † below; see Observations). Since rdflib-turbo 0.2.24 the only remaining
  difference is pySHACL's hash-seeded `sh:in` member order (see
  [Report parity re-measured](#report-parity-re-measured)).
- The weakest case is property paths over a real RDFLib graph with violations at 100,000 nodes:
  3.2×. Real RDFLib graphs still pay a copy of the whole input on every call, 24–66% of
  the call at 10,000 nodes; the drop-in and native inputs do not.

## Method

- Six workloads, a closed set in `benchmarks/realistic/workloads.py`, each at 1,000 / 10,000 /
  100,000 primary nodes, conforming and violating (one record in ten broken, cycling through
  every constraint family of the workload):

| Workload | Shapes | Data per node |
|---|---|---|
| core | 2 node shapes, 8 property shapes: `sh:datatype`, `sh:minLength`/`maxLength`, `sh:pattern`, `sh:minInclusive`/`maxInclusive`, `sh:in`, `sh:class`, `sh:nodeKind`, `sh:uniqueLang`, `sh:languageIn`, counts | 10 triples + 1 organisation per 100 |
| nested | `sh:node` into blank-node addresses and contacts, `sh:qualifiedValueShape` with `qualifiedMin/MaxCount` | 14 triples |
| paths | sequence `(ex:address ex:country)`, `[sh:inversePath ex:member]`, `[sh:alternativePath (ex:email ex:phone)]`, `[sh:zeroOrMorePath ex:reportsTo]` with `sh:class` over a binary reporting tree | 6 triples |
| logical | `sh:or`, `sh:and`, `sh:not`, `sh:xone` | 7 triples |
| sparql | two `sh:sparql` SELECT constraints (FILTER; `NOT EXISTS` join to the employer) | 6 triples |
| dcat-ap | the published **DCAT-AP 3.0.0 SHACL** ([SEMICeu/DCAT-AP `releases/3.0.0/shacl/dcat-ap-SHACL.ttl`](https://github.com/SEMICeu/DCAT-AP/blob/master/releases/3.0.0/shacl/dcat-ap-SHACL.ttl), © European Union, SEMIC, licensed CC BY 4.0; vendored unchanged as `benchmarks/realistic/dcat-ap-3.0.0-SHACL.ttl`: 42 node shapes, 300 property shapes; 74 property shapes on `dcat:Dataset`, 60 on `dcat:Distribution`) | one Dataset + one Distribution, 14 triples |

- Each arm runs in a separate fresh process inside its own published-wheel uv environment
  (built by `releases.setup`, exact pins above). Data and shapes are parsed outside the timer;
  each timed call passes the shapes graph, so shape compilation is inside every arm's timer,
  as in ordinary pySHACL user code. One warm-up call, then 5 (1,000) or 3 (10,000 and
  100,000) retained samples per process; arm order is shuffled per cell. An arm whose slowest
  CPU sample exceeded its fastest by more than 15% ran in up to two more fresh processes. The
  matrix ran in rounds: the 1,000- and 10,000-node cells and the core, nested, paths and logical
  cells at 100,000 nodes ran twice, sparql and dcat-ap at 100,000 nodes once. **All samples of
  all rounds are pooled and none is dropped** (3–30 per arm and cell); the tables show medians.
- **Parity.** The first call's report is reduced to `conforms`, the number of
  `sh:ValidationResult`s and an isomorphism-invariant digest of the complete report graph
  (blank-node colour refinement; RDFLib's canonicaliser is super-linear on reports whose focus
  nodes are blank nodes). A ratio without a mark has **complete report-graph equality** with
  pySHACL. `†` marks cells whose report graph is equal to pySHACL's except for
  `sh:resultMessage` literals (the "structure" digest); no cell differed beyond messages.
- **Host load.** The machine was shared with other agents' builds: the one-minute load average
  at the start and end of the workers ranged from 2 to 189 (median 20), recorded per worker in the
  JSON. No two timing arms ran at the same time. Wall times are therefore inflated and noisy;
  **CPU time per call is the headline metric**. CPU time also rises on a loaded host, by up to
  about 2× between the fastest and slowest sample of the noisiest cells.
- `harness_sha256` in the JSON identifies the timed harness; `--pool` and `--compare`, which only
  combine and render finished reports, were added afterwards.
- **Newer releases.** rdflib-turbo 0.2.15 with pyshacl-turbo 0.10.33 and owlrl-turbo 0.2.3 was
  compared with the versions above on nine 10,000-node cells in all three turbo inputs,
  alternating, 12 samples each: identical results, CPU ratio new/old 0.96–1.05, within the
  spread of the samples. The tables contain only the versions listed above.
- Phase timings (`--phases`) wrap pyshacl-turbo's Python phase boundaries
  (`_input` = input conversion, `_prepare_public_shapes`, `_compile_for_data`,
  `report_decode.decode_report`); the remainder is the native call plus glue. The native profiles
  below date from 2026-12-18 and were taken with samply 0.13.1 (1 kHz) on rdflib-turbo 0.2.7 rebuilt from its release commit
  `4b0de35` with line tables and symbols (otherwise the release profile), five calls per
  profile, attributed by stack frame with `benchmarks/realistic/samply_attribution.py`.

## Results

`†` = report graph equal to pySHACL's except `sh:resultMessage` wording; no mark = complete report-graph equality; `×` = pySHACL time / turbo time.

### Report parity re-measured

On 23 December 2026 the parity of every cell was measured again with rdflib-turbo 0.2.24 /
pyshacl-turbo 0.10.38 / owlrl-turbo 0.2.6 against the same reference wheels, all three turbo
inputs ([raw](realistic-validation-parity-2026-12-23.json)). The timing tables below keep the
marks of their own 21 December run.

| Cells | Parity |
|---|---|
| core, nested, paths violating (1,000–100,000) | † (`sh:in` member order only) |
| dcat-ap violating (1,000–100,000) | complete equality (was †) |
| every other measured cell | complete equality |

Not re-measured at 100,000 nodes: sparql (stopped to save time; it was never †) and dcat-ap
conforming (its reference arm exceeded the harness's one-hour limit on the loaded host).
dcat-ap violating at 100,000 nodes was observed with one untimed call per arm.

### CPU time per call (headline)

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 1,000 | conforming | 0 | 215.3 | 6.7 | 32.3× | 22.1 | 9.7× | 6.5 | 33.3× |
| core | 1,000 | violating | 100 | 208.0 | 11.8 | 17.6× † | 27.0 | 7.7× † | 11.7 | 17.8× † |
| nested | 1,000 | conforming | 0 | 336.6 | 7.6 | 44.2× | 27.4 | 12.3× | 7.7 | 43.5× |
| nested | 1,000 | violating | 160 | 372.8 | 16.1 | 23.2× † | 32.9 | 11.3× † | 16.5 | 22.6× † |
| paths | 1,000 | conforming | 0 | 147.5 | 11.9 | 12.4× | 21.6 | 6.8× | 12.3 | 12.0× |
| paths | 1,000 | violating | 196 | 159.9 | 21.6 | 7.4× † | 30.6 | 5.2× † | 21.4 | 7.5× † |
| logical | 1,000 | conforming | 0 | 202.1 | 4.9 | 41.4× | 12.7 | 15.9× | 4.7 | 43.2× |
| logical | 1,000 | violating | 100 | 221.4 | 9.8 | 22.5× | 16.8 | 13.1× | 9.6 | 23.0× |
| sparql | 1,000 | conforming | 0 | 3,864.6 | 11.0 | 352.8× | 16.7 | 231.8× | 11.1 | 348.4× |
| sparql | 1,000 | violating | 100 | 3,949.2 | 16.0 | 246.2× | 21.7 | 181.7× | 15.6 | 252.9× |
| dcat-ap | 1,000 | conforming | 0 | 2,926.7 | 41.3 | 70.9× | 58.3 | 50.2× | 49.2 | 59.5× |
| dcat-ap | 1,000 | violating | 120 | 3,181.0 | 51.7 | 61.5× † | 71.4 | 44.6× † | 56.7 | 56.1× † |
| core | 10,000 | conforming | 0 | 2,037.0 | 61.6 | 33.1× | 285.5 | 7.1× | 63.1 | 32.3× |
| core | 10,000 | violating | 1,000 | 2,107.6 | 103.1 | 20.4× † | 283.9 | 7.4× † | 115.1 | 18.3× † |
| nested | 10,000 | conforming | 0 | 3,259.8 | 70.3 | 46.4× | 321.4 | 10.1× | 71.0 | 45.9× |
| nested | 10,000 | violating | 1,600 | 3,505.6 | 154.3 | 22.7× † | 423.6 | 8.3× † | 157.6 | 22.2× † |
| paths | 10,000 | conforming | 0 | 1,587.2 | 171.8 | 9.2× | 302.1 | 5.3× | 166.2 | 9.5× |
| paths | 10,000 | violating | 2,889 | 1,869.4 | 308.3 | 6.1× † | 424.8 | 4.4× † | 302.7 | 6.2× † |
| logical | 10,000 | conforming | 0 | 2,047.7 | 45.0 | 45.5× | 150.2 | 13.6× | 44.8 | 45.7× |
| logical | 10,000 | violating | 1,000 | 2,211.1 | 90.0 | 24.6× | 202.1 | 10.9× | 93.2 | 23.7× |
| sparql | 10,000 | conforming | 0 | 38,860.2 | 104.1 | 373.4× | 195.5 | 198.8× | 102.8 | 378.0× |
| sparql | 10,000 | violating | 1,000 | 39,441.7 | 154.4 | 255.5× | 253.6 | 155.5× | 157.0 | 251.2× |
| dcat-ap | 10,000 | conforming | 0 | 32,144.0 | 364.4 | 88.2× | 682.7 | 47.1× | 358.2 | 89.7× |
| dcat-ap | 10,000 | violating | 1,200 | 31,721.1 | 403.6 | 78.6× † | 835.1 | 38.0× † | 427.8 | 74.2× † |
| core | 100,000 | conforming | 0 | 20,925.1 | 724.1 | 28.9× | 4,061.2 | 5.2× | 721.8 | 29.0× |
| core | 100,000 | violating | 10,000 | 23,547.1 | 1,345.3 | 17.5× † | 4,882.0 | 4.8× † | 1,368.1 | 17.2× † |
| nested | 100,000 | conforming | 0 | 35,306.5 | 812.2 | 43.5× | 5,094.1 | 6.9× | 811.1 | 43.5× |
| nested | 100,000 | violating | 16,000 | 36,024.5 | 1,881.7 | 19.1× † | 6,409.9 | 5.6× † | 1,910.0 | 18.9× † |
| paths | 100,000 | conforming | 0 | 18,102.1 | 2,493.7 | 7.3× | 4,338.8 | 4.2× | 2,435.0 | 7.4× |
| paths | 100,000 | violating | 33,996 | 22,787.1 | 4,609.5 | 4.9× † | 7,163.0 | 3.2× † | 4,385.6 | 5.2× † |
| logical | 100,000 | conforming | 0 | 22,208.0 | 466.3 | 47.6× | 2,343.3 | 9.5× | 491.8 | 45.2× |
| logical | 100,000 | violating | 10,000 | 23,626.9 | 1,054.8 | 22.4× | 3,127.6 | 7.6× | 1,186.8 | 19.9× |
| sparql | 100,000 | conforming | 0 | 420,483.2 | 1,195.5 | 351.7× | 3,144.7 | 133.7× | 1,149.0 | 365.9× |
| sparql | 100,000 | violating | 10,000 | 411,296.0 | 1,669.1 | 246.4× | 3,642.5 | 112.9× | 1,726.9 | 238.2× |
| dcat-ap | 100,000 | conforming | 0 | 307,648.8 | 3,957.8 | 77.7× | 8,157.8 | 37.7× | 3,510.2 | 87.6× |
| dcat-ap | 100,000 | violating | 12,000 | 314,094.4 | 4,176.0 | 75.2× † | 9,111.2 | 34.5× † | 3,992.1 | 78.7× † |

### Repeated calls at 100,000 nodes

Measured in CI on 28 December 2026 with rdflib-turbo 0.2.52 / pyshacl-turbo 0.10.43 /
owlrl-turbo 0.2.11: validating an unchanged real RDFLib graph again, against the drop-in
(aliases on) time. The target is at most 1.3×. Median CPU milliseconds of three samples;
every arm of a cell ran on one machine, but the cells and the two runs used different ones.
[Run 1](https://github.com/legra-ai/pyshacl-turbo/actions/runs/52320234439) covers all cells; [run 2](https://github.com/legra-ai/pyshacl-turbo/actions/runs/52320290533) repeats core, nested and paths.
The last column has the ratios of the two runs of 25 December 2026 with rdflib-turbo 0.2.32.

| Workload | Data | Run 1 drop-in | Run 1 repeated | × | Run 2 drop-in | Run 2 repeated | × | × with 0.2.32 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| core | conforming | 993.8 | 1,091.0 | 1.10 | 1,332.9 | 1,379.1 | 1.03 | 1.19 / 1.21 |
| core | violating | 1,952.0 | 2,122.1 | 1.09 | 2,406.4 | 2,410.2 | 1.00 | 1.09 / 1.12 |
| nested | conforming | 1,504.5 | 2,275.9 | 1.51 | 1,643.5 | 1,950.5 | 1.19 | 1.25 / 1.45 |
| nested | violating | 3,731.3 | 4,508.8 | 1.21 | 3,876.2 | 4,332.8 | 1.12 | 1.14 / 1.29 |
| paths | conforming | 1,224.0 | 1,442.1 | 1.18 | 1,660.5 | 1,909.9 | 1.15 | 1.31 / 1.19 |
| paths | violating | 4,550.8 | 7,794.5 | 1.71 | 6,150.6 | 8,801.9 | 1.43 | 1.66 / 1.57 |
| logical | conforming | 996.3 | 1,039.1 | 1.04 | — | — | — | 1.13 |
| logical | violating | 2,081.3 | 2,079.8 | 1.00 | — | — | — | 1.03 |
| sparql | conforming | 1,216.1 | 1,185.8 | 0.98 | — | — | — | 1.00 |
| sparql | violating | 2,052.1 | 2,015.0 | 0.98 | — | — | — | 0.97 |
| dcat-ap | conforming | 7,207.0 | 7,787.4 | 1.08 | — | — | — | 1.10 |
| dcat-ap | violating | 8,638.0 | 9,469.4 | 1.10 | — | — | — | 1.16 |

paths violating misses the target in both runs, nested conforming in one of two. The paths job of
run 1 is a second attempt: the first stopped before measuring, because its package index did not
list 0.2.52 yet. pySHACL was not run, so there is no parity check against it here; the reports of
all turbo arms were identical in every cell. All tables, samples and hosts:
[run 1](realistic-validation-ci-100k-2026-12-28.md)
([JSON](realistic-validation-ci-100k-2026-12-28.json)),
[run 2](realistic-validation-ci-100k-2026-12-28-repeat.md)
([JSON](realistic-validation-ci-100k-2026-12-28-repeat.json)),
[hosts](realistic-validation-ci-100k-2026-12-28-host.json).
With 0.2.32:
[run 1](realistic-validation-ci-100k-2026-12-25.md)
([JSON](realistic-validation-ci-100k-2026-12-25.json)),
[run 2](realistic-validation-ci-100k-2026-12-25-repeat.md)
([JSON](realistic-validation-ci-100k-2026-12-25-repeat.json)),
[hosts](realistic-validation-ci-100k-2026-12-25-host.json).

**Row order since 0.2.52.** The copy takes its rows subject by subject instead of in hash order.
The table above cannot show what that gives: many other changes were released since 0.2.32, and the
machines differ. [CI compared two builds](https://github.com/legra-ai/rdflib-turbo/pull/435) with and without the
change on one machine per cell (core, nested and paths). At 100,000 nodes repeated calls got 4–11%
faster and first calls 6–17%. That is less than the diagnosis below suggested for rows in document order.

**Causes with 0.2.32.** Separate CI runs on 25 December 2026 changed one property at a time
([samples](realistic-validation-copy-diagnosis-2026-12-25.json), 10 or 15 per variant;
[script](https://github.com/legra-ai/pyshacl-turbo/blob/4e04ef3/benchmarks/realistic/copy_reuse_diagnosis.py)).
Ratios are against the drop-in arm of the same job:

| Cell | Kept copy | Rows in document order | Hexadecimal blank-node ids | Both |
|---|---:|---:|---:|---:|
| core conforming | 1.33 | 1.04 | no blank nodes | — |
| paths conforming | 1.30 | 1.07 | not measured | — |
| nested conforming | 1.58 | 1.33 (collector off) | 1.36 | 1.00 |

- **Row order.** The copy was filled from a Python `set`, in hash order, so neighbouring
  records were far apart in the native store. A parsed graph is filled in document order.
- **Blank-node ids.** RDFLib's parser names blank nodes with 36 characters; rdflib-turbo's
  uses 32 hexadecimal digits. Renaming them so removes the rest of the nested gap.
- **Full garbage collections** explain paths violating. A report large enough to trigger one
  makes Python walk the whole RDFLib graph. Calls without one took 0.95–0.97× the drop-in
  time, calls with one 1.33–1.41×. A native graph next to an unrelated RDFLib graph of the
  same size shows the same jump. In conforming calls no collection runs, and the unrelated
  graph makes no difference.
- **The unchanged-graph check** takes 27–81 ms at this size.

### Change since 2026-12-18

CPU time per call and speedup over pySHACL, rdflib-turbo 0.2.7 + pyshacl-turbo 0.10.28 →
rdflib-turbo 0.2.13 + pyshacl-turbo 0.10.31. pySHACL was measured again in the new run, so the
speedup columns use each run's own reference.

| Workload | Nodes | Data | drop-in ms | × pySHACL | RDFLib Graph ms | × pySHACL | native Dataset ms | × pySHACL |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| core | 1,000 | conforming | 9.4 → 6.7 | 19.8× → 32.3× | 70.4 → 22.1 | 2.6× → 9.7× | 8.8 → 6.5 | 21.0× → 33.3× |
| core | 1,000 | violating | 14.8 → 11.8 | 13.3× → 17.6× † | 71.8 → 27.0 | 2.7× → 7.7× † | 14.9 → 11.7 | 13.1× → 17.8× † |
| nested | 1,000 | conforming | 11.5 → 7.6 | 27.9× → 44.2× | 53.2 → 27.4 | 6.0× → 12.3× | 11.1 → 7.7 | 28.9× → 43.5× |
| nested | 1,000 | violating | 22.6 → 16.1 | 15.4× → 23.2× † | 61.7 → 32.9 | 5.7× → 11.3× † | 22.7 → 16.5 | 15.4× → 22.6× † |
| paths | 1,000 | conforming | 20.9 → 11.9 | 6.9× → 12.4× | 43.7 → 21.6 | 3.3× → 6.8× | 20.2 → 12.3 | 7.1× → 12.0× |
| paths | 1,000 | violating | 31.0 → 21.6 | 5.2× → 7.4× † | 54.9 → 30.6 | 2.9× → 5.2× † | 31.1 → 21.4 | 5.2× → 7.5× † |
| logical | 1,000 | conforming | 6.9 → 4.9 | 30.3× → 41.4× | 88.4 → 12.7 | 2.3× → 15.9× | 7.0 → 4.7 | 29.8× → 43.2× |
| logical | 1,000 | violating | 11.1 → 9.8 | 19.2× → 22.5× | 93.3 → 16.8 | 2.3× → 13.1× | 11.3 → 9.6 | 18.9× → 23.0× |
| sparql | 1,000 | conforming | 23.9 → 11.0 | 153.0× → 352.8× | 34.9 → 16.7 | 104.7× → 231.8× | 24.1 → 11.1 | 151.6× → 348.4× |
| sparql | 1,000 | violating | 29.4 → 16.0 | 125.0× → 246.2× | 40.1 → 21.7 | 91.8× → 181.7× | 28.3 → 15.6 | 130.1× → 252.9× |
| dcat-ap | 1,000 | conforming | 56.7 → 41.3 | 52.8× → 70.9× | 681.9 → 58.3 | 4.4× → 50.2× | 61.4 → 49.2 | 48.7× → 59.5× |
| dcat-ap | 1,000 | violating | 63.4 → 51.7 | 46.6× → 61.5× † | 698.6 → 71.4 | 4.2× → 44.6× † | 66.6 → 56.7 | 44.4× → 56.1× † |
| core | 10,000 | conforming | 96.6 → 61.6 | 19.2× → 33.1× | 786.9 → 285.5 | 2.4× → 7.1× | 88.2 → 63.1 | 21.0× → 32.3× |
| core | 10,000 | violating | 145.7 → 103.1 | 13.5× → 20.4× † | 797.8 → 283.9 | 2.5× → 7.4× † | 146.8 → 115.1 | 13.4× → 18.3× † |
| nested | 10,000 | conforming | 120.6 → 70.3 | 27.2× → 46.4× | 630.8 → 321.4 | 5.2× → 10.1× | 107.8 → 71.0 | 30.4× → 45.9× |
| nested | 10,000 | violating | 232.4 → 154.3 | 14.9× → 22.7× † | 814.8 → 423.6 | 4.3× → 8.3× † | 236.2 → 157.6 | 14.7× → 22.2× † |
| paths | 10,000 | conforming | 300.6 → 171.8 | 5.4× → 9.2× | 678.3 → 302.1 | 2.4× → 5.3× | 329.2 → 166.2 | 5.0× → 9.5× |
| paths | 10,000 | violating | 477.1 → 308.3 | 3.9× → 6.1× † | 834.7 → 424.8 | 2.2× → 4.4× † | 500.1 → 302.7 | 3.7× → 6.2× † |
| logical | 10,000 | conforming | 71.2 → 45.0 | 29.8× → 45.5× | 945.9 → 150.2 | 2.2× → 13.6× | 68.0 → 44.8 | 31.2× → 45.7× |
| logical | 10,000 | violating | 113.9 → 90.0 | 20.0× → 24.6× | 1,063.5 → 202.1 | 2.1× → 10.9× | 115.6 → 93.2 | 19.7× → 23.7× |
| sparql | 10,000 | conforming | 254.0 → 104.1 | 158.9× → 373.4× | 434.0 → 195.5 | 93.0× → 198.8× | 233.2 → 102.8 | 173.0× → 378.0× |
| sparql | 10,000 | violating | 296.5 → 154.4 | 147.8× → 255.5× | 519.3 → 253.6 | 84.4× → 155.5× | 306.0 → 157.0 | 143.2× → 251.2× |
| dcat-ap | 10,000 | conforming | 592.7 → 364.4 | 58.5× → 88.2× | 8,444.9 → 682.7 | 4.1× → 47.1× | 536.2 → 358.2 | 64.6× → 89.7× |
| dcat-ap | 10,000 | violating | 659.1 → 403.6 | 53.9× → 78.6× † | 8,497.0 → 835.1 | 4.2× → 38.0× † | 682.3 → 427.8 | 52.1× → 74.2× † |
| core | 100,000 | conforming | 1,326.6 → 724.1 | 15.6× → 28.9× | 10,932.6 → 4,061.2 | 1.9× → 5.2× | 1,212.9 → 721.8 | 17.1× → 29.0× |
| core | 100,000 | violating | 2,179.0 → 1,345.3 | 10.5× → 17.5× † | 13,891.6 → 4,882.0 | 1.7× → 4.8× † | 2,116.2 → 1,368.1 | 10.8× → 17.2× † |
| nested | 100,000 | conforming | 1,479.2 → 812.2 | 26.1× → 43.5× | 13,528.3 → 5,094.1 | 2.9× → 6.9× | 1,435.9 → 811.1 | 26.9× → 43.5× |
| nested | 100,000 | violating | 3,350.7 → 1,881.7 | 11.8× → 19.1× † | 14,393.3 → 6,409.9 | 2.7× → 5.6× † | 3,148.6 → 1,910.0 | 12.5× → 18.9× † |
| paths | 100,000 | conforming | 5,076.0 → 2,493.7 | 4.1× → 7.3× | 12,205.0 → 4,338.8 | 1.7× → 4.2× | 5,212.3 → 2,435.0 | 4.0× → 7.4× |
| paths | 100,000 | violating | 7,371.4 → 4,609.5 | 3.4× → 4.9× † | 14,582.8 → 7,163.0 | 1.7× → 3.2× † | 7,580.5 → 4,385.6 | 3.3× → 5.2× † |
| logical | 100,000 | conforming | 893.2 → 466.3 | 29.0× → 47.6× | 12,807.1 → 2,343.3 | 2.0× → 9.5× | 804.4 → 491.8 | 32.2× → 45.2× |
| logical | 100,000 | violating | 1,517.2 → 1,054.8 | 18.3× → 22.4× | 13,063.8 → 3,127.6 | 2.1× → 7.6× | 1,448.3 → 1,186.8 | 19.2× → 19.9× |
| sparql | 100,000 | conforming | 2,501.3 → 1,195.5 | 180.7× → 351.7× | 5,456.8 → 3,144.7 | 82.8× → 133.7× | 2,464.4 → 1,149.0 | 183.4× → 365.9× |
| sparql | 100,000 | violating | 3,139.5 → 1,669.1 | 124.7× → 246.4× | 6,589.4 → 3,642.5 | 59.4× → 112.9× | 3,513.5 → 1,726.9 | 111.5× → 238.2× |
| dcat-ap | 100,000 | conforming | 5,881.3 → 3,957.8 | 52.1× → 77.7× | 76,780.5 → 8,157.8 | 4.0× → 37.7× | 5,503.6 → 3,510.2 | 55.7× → 87.6× |
| dcat-ap | 100,000 | violating | 6,317.4 → 4,176.0 | 52.8× → 75.2× † | 77,831.4 → 9,111.2 | 4.3× → 34.5× † | 6,192.4 → 3,992.1 | 53.9× → 78.7× † |

### Wall time per call (inflated by host load)

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 1,000 | conforming | 0 | 294.9 | 6.7 | 44.2× | 25.9 | 11.4× | 6.5 | 45.6× |
| core | 1,000 | violating | 100 | 248.1 | 11.8 | 21.0× † | 30.3 | 8.2× † | 11.7 | 21.3× † |
| nested | 1,000 | conforming | 0 | 401.2 | 7.6 | 52.7× | 27.4 | 14.6× | 7.7 | 51.8× |
| nested | 1,000 | violating | 160 | 380.6 | 16.1 | 23.7× † | 32.9 | 11.6× † | 16.5 | 23.0× † |
| paths | 1,000 | conforming | 0 | 147.6 | 11.9 | 12.4× | 21.6 | 6.8× | 12.3 | 12.0× |
| paths | 1,000 | violating | 196 | 160.0 | 21.6 | 7.4× † | 30.6 | 5.2× † | 21.4 | 7.5× † |
| logical | 1,000 | conforming | 0 | 202.2 | 4.9 | 41.3× | 12.7 | 15.9× | 4.7 | 43.2× |
| logical | 1,000 | violating | 100 | 221.8 | 10.1 | 22.0× | 16.8 | 13.2× | 9.6 | 23.0× |
| sparql | 1,000 | conforming | 0 | 3,866.0 | 11.0 | 352.9× | 16.7 | 231.9× | 11.1 | 348.2× |
| sparql | 1,000 | violating | 100 | 3,968.9 | 16.1 | 247.2× | 21.7 | 182.5× | 15.6 | 253.9× |
| dcat-ap | 1,000 | conforming | 0 | 2,927.8 | 41.3 | 71.0× | 58.5 | 50.1× | 52.7 | 55.6× |
| dcat-ap | 1,000 | violating | 120 | 3,706.1 | 60.1 | 61.6× † | 96.7 | 38.3× † | 72.4 | 51.2× † |
| core | 10,000 | conforming | 0 | 2,342.1 | 61.6 | 38.0× | 304.6 | 7.7× | 63.1 | 37.1× |
| core | 10,000 | violating | 1,000 | 2,280.8 | 103.2 | 22.1× † | 284.8 | 8.0× † | 120.0 | 19.0× † |
| nested | 10,000 | conforming | 0 | 3,260.0 | 70.3 | 46.4× | 321.5 | 10.1× | 71.1 | 45.9× |
| nested | 10,000 | violating | 1,600 | 3,512.9 | 154.4 | 22.8× † | 423.9 | 8.3× † | 157.6 | 22.3× † |
| paths | 10,000 | conforming | 0 | 1,587.4 | 171.8 | 9.2× | 302.2 | 5.3× | 166.2 | 9.5× |
| paths | 10,000 | violating | 2,889 | 1,889.9 | 308.4 | 6.1× † | 426.2 | 4.4× † | 303.1 | 6.2× † |
| logical | 10,000 | conforming | 0 | 2,050.5 | 45.1 | 45.5× | 150.3 | 13.6× | 44.8 | 45.8× |
| logical | 10,000 | violating | 1,000 | 2,213.0 | 90.9 | 24.3× | 202.4 | 10.9× | 93.7 | 23.6× |
| sparql | 10,000 | conforming | 0 | 40,387.4 | 104.1 | 388.0× | 195.6 | 206.5× | 103.4 | 390.5× |
| sparql | 10,000 | violating | 1,000 | 43,089.8 | 188.1 | 229.1× | 333.3 | 129.3× | 234.8 | 183.5× |
| dcat-ap | 10,000 | conforming | 0 | 39,117.9 | 535.8 | 73.0× | 792.4 | 49.4× | 366.6 | 106.7× |
| dcat-ap | 10,000 | violating | 1,200 | 48,042.8 | 464.9 | 103.3× † | 1,090.2 | 44.1× † | 491.1 | 97.8× † |
| core | 100,000 | conforming | 0 | 31,659.4 | 2,482.5 | 12.8× | 10,441.1 | 3.0× | 1,374.0 | 23.0× |
| core | 100,000 | violating | 10,000 | 59,476.2 | 3,586.7 | 16.6× † | 10,708.2 | 5.6× † | 2,935.3 | 20.3× † |
| nested | 100,000 | conforming | 0 | 47,534.9 | 1,642.7 | 28.9× | 11,536.7 | 4.1× | 1,220.7 | 38.9× |
| nested | 100,000 | violating | 16,000 | 36,522.0 | 2,580.4 | 14.2× † | 6,923.3 | 5.3× † | 2,803.6 | 13.0× † |
| paths | 100,000 | conforming | 0 | 18,140.8 | 2,507.0 | 7.2× | 4,367.2 | 4.2× | 2,449.0 | 7.4× |
| paths | 100,000 | violating | 33,996 | 23,501.3 | 5,947.8 | 4.0× † | 7,405.0 | 3.2× † | 4,638.9 | 5.1× † |
| logical | 100,000 | conforming | 0 | 23,823.6 | 466.6 | 51.1× | 2,348.1 | 10.1× | 615.9 | 38.7× |
| logical | 100,000 | violating | 10,000 | 24,924.2 | 1,241.0 | 20.1× | 4,310.9 | 5.8× | 1,843.7 | 13.5× |
| sparql | 100,000 | conforming | 0 | 542,403.1 | 1,525.8 | 355.5× | 6,119.6 | 88.6× | 1,337.8 | 405.4× |
| sparql | 100,000 | violating | 10,000 | 463,695.8 | 1,673.5 | 277.1× | 3,803.0 | 121.9× | 4,330.9 | 107.1× |
| dcat-ap | 100,000 | conforming | 0 | 312,789.5 | 4,318.3 | 72.4× | 8,158.2 | 38.3× | 3,523.9 | 88.8× |
| dcat-ap | 100,000 | violating | 12,000 | 324,586.6 | 4,179.9 | 77.7× † | 9,182.9 | 35.3× † | 3,992.2 | 81.3× † |

Observations:

- **drop-in = native Dataset.** With the aliases on, `rdflib.Graph` is rdflib-turbo's graph and
  validation runs on the same native store as an explicit `rdflib_turbo.Dataset`
  (median CPU times within 20% of each other in every row).
- **Weakest workload: paths** (4.9–12× drop-in, 3.2–6.8× on RDFLib graphs).
  `sh:zeroOrMorePath ex:reportsTo` with `sh:class` walks each person's management chain, so the
  work is many small index lookups, and each lookup still hashes and decodes its terms.
  The speedup falls as the graph and the chains grow.
- **Violating data gains less than conforming data.** Building the Python report graph is
  9–35% of a violating drop-in call at 10,000 nodes.
- **Real RDFLib graphs gain less than turbo graphs.** Each call copies the graph into the native
  store through RDFLib's Python iterator. At 100,000 nodes this input also peaks at 1.1–1.6× pySHACL's
  whole-process memory; the drop-in input peaks at 0.4–0.8×.
- **Message wording is the only report difference.** In this run two `sh:resultMessage` texts
  differed. pySHACL lists `sh:in` members in Python `set` order, which changes with
  `PYTHONHASHSEED`, so the order can differ in any run (core, nested, paths). In DCAT-AP, whose
  shapes graph binds SHACL to `shacl:`, pySHACL writes `Value is not of Node Kind
  shacl:BlankNodeOrIRI` and turbo wrote `… sh:BlankNodeOrIRI`; rdflib-turbo 0.2.23 binds the
  `sh` default as pySHACL does, and the re-measurement above has complete DCAT-AP equality. The
  logical workload, † in the earlier run, now has complete equality.
- **The one-constraint comparison** in the [README](../README.md#one-small-constraint) is a
  different case on a different machine (GitHub-hosted Ubuntu, rdflib-turbo 0.2.17, pyshacl-turbo
  0.10.33): 2.6–4.3× with the drop-in aliases on, 1.4–1.7× when turbo copies a graph from the
  original RDFLib on every call. It was not measured here.

## Where turbo's time goes

### Python phases (10,000 nodes, wall time)

Measured 2026-12-21 on the versions of the results above.

| Workload | Data | Input | total ms | input conversion | shape prep | shape compile | engine + glue | report decode (Python) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| core | conforming | drop-in | 64.4 | 0.0 (0%) | 0.0 (0%) | 0.4 (1%) | 63.8 (99%) | 0.1 (0%) |
| core | conforming | RDFLib Graph | 263.4 | 172.5 (66%) | 0.0 (0%) | 0.2 (0%) | 90.5 (34%) | 0.1 (0%) |
| core | conforming | native Dataset | 63.3 | 0.0 (0%) | 0.0 (0%) | 0.4 (1%) | 62.7 (99%) | 0.1 (0%) |
| core | violating | drop-in | 111.4 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 78.8 (71%) | 32.1 (29%) |
| core | violating | RDFLib Graph | 326.1 | 182.9 (56%) | 0.0 (0%) | 0.2 (0%) | 111.6 (34%) | 31.4 (10%) |
| core | violating | native Dataset | 114.2 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 81.8 (72%) | 31.9 (28%) |
| nested | conforming | drop-in | 77.0 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 76.5 (99%) | 0.1 (0%) |
| nested | conforming | RDFLib Graph | 375.0 | 233.3 (62%) | 0.0 (0%) | 0.2 (0%) | 141.1 (38%) | 0.4 (0%) |
| nested | conforming | native Dataset | 79.8 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 79.2 (99%) | 0.1 (0%) |
| nested | violating | drop-in | 169.3 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 110.0 (65%) | 58.8 (35%) |
| nested | violating | RDFLib Graph | 477.7 | 237.8 (50%) | 0.1 (0%) | 0.2 (0%) | 180.4 (38%) | 59.3 (12%) |
| nested | violating | native Dataset | 168.1 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 109.2 (65%) | 58.5 (35%) |
| paths | conforming | drop-in | 205.4 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 205.0 (100%) | 0.1 (0%) |
| paths | conforming | RDFLib Graph | 333.9 | 109.9 (33%) | 0.0 (0%) | 0.1 (0%) | 223.6 (67%) | 0.2 (0%) |
| paths | conforming | native Dataset | 200.2 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 199.8 (100%) | 0.1 (0%) |
| paths | violating | drop-in | 317.0 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 225.2 (71%) | 91.6 (29%) |
| paths | violating | RDFLib Graph | 466.9 | 114.1 (24%) | 0.0 (0%) | 0.1 (0%) | 258.8 (55%) | 93.8 (20%) |
| paths | violating | native Dataset | 340.8 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 236.7 (69%) | 103.9 (30%) |
| logical | conforming | drop-in | 49.2 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 48.8 (99%) | 0.1 (0%) |
| logical | conforming | RDFLib Graph | 171.5 | 103.0 (60%) | 0.0 (0%) | 0.1 (0%) | 68.1 (40%) | 0.1 (0%) |
| logical | conforming | native Dataset | 47.9 | 0.0 (0%) | 0.0 (0%) | 0.3 (1%) | 47.4 (99%) | 0.1 (0%) |
| logical | violating | drop-in | 92.3 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 63.0 (68%) | 29.0 (31%) |
| logical | violating | RDFLib Graph | 217.8 | 101.5 (47%) | 0.0 (0%) | 0.1 (0%) | 86.3 (40%) | 29.8 (14%) |
| logical | violating | native Dataset | 93.0 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 63.2 (68%) | 29.4 (32%) |
| sparql | conforming | drop-in | 106.5 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 106.1 (100%) | 0.1 (0%) |
| sparql | conforming | RDFLib Graph | 211.3 | 86.4 (41%) | 0.0 (0%) | 0.1 (0%) | 124.7 (59%) | 0.1 (0%) |
| sparql | conforming | native Dataset | 108.8 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 108.5 (100%) | 0.1 (0%) |
| sparql | violating | drop-in | 155.2 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 122.8 (79%) | 32.1 (21%) |
| sparql | violating | RDFLib Graph | 259.0 | 89.2 (34%) | 0.0 (0%) | 0.1 (0%) | 137.7 (53%) | 32.0 (12%) |
| sparql | violating | native Dataset | 150.4 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 119.4 (79%) | 30.7 (20%) |
| dcat-ap | conforming | drop-in | 362.0 | 0.0 (0%) | 0.0 (0%) | 9.9 (3%) | 351.9 (97%) | 0.1 (0%) |
| dcat-ap | conforming | RDFLib Graph | 693.4 | 287.0 (41%) | 0.0 (0%) | 4.5 (1%) | 401.8 (58%) | 0.1 (0%) |
| dcat-ap | conforming | native Dataset | 367.9 | 0.0 (0%) | 0.0 (0%) | 14.5 (4%) | 353.3 (96%) | 0.1 (0%) |
| dcat-ap | violating | drop-in | 416.3 | 0.0 (0%) | 0.0 (0%) | 9.4 (2%) | 368.6 (89%) | 38.2 (9%) |
| dcat-ap | violating | RDFLib Graph | 763.0 | 298.8 (39%) | 0.0 (0%) | 4.3 (1%) | 421.4 (55%) | 38.4 (5%) |
| dcat-ap | violating | native Dataset | 422.4 | 0.0 (0%) | 0.0 (0%) | 14.6 (3%) | 371.2 (88%) | 36.7 (9%) |

- **Shape compilation is negligible** for the small shape sets and 4–15 ms for DCAT-AP.
- **Report decode** (native report → RDFLib `Memory` graph) runs only in proportion to the results.
- **RDFLib Graph input** pays the Python copy of the input once per call. The live
  `graph.objects(s, p)` callbacks, 91% of the earlier DCAT-AP call, are gone for an exact
  `rdflib.Graph` on the stock `Memory` store; subclasses and custom stores keep the live route.

### Native engine, 2026-12-18 profile (samply, share of samples inside `validate_store`, 10,000 nodes)

This profile was taken on **rdflib-turbo 0.2.7**, before the changes listed under
[Optimization opportunities](#optimization-opportunities-and-their-status). It explains why they were
chosen; it does not describe 0.2.13, which has not been profiled for this document.

Mechanism (inclusive share of samples whose stack contains the frame):

| Frame on stack | core c | core v | nested c | paths c | logical c | sparql c | dcat-ap c | dcat-ap v | core v (drop-in) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pattern setup (GeneralizedQuadIter::new) |19%|15%|26%|15%|20%|7%|25%|25%|18%|
| string hashing (StrHash::new) |3%|1%|2%|2%|2%|1%|7%|6%|2%|
| interner lookups |5%|5%|1%|1%|4%|0%|6%|5%|2%|
| term decode |12%|13%|14%|10%|12%|5%|8%|8%|11%|
| sort by rendered string |2%|1%|1%|18%|0%|0%|9%|8%|2%|
| empty rule-delta probe |11%|8%|8%|4%|9%|2%|11%|10%|3%|
| report write_result |0%|24%|0%|0%|0%|0%|0%|4%|20%|
| report text Display |0%|11%|0%|0%|0%|0%|0%|0%|5%|
| SPARQL Timer (xsd DateTime) |0%|0%|0%|0%|0%|24%|0%|0%|0%|
| SPARQL evaluator rebuild |0%|0%|0%|0%|0%|13%|0%|0%|0%|
| malloc |19%|21%|15%|25%|24%|17%|22%|22%|20%|
| clock (mach_absolute_time) |1%|1%|1%|1%|3%|1%|3%|3%|0%|

Reading the stacks (0.2.7):

- Every property-shape value read is `Evaluation::values` →
  `ObservedValues::predicate` → `UnionGraph<RuleDelta<CommittedGraph>>::matching_quads` →
  oxigraph `GeneralizedQuadIter::new` (encode the focus and predicate *strings* again:
  `StrHash::new` + `Interner::get` via a SipHash `DashMap`) → `MemoryStorageReader::quads_for_pattern`
  → `decode_term` (`get_str`, allocate a `String` per returned term) → `sort_by_key(ToString::to_string)`
  (`observed_values.rs:103`, `path.rs:146`) which renders every value to a fresh string to sort it.
- `Path::Predicate` reads are never cached (only complex paths are, `execute/evaluation.rs:48`).
  DCAT-AP evaluates 74 property shapes over 36 distinct paths for each `dcat:Dataset`; each is
  a separate index lookup with its own encode/decode, though a dataset has ~8 predicates.
- `CompiledShapes::validate_store` always wraps the store in `RuleDelta` + `UnionGraph`
  (`execute/backend.rs:58`), so each lookup also probes the (empty, shapes have no rules)
  delta `oxrdf::Dataset` — 2–12% of samples.
- Report assembly (`write_result`, 20–24% of a violating core call) inserts each result triple
  into a fully indexed `oxrdf::Dataset` (`insert_encoded`, 6 B-tree indexes) and renders the
  text report eagerly (`display::Display`, 5–11%), then `ReportTerms::encode` serialises it
  for Python, which rebuilds it as an RDFLib `Memory` graph.
- SPARQL constraints: `spareval::PreparedQuery::evaluate` is called per focus node; inside it
  `Timer::now`/`Timer::elapsed` (planning timer, `vendor/spareval-0.2.9/src/lib.rs:821/895`,
  `eval.rs:5326`) take 24% of samples — `DateTime::now()` builds an `xsd:dateTime` through
  `date_time_plus_duration` (32.7% *self* time) even though no explanation is requested;
  `QueryEvaluator::simple_evaluator` rebuilds the evaluator tree per focus node (13%).
- The engine is single-threaded: in every unloaded row CPU time equals wall time.

## Optimization opportunities and their status

Ranked from the 0.2.7 profile. "Done" items are in rdflib-turbo 0.2.13; their combined effect is
the change table above.

| # | Opportunity | Status |
|---|---|---|
| 1 | Validate an exact RDFLib `Memory` graph from the copy already made instead of calling back into Python | Done, [#361](https://github.com/legra-ai/rdflib-turbo/pull/361) |
| 2 | Read or cache each focus node's predicate values once | Tried and dropped: a value cache made calls slower or no faster |
| 3 | Evaluate on encoded ids and decode only for the report | Open; needs a redesign of the graph-read boundary and the store interface |
| 4 | Do not render values repeatedly to sort them | Done, [#363](https://github.com/legra-ai/rdflib-turbo/pull/363) |
| 5 | Skip the empty rule delta and the default-graph union rereads | Done, [#362](https://github.com/legra-ai/rdflib-turbo/pull/362), [#364](https://github.com/legra-ai/rdflib-turbo/pull/364) |
| 6 | SPARQL constraints: no planning clock per execution; reuse the evaluator | Clock done, [#365](https://github.com/legra-ai/rdflib-turbo/pull/365); evaluator reuse open |
| 7 | Cheaper report path | Native assembly done, [#366](https://github.com/legra-ai/rdflib-turbo/pull/366); the Python report graph is still built result by result |
| 8 | Evaluate focus nodes in parallel | Open; lowers wall time, not CPU time |
| 9 | Avoid the per-call copy of a real RDFLib graph | Not possible safely without mutation tracking; use the aliases or a turbo graph |

## Appendix: reproduce

```sh
# Headline matrix (creates two isolated published-wheel uv environments).
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --output benchmark-artifacts/realistic.json
# Python phase boundaries for the turbo arms.
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --nodes 10000 --arms dropin rdflib-graph native --phases \
  --output benchmark-artifacts/realistic-phases.json
# Rerun noisy arms, pool rounds, and compare two reports.
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --noisy 1.15 --output benchmark-artifacts/round-1.json
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --pool benchmark-artifacts/round-1.json benchmark-artifacts/round-2.json \
  --output benchmark-artifacts/pooled.json
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --compare benchmarks/realistic-validation-2026-12-18.json benchmark-artifacts/pooled.json
# Re-render the Markdown tables of a JSON report.
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --render benchmark-artifacts/realistic.json
```

Native profiles: build rdflib-turbo 0.2.7 (`4b0de35`) with
`CARGO_PROFILE_RELEASE_STRIP=none CARGO_PROFILE_RELEASE_DEBUG=line-tables-only maturin build --release`
into a separate target directory, install it next to pyshacl-turbo 0.10.28, and run
`samply record --save-only --unstable-presymbolicate -- python -I benchmarks/realistic/profile_driver.py <workload> 10000 <c|v> native 5`
(`benchmarks/realistic/profile_driver.py` parses outside the loop and calls `validate` five
times), then `python3 benchmarks/realistic/samply_attribution.py <profile.json.gz>...` prints
the frame table above.
