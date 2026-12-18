# Realistic validation workloads: pySHACL 0.40.2 vs pyshacl-turbo

Measured 2026-12-18 on an Apple M3 Max (16 cores, 128 GiB), macOS 27.0.1 arm64,
CPython 3.13.18, by `benchmarks/realistic_validation.py` (raw samples, phase
timings and identities in [realistic-validation-2026-12-18.json](realistic-validation-2026-12-18.json)).

| Arm | Environment | Code under test |
|---|---|---|
| pySHACL (reference) | rdflib 7.6.0, pyshacl 0.40.2, owlrl 7.6.2 | `pyshacl.validate(rdflib.Graph, shacl_graph=rdflib.Graph)` |
| drop-in | rdflib-turbo 0.2.7, pyshacl-turbo 0.10.28, owlrl-turbo 0.2.1, rdflib 7.6.0; aliases on (default) | the *same unchanged* pySHACL user code: `import rdflib` is rdflib-turbo, `import pyshacl` is `pyshacl_turbo.compat` |
| RDFLib Graph | same wheels, `TURBO_ALIAS=0` | `pyshacl_turbo.validate(real rdflib.Graph, …)` |
| native Dataset | same wheels, `TURBO_ALIAS=0` | `pyshacl_turbo.validate(rdflib_turbo.Dataset, …)` |

## Bottom line

- On realistic shape sets, unchanged pySHACL user code with the aliases on (drop-in) is
  **10–58× faster than pySHACL** on core, nested, logical and DCAT-AP shapes,
  **3.4–6.9×** on property-path shapes and **125–181×** on SPARQL constraints (CPU time per
  call, 1,000–100,000 nodes), with every report graph equal to pySHACL's apart from the wording of some
  `sh:resultMessage` literals (marked † below; see Parity). The
  1.4–1.6× (published phase table) and 3.5× (drop-in) figures come from a one-constraint
  shape, where fixed per-call costs and the per-result report path dominate.
- With real (non-turbo) RDFLib graphs turbo is only **1.7–6× faster** (59–105× on SPARQL) because the
  native engine calls `graph.objects(s, p)` back into Python for *every* (focus, predicate) it
  reads, on top of copying the whole input graph each call. On DCAT-AP that callback traffic is
  91% of the call (24 s of 26.6 s at 10,000 datasets). This is the single largest gap.
- In the engine itself, 15–26% of samples set up an index lookup (hashing and interning IRI
  strings per lookup), 8–14% decode ids back to strings, 15–25% are `malloc`, and 2–11% probe
  an *empty* rule-delta dataset. Value/path lookups are 55–79% of engine time on every Core
  workload; the constraint checks themselves are 3–25%.
- On SPARQL constraints 24% of engine time is spareval's planning `Timer`, which computes
  `xsd:dateTime` arithmetic on every query execution, and 13% rebuilds the evaluator per focus node.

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
  as in ordinary pySHACL user code. One warm-up call, then 5 (1,000), 3 (10,000) or 1 (100,000)
  retained samples; arm order is shuffled per cell.
- **Parity.** The first call's report is reduced to `conforms`, the number of
  `sh:ValidationResult`s and an isomorphism-invariant digest of the complete report graph
  (blank-node colour refinement; RDFLib's canonicaliser is super-linear on reports whose focus
  nodes are blank nodes). A ratio without a mark has **complete report-graph equality** with
  pySHACL. `†` marks cells whose report graph is equal to pySHACL's except for
  `sh:resultMessage` literals (the "structure" digest); no cell differed beyond messages.
- **Host load.** The machine was shared with other agents' Rust builds; the load average rose
  from ~13 to 70–120 during the run. Wall times above 1,000 nodes are therefore inflated
  and noisy (a 100,000-node native call measured 29 s wall for 5.2 s CPU). Both engines run
  single-threaded (CPU = wall in the unloaded 1,000-node rows), so **CPU time per call is the
  headline metric**; wall-clock tables follow for completeness.
- The timed runs used this harness before non-measuring edits (Ruff formatting, Markdown rendering and
  `--render`, an explicit `check=False`, a per-worker load-average field); `harness_sha256` in
  the JSON identifies the timed revision. The dcat-ap 100,000-node cells ran in a second,
  concurrent driver to shorten the run (noted in the JSON).
- Phase timings (`--phases`) wrap pyshacl-turbo's Python phase boundaries
  (`_input` = input conversion, `_prepare_public_shapes`, `_compile_for_data`,
  `report_decode.decode_report`); the remainder is the native call plus glue. Native profiles
  were taken with samply 0.13.1 (1 kHz) on rdflib-turbo 0.2.7 rebuilt from its release commit
  `4b0de35` with line tables and symbols (otherwise the release profile), five calls per
  profile, attributed by stack frame with `benchmarks/realistic/samply_attribution.py`.

## Results

`†` = report graph equal to pySHACL's except `sh:resultMessage` wording; no mark = complete report-graph equality; `×` = pySHACL time / turbo time.

### CPU time per call (headline)

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 1,000 | conforming | 0 | 184.9 | 9.4 | 19.8× | 70.4 | 2.6× | 8.8 | 21.0× |
| core | 1,000 | violating | 100 | 195.9 | 14.8 | 13.3× † | 71.8 | 2.7× † | 14.9 | 13.1× † |
| nested | 1,000 | conforming | 0 | 320.5 | 11.5 | 27.9× | 53.2 | 6.0× | 11.1 | 28.9× |
| nested | 1,000 | violating | 160 | 349.0 | 22.6 | 15.4× † | 61.7 | 5.7× † | 22.7 | 15.4× † |
| paths | 1,000 | conforming | 0 | 144.5 | 20.9 | 6.9× | 43.7 | 3.3× | 20.2 | 7.1× |
| paths | 1,000 | violating | 196 | 160.6 | 31.0 | 5.2× † | 54.9 | 2.9× † | 31.1 | 5.2× † |
| logical | 1,000 | conforming | 0 | 207.6 | 6.9 | 30.3× | 88.4 | 2.3× | 7.0 | 29.8× |
| logical | 1,000 | violating | 100 | 212.4 | 11.1 | 19.2× † | 93.3 | 2.3× † | 11.3 | 18.9× † |
| sparql | 1,000 | conforming | 0 | 3,659.5 | 23.9 | 153.0× | 34.9 | 104.7× | 24.1 | 151.6× |
| sparql | 1,000 | violating | 100 | 3,678.8 | 29.4 | 125.0× | 40.1 | 91.8× | 28.3 | 130.1× |
| dcat-ap | 1,000 | conforming | 0 | 2,994.7 | 56.7 | 52.8× | 681.9 | 4.4× | 61.4 | 48.7× |
| dcat-ap | 1,000 | violating | 120 | 2,953.7 | 63.4 | 46.6× † | 698.6 | 4.2× † | 66.6 | 44.4× † |
| core | 10,000 | conforming | 0 | 1,852.4 | 96.6 | 19.2× | 786.9 | 2.4× | 88.2 | 21.0× |
| core | 10,000 | violating | 1,000 | 1,974.0 | 145.7 | 13.5× † | 797.8 | 2.5× † | 146.8 | 13.4× † |
| nested | 10,000 | conforming | 0 | 3,282.3 | 120.6 | 27.2× | 630.8 | 5.2× | 107.8 | 30.4× |
| nested | 10,000 | violating | 1,600 | 3,468.4 | 232.4 | 14.9× † | 814.8 | 4.3× † | 236.2 | 14.7× † |
| paths | 10,000 | conforming | 0 | 1,636.7 | 300.6 | 5.4× | 678.3 | 2.4× | 329.2 | 5.0× |
| paths | 10,000 | violating | 2,889 | 1,874.7 | 477.1 | 3.9× † | 834.7 | 2.2× † | 500.1 | 3.7× † |
| logical | 10,000 | conforming | 0 | 2,123.9 | 71.2 | 29.8× | 945.9 | 2.2× | 68.0 | 31.2× |
| logical | 10,000 | violating | 1,000 | 2,277.8 | 113.9 | 20.0× † | 1,063.5 | 2.1× † | 115.6 | 19.7× † |
| sparql | 10,000 | conforming | 0 | 40,345.5 | 254.0 | 158.9× | 434.0 | 93.0× | 233.2 | 173.0× |
| sparql | 10,000 | violating | 1,000 | 43,833.2 | 296.5 | 147.8× | 519.3 | 84.4× | 306.0 | 143.2× |
| dcat-ap | 10,000 | conforming | 0 | 34,652.0 | 592.7 | 58.5× | 8,444.9 | 4.1× | 536.2 | 64.6× |
| dcat-ap | 10,000 | violating | 1,200 | 35,539.9 | 659.1 | 53.9× † | 8,497.0 | 4.2× † | 682.3 | 52.1× † |
| core | 100,000 | conforming | 0 | 20,756.2 | 1,326.6 | 15.6× | 10,932.6 | 1.9× | 1,212.9 | 17.1× |
| core | 100,000 | violating | 10,000 | 22,921.5 | 2,179.0 | 10.5× † | 13,891.6 | 1.7× † | 2,116.2 | 10.8× † |
| nested | 100,000 | conforming | 0 | 38,662.5 | 1,479.2 | 26.1× | 13,528.3 | 2.9× | 1,435.9 | 26.9× |
| nested | 100,000 | violating | 16,000 | 39,386.4 | 3,350.7 | 11.8× † | 14,393.3 | 2.7× † | 3,148.6 | 12.5× † |
| paths | 100,000 | conforming | 0 | 20,713.1 | 5,076.0 | 4.1× | 12,205.0 | 1.7× | 5,212.3 | 4.0× |
| paths | 100,000 | violating | 33,996 | 25,016.9 | 7,371.4 | 3.4× † | 14,582.8 | 1.7× † | 7,580.5 | 3.3× † |
| logical | 100,000 | conforming | 0 | 25,868.8 | 893.2 | 29.0× | 12,807.1 | 2.0× | 804.4 | 32.2× |
| logical | 100,000 | violating | 10,000 | 27,840.8 | 1,517.2 | 18.3× † | 13,063.8 | 2.1× † | 1,448.3 | 19.2× † |
| sparql | 100,000 | conforming | 0 | 451,970.0 | 2,501.3 | 180.7× | 5,456.8 | 82.8× | 2,464.4 | 183.4× |
| sparql | 100,000 | violating | 10,000 | 391,639.7 | 3,139.5 | 124.7× | 6,589.4 | 59.4× | 3,513.5 | 111.5× |
| dcat-ap | 100,000 | conforming | 0 | 306,276.3 | 5,881.3 | 52.1× | 76,780.5 | 4.0× | 5,503.6 | 55.7× |
| dcat-ap | 100,000 | violating | 12,000 | 333,734.6 | 6,317.4 | 52.8× † | 77,831.4 | 4.3× † | 6,192.4 | 53.9× † |

### Wall time per call (inflated by host load above 1,000 nodes)

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 1,000 | conforming | 0 | 185.1 | 9.4 | 19.8× | 70.9 | 2.6× | 8.8 | 21.0× |
| core | 1,000 | violating | 100 | 195.9 | 14.8 | 13.3× † | 71.8 | 2.7× † | 14.9 | 13.1× † |
| nested | 1,000 | conforming | 0 | 320.5 | 11.5 | 27.9× | 53.2 | 6.0× | 11.1 | 28.9× |
| nested | 1,000 | violating | 160 | 349.0 | 22.6 | 15.4× † | 61.7 | 5.7× † | 22.7 | 15.4× † |
| paths | 1,000 | conforming | 0 | 144.6 | 20.9 | 6.9× | 43.7 | 3.3× | 20.3 | 7.1× |
| paths | 1,000 | violating | 196 | 160.8 | 31.0 | 5.2× † | 55.0 | 2.9× † | 31.2 | 5.2× † |
| logical | 1,000 | conforming | 0 | 208.3 | 6.9 | 30.4× | 88.5 | 2.4× | 7.0 | 29.9× |
| logical | 1,000 | violating | 100 | 212.9 | 11.1 | 19.3× † | 93.4 | 2.3× † | 11.3 | 18.9× † |
| sparql | 1,000 | conforming | 0 | 3,660.1 | 23.9 | 152.9× | 35.0 | 104.7× | 24.2 | 151.4× |
| sparql | 1,000 | violating | 100 | 3,679.3 | 29.4 | 125.0× | 40.1 | 91.8× | 28.3 | 130.1× |
| dcat-ap | 1,000 | conforming | 0 | 2,996.4 | 56.7 | 52.8× | 682.1 | 4.4× | 61.5 | 48.7× |
| dcat-ap | 1,000 | violating | 120 | 2,955.6 | 63.4 | 46.6× † | 698.9 | 4.2× † | 66.6 | 44.4× † |
| core | 10,000 | conforming | 0 | 1,852.7 | 96.7 | 19.2× | 793.9 | 2.3× | 88.2 | 21.0× |
| core | 10,000 | violating | 1,000 | 1,974.5 | 145.7 | 13.5× † | 797.9 | 2.5× † | 146.8 | 13.4× † |
| nested | 10,000 | conforming | 0 | 3,282.7 | 120.6 | 27.2× | 630.8 | 5.2× | 107.8 | 30.5× |
| nested | 10,000 | violating | 1,600 | 3,468.8 | 232.4 | 14.9× † | 815.0 | 4.3× † | 236.2 | 14.7× † |
| paths | 10,000 | conforming | 0 | 1,641.0 | 300.6 | 5.5× | 679.2 | 2.4× | 333.3 | 4.9× |
| paths | 10,000 | violating | 2,889 | 1,881.1 | 478.3 | 3.9× † | 835.8 | 2.3× † | 549.8 | 3.4× † |
| logical | 10,000 | conforming | 0 | 2,126.5 | 71.3 | 29.8× | 947.3 | 2.2× | 68.1 | 31.2× |
| logical | 10,000 | violating | 1,000 | 2,283.3 | 114.1 | 20.0× † | 1,217.3 | 1.9× † | 115.7 | 19.7× † |
| sparql | 10,000 | conforming | 0 | 58,962.0 | 311.8 | 189.1× | 434.6 | 135.7× | 233.4 | 252.6× |
| sparql | 10,000 | violating | 1,000 | 112,177.5 | 301.3 | 372.3× | 1,103.1 | 101.7× | 688.5 | 162.9× |
| dcat-ap | 10,000 | conforming | 0 | 116,036.4 | 2,694.1 | 43.1× | 20,187.8 | 5.7× | 536.8 | 216.1× |
| dcat-ap | 10,000 | violating | 1,200 | 102,863.4 | 1,557.1 | 66.1× † | 35,847.7 | 2.9× † | 3,218.6 | 32.0× † |
| core | 100,000 | conforming | 0 | 37,661.9 | 4,401.3 | 8.6× | 12,751.4 | 3.0× | 3,463.2 | 10.9× |
| core | 100,000 | violating | 10,000 | 74,785.1 | 6,147.0 | 12.2× † | 63,684.2 | 1.2× † | 4,419.8 | 16.9× † |
| nested | 100,000 | conforming | 0 | 79,890.5 | 1,530.0 | 52.2× | 27,517.6 | 2.9× | 1,513.1 | 52.8× |
| nested | 100,000 | violating | 16,000 | 64,213.0 | 9,715.6 | 6.6× † | 18,809.3 | 3.4× † | 3,368.0 | 19.1× † |
| paths | 100,000 | conforming | 0 | 31,737.8 | 9,695.1 | 3.3× | 15,393.8 | 2.1× | 29,117.7 | 1.1× |
| paths | 100,000 | violating | 33,996 | 71,675.9 | 15,232.4 | 4.7× † | 25,444.1 | 2.8× † | 28,973.6 | 2.5× † |
| logical | 100,000 | conforming | 0 | 76,585.3 | 3,864.6 | 19.8× | 31,873.4 | 2.4× | 3,831.2 | 20.0× |
| logical | 100,000 | violating | 10,000 | 122,309.7 | 4,416.8 | 27.7× † | 34,306.8 | 3.6× † | 4,442.3 | 27.5× † |
| sparql | 100,000 | conforming | 0 | 1,462,965.7 | 2,523.9 | 579.7× | 6,085.2 | 240.4× | 2,554.5 | 572.7× |
| sparql | 100,000 | violating | 10,000 | 418,662.9 | 3,153.0 | 132.8× | 6,877.4 | 60.9× | 5,323.0 | 78.7× |
| dcat-ap | 100,000 | conforming | 0 | 310,399.0 | 6,283.7 | 49.4× | 84,285.9 | 3.7× | 5,508.0 | 56.4× |
| dcat-ap | 100,000 | violating | 12,000 | 480,219.5 | 6,322.2 | 76.0× † | 91,079.0 | 5.3× † | 6,200.7 | 77.4× † |

Observations:

- **drop-in = native Dataset.** With the aliases on, `rdflib.Graph` is rdflib-turbo's graph and
  validation runs on the same native store as an explicit `rdflib_turbo.Dataset`
  (CPU times within 12% of each other in every row).
- **Weakest workload: paths (3.3–7×).** `sh:zeroOrMorePath ex:reportsTo` with `sh:class`
  walks each person's management chain; 70% of engine samples are path lookups and 25%
  `sh:class` checks, and 18% of samples render terms to strings only to sort them (see below).
- **Message wording is the only report difference.** pySHACL-specific `sh:resultMessage`
  texts differ for `sh:in`, `sh:or`/`sh:and`/`sh:xone`/`sh:not` and `sh:nodeKind` when the
  shapes graph binds SHACL to a prefix other than `sh:` (DCAT-AP uses `shacl:`), e.g.
  pySHACL `Value ex:FR not in list ['ex:NL', 'ex:BE', 'ex:DE']` vs turbo
  `InConstraintComponent violated at [ ex:country ex:FR ; … ]`, pySHACL
  `Value is not of Node Kind shacl:BlankNodeOrIRI` vs turbo `… sh:BlankNodeOrIRI`. pySHACL's own
  `sh:in` message lists the members in Python `set` order, which changes with `PYTHONHASHSEED`.
  This is a compatibility gap to close separately; it does not affect timing.
- **Why the published one-constraint comparison is 1.4–1.6×.** That case (one property shape,
  `sh:minCount`/`sh:maxCount`, 10% violations) passes a real RDFLib graph, so it pays the
  per-call input copy and the live callbacks of opportunity 1, and its engine work per node is
  tiny compared with turning 1,000 results into an RDFLib report (opportunity 7).

## Where turbo's time goes

### Python phases (10,000 nodes, median of 3 calls, CPU-loaded host; shares are the robust part)

| Workload | Data | Arm | total ms | input conversion | shape prep | shape compile | engine + glue | report decode (Python) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| core | conforming | dropin | 256.0 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 255.4 (100%) | 0.1 (0%) |
| core | conforming | rdflib-graph | 2028.1 | 972.1 (48%) | 0.0 (0%) | 0.2 (0%) | 1055.7 (52%) | 0.1 (0%) |
| core | conforming | native | 251.6 | 0.0 (0%) | 0.0 (0%) | 0.5 (0%) | 251.0 (100%) | 0.1 (0%) |
| core | violating | dropin | 316.0 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 283.8 (90%) | 31.8 (10%) |
| core | violating | rdflib-graph | 1803.4 | 701.1 (39%) | 0.1 (0%) | 0.2 (0%) | 1035.7 (57%) | 66.3 (4%) |
| core | violating | native | 229.5 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 196.8 (86%) | 32.2 (14%) |
| nested | conforming | dropin | 246.6 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 246.1 (100%) | 0.2 (0%) |
| nested | conforming | rdflib-graph | 2011.1 | 1249.8 (62%) | 0.0 (0%) | 0.2 (0%) | 760.5 (38%) | 0.7 (0%) |
| nested | conforming | native | 190.6 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 190.0 (100%) | 0.1 (0%) |
| nested | violating | dropin | 524.4 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 334.1 (64%) | 189.9 (36%) |
| nested | violating | rdflib-graph | 2123.4 | 1081.7 (51%) | 0.0 (0%) | 0.2 (0%) | 925.5 (44%) | 116.0 (5%) |
| nested | violating | native | 514.9 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 415.3 (81%) | 99.3 (19%) |
| paths | conforming | dropin | 804.7 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 804.3 (100%) | 0.2 (0%) |
| paths | conforming | rdflib-graph | 1710.6 | 554.4 (32%) | 0.0 (0%) | 0.1 (0%) | 1155.8 (68%) | 0.2 (0%) |
| paths | conforming | native | 1492.3 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 1491.9 (100%) | 0.1 (0%) |
| paths | violating | dropin | 918.5 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 768.7 (84%) | 149.6 (16%) |
| paths | violating | rdflib-graph | 3973.1 | 825.6 (21%) | 0.0 (0%) | 0.2 (0%) | 2679.3 (67%) | 468.0 (12%) |
| paths | violating | native | 607.6 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 482.4 (79%) | 125.0 (21%) |
| logical | conforming | dropin | 82.9 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 82.5 (100%) | 0.1 (0%) |
| logical | conforming | rdflib-graph | 1988.5 | 447.3 (22%) | 0.0 (0%) | 0.2 (0%) | 1540.8 (77%) | 0.1 (0%) |
| logical | conforming | native | 83.0 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 82.6 (99%) | 0.1 (0%) |
| logical | violating | dropin | 128.8 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 97.8 (76%) | 30.7 (24%) |
| logical | violating | rdflib-graph | 1223.9 | 257.5 (21%) | 0.0 (0%) | 0.2 (0%) | 935.3 (76%) | 30.8 (3%) |
| logical | violating | native | 121.9 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 90.9 (75%) | 30.7 (25%) |
| sparql | conforming | dropin | 252.1 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 251.7 (100%) | 0.1 (0%) |
| sparql | conforming | rdflib-graph | 784.4 | 274.8 (35%) | 0.0 (0%) | 0.1 (0%) | 509.4 (65%) | 0.1 (0%) |
| sparql | conforming | native | 271.5 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 271.1 (100%) | 0.1 (0%) |
| sparql | violating | dropin | 427.1 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 373.2 (87%) | 53.7 (13%) |
| sparql | violating | rdflib-graph | 744.0 | 358.4 (48%) | 0.0 (0%) | 0.1 (0%) | 346.2 (47%) | 39.3 (5%) |
| sparql | violating | native | 330.0 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 292.6 (89%) | 37.2 (11%) |
| dcat-ap | conforming | dropin | 920.4 | 0.0 (0%) | 0.0 (0%) | 11.1 (1%) | 909.2 (99%) | 0.1 (0%) |
| dcat-ap | conforming | rdflib-graph | 26618.8 | 2286.9 (9%) | 0.0 (0%) | 4.7 (0%) | 24327.1 (91%) | 0.1 (0%) |
| dcat-ap | conforming | native | 714.8 | 0.0 (0%) | 0.0 (0%) | 14.3 (2%) | 700.4 (98%) | 0.1 (0%) |
| dcat-ap | violating | dropin | 1927.5 | 0.0 (0%) | 0.0 (0%) | 9.4 (0%) | 1862.5 (97%) | 55.5 (3%) |
| dcat-ap | violating | rdflib-graph | 14364.9 | 1036.5 (7%) | 0.1 (0%) | 16.9 (0%) | 13198.2 (92%) | 113.3 (1%) |
| dcat-ap | violating | native | 1899.8 | 0.0 (0%) | 0.0 (0%) | 41.1 (2%) | 1751.6 (92%) | 107.1 (6%) |

- **Shape compilation is negligible** (0.1–0.5 ms; 5–41 ms for DCAT-AP's 2,321-line shapes graph).
- **drop-in and native Dataset are the same path** (both reach `SharedShapes.validate_store`
  on the shared native store). Conforming calls are ~100% native engine.
- **Report decode** (native report batch → RDFLib `Memory` graph in Python) is 10–36% of a
  violating drop-in call: 32 ms for 1,000 results (core), 190 ms for 1,600 results with
  copied blank-node focus descriptions (nested).
- **RDFLib Graph input** pays twice: the one-time Python copy of the input (`_input`,
  21–62% of the call: 0.27–2.3 s per 10,000 nodes, iteration-bound in RDFLib) *and* live
  callbacks inside the native call. The cProfile of DCAT-AP at 2,000 datasets shows
  316,059 `Graph.objects(s, p)` calls (158 per dataset) issued from
  `CompiledShapes.validate`; that is by design in `crates/python/src/boolean_input/frame.rs`
  and `sequence.rs` (each demanded subject/predicate set is read from the caller's graph as
  "authority" for pySHACL-identical hash/equality and boolean lexical behaviour).

### Native engine (samply, share of samples inside `validate_store`, 10,000 nodes)

Phase attribution (innermost matching frame wins):

ENGINE_| Workload | Data | Arm | total ms | input conversion | shape prep | shape compile | engine + glue | report decode (Python) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| core | conforming | dropin | 256.0 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 255.4 (100%) | 0.1 (0%) |
| core | conforming | rdflib-graph | 2028.1 | 972.1 (48%) | 0.0 (0%) | 0.2 (0%) | 1055.7 (52%) | 0.1 (0%) |
| core | conforming | native | 251.6 | 0.0 (0%) | 0.0 (0%) | 0.5 (0%) | 251.0 (100%) | 0.1 (0%) |
| core | violating | dropin | 316.0 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 283.8 (90%) | 31.8 (10%) |
| core | violating | rdflib-graph | 1803.4 | 701.1 (39%) | 0.1 (0%) | 0.2 (0%) | 1035.7 (57%) | 66.3 (4%) |
| core | violating | native | 229.5 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 196.8 (86%) | 32.2 (14%) |
| nested | conforming | dropin | 246.6 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 246.1 (100%) | 0.2 (0%) |
| nested | conforming | rdflib-graph | 2011.1 | 1249.8 (62%) | 0.0 (0%) | 0.2 (0%) | 760.5 (38%) | 0.7 (0%) |
| nested | conforming | native | 190.6 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 190.0 (100%) | 0.1 (0%) |
| nested | violating | dropin | 524.4 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 334.1 (64%) | 189.9 (36%) |
| nested | violating | rdflib-graph | 2123.4 | 1081.7 (51%) | 0.0 (0%) | 0.2 (0%) | 925.5 (44%) | 116.0 (5%) |
| nested | violating | native | 514.9 | 0.0 (0%) | 0.0 (0%) | 0.4 (0%) | 415.3 (81%) | 99.3 (19%) |
| paths | conforming | dropin | 804.7 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 804.3 (100%) | 0.2 (0%) |
| paths | conforming | rdflib-graph | 1710.6 | 554.4 (32%) | 0.0 (0%) | 0.1 (0%) | 1155.8 (68%) | 0.2 (0%) |
| paths | conforming | native | 1492.3 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 1491.9 (100%) | 0.1 (0%) |
| paths | violating | dropin | 918.5 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 768.7 (84%) | 149.6 (16%) |
| paths | violating | rdflib-graph | 3973.1 | 825.6 (21%) | 0.0 (0%) | 0.2 (0%) | 2679.3 (67%) | 468.0 (12%) |
| paths | violating | native | 607.6 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 482.4 (79%) | 125.0 (21%) |
| logical | conforming | dropin | 82.9 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 82.5 (100%) | 0.1 (0%) |
| logical | conforming | rdflib-graph | 1988.5 | 447.3 (22%) | 0.0 (0%) | 0.2 (0%) | 1540.8 (77%) | 0.1 (0%) |
| logical | conforming | native | 83.0 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 82.6 (99%) | 0.1 (0%) |
| logical | violating | dropin | 128.8 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 97.8 (76%) | 30.7 (24%) |
| logical | violating | rdflib-graph | 1223.9 | 257.5 (21%) | 0.0 (0%) | 0.2 (0%) | 935.3 (76%) | 30.8 (3%) |
| logical | violating | native | 121.9 | 0.0 (0%) | 0.0 (0%) | 0.3 (0%) | 90.9 (75%) | 30.7 (25%) |
| sparql | conforming | dropin | 252.1 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 251.7 (100%) | 0.1 (0%) |
| sparql | conforming | rdflib-graph | 784.4 | 274.8 (35%) | 0.0 (0%) | 0.1 (0%) | 509.4 (65%) | 0.1 (0%) |
| sparql | conforming | native | 271.5 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 271.1 (100%) | 0.1 (0%) |
| sparql | violating | dropin | 427.1 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 373.2 (87%) | 53.7 (13%) |
| sparql | violating | rdflib-graph | 744.0 | 358.4 (48%) | 0.0 (0%) | 0.1 (0%) | 346.2 (47%) | 39.3 (5%) |
| sparql | violating | native | 330.0 | 0.0 (0%) | 0.0 (0%) | 0.2 (0%) | 292.6 (89%) | 37.2 (11%) |
| dcat-ap | conforming | dropin | 920.4 | 0.0 (0%) | 0.0 (0%) | 11.1 (1%) | 909.2 (99%) | 0.1 (0%) |
| dcat-ap | conforming | rdflib-graph | 26618.8 | 2286.9 (9%) | 0.0 (0%) | 4.7 (0%) | 24327.1 (91%) | 0.1 (0%) |
| dcat-ap | conforming | native | 714.8 | 0.0 (0%) | 0.0 (0%) | 14.3 (2%) | 700.4 (98%) | 0.1 (0%) |
| dcat-ap | violating | dropin | 1927.5 | 0.0 (0%) | 0.0 (0%) | 9.4 (0%) | 1862.5 (97%) | 55.5 (3%) |
| dcat-ap | violating | rdflib-graph | 14364.9 | 1036.5 (7%) | 0.1 (0%) | 16.9 (0%) | 13198.2 (92%) | 113.3 (1%) |
| dcat-ap | violating | native | 1899.8 | 0.0 (0%) | 0.0 (0%) | 41.1 (2%) | 1751.6 (92%) | 107.1 (6%) |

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

Reading the stacks:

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

## Ranked optimization opportunities

Expected gains are for the named arm and workload class, estimated from the profile shares
above (removing a share *s* gives at most 1/(1−*s*)); each needs its own measurement after
the change.

| # | Opportunity | Where (evidence) | Expected gain |
|---|---|---|---|
| 1 | **Stop calling back into Python for RDFLib Graph inputs.** For an exact `rdflib.Graph` on the stock `Memory` store whose `objects`/`triples` are not overridden, validate from the one copy already made instead of re-reading `graph.objects(s, p)` per demanded subject/predicate (`crates/python/src/boolean_input/frame.rs:139`, `sequence.rs:98`); keep the live route for subclasses and custom stores. | 316,059 `Graph.objects` calls for 2,000 DCAT-AP datasets; RDFLib-Graph engine+glue 24.3 s vs 0.70 s native at 10,000 (phase table); RDFLib-Graph arm is 1.7–6× vs 10–58× drop-in on the same Core workloads. | RDFLib-Graph arm approaches *copy + native*: DCAT-AP 10,000 ≈ 26.6 s → ≈ 3 s (≈ 9×); core ≈ 2.0 s → ≈ 1.2 s; turns the "≈ equal to pySHACL" experience into the 2–15× range the copy allows. |
| 2 | **Read each focus node's outgoing triples once.** Serve every `Path::Predicate` property shape of a focus node from one SPO prefix scan (or cache `(focus, predicate)` values for the focus's evaluation); today predicate values are never cached (`execute/evaluation.rs:48`). | Value/path lookup is 55–79% of engine samples on every Core workload; DCAT-AP runs 74 property shapes (36 distinct paths) per `dcat:Dataset` against ~8 present predicates. | Engine 2–3× on wide shape sets (DCAT-AP), 1.3–1.6× on core/nested/logical. |
| 3 | **Evaluate on encoded ids, decode only for the report.** Encode shape predicates, classes, `sh:in`/`sh:hasValue` members once at compile time; keep focus and value nodes as oxigraph `EncodedTerm`s through lookups and comparisons. | Pattern setup (`GeneralizedQuadIter::new`: `StrHash::new` + SipHash `DashMap` interner) 15–26%, `decode_term`/`get_str` 8–14%, `malloc` 15–25% of samples. | Engine 1.5–2× across Core workloads (overlaps with 2; together plausibly 3–4× on DCAT-AP). |
| 4 | **Do not sort value sets by their rendered string.** `sort_by_key(ToString::to_string)` in `observed_values.rs:103` and `path.rs:146` formats and allocates every value on every lookup; sort by id (or not at all) where order is not observable, and only order what reaches the report. | 18% of samples on paths, 8–9% on DCAT-AP, 1–3% elsewhere. | paths ≈ 1.2×, DCAT-AP ≈ 1.1×. |
| 5 | **Skip `RuleDelta`/`UnionGraph` when the shapes have no rules and no inference runs.** `validate_store` always wraps the store (`execute/backend.rs:58`), so every lookup also probes an empty `oxrdf::Dataset`. | 2–11% of samples. | ≈ 1.05–1.12× everywhere; trivial change. |
| 6 | **SPARQL constraints: drop the per-execution planning timer and reuse the evaluator.** spareval's `Timer` (`vendor/spareval-0.2.9/src/lib.rs:821/895`) builds `xsd:dateTime` values through `date_time_plus_duration` on every `PreparedQuery::evaluate`; use `Instant` or skip it unless explaining. Build the evaluator once per constraint and rebind `$this`. | Timer 24% (32.7% *self* in `date_time_plus_duration`), `simple_evaluator` rebuild 13% of samples. | SPARQL workloads ≈ 1.6× (already 59–183× faster than pySHACL). |
| 7 | **Cheaper report path.** Collect results as a plain triple vector instead of inserting into a six-index `oxrdf::Dataset` (`write_result` → `insert_encoded`), render the text in one pass (or on demand), and build the Python report in bulk — or hand back a native rdflib-turbo graph when the aliases are on instead of an RDFLib `Memory` graph. | `write_result` 20–24% and `Display` 5–11% of a violating core call; Python `decode_report` 10–36% of a violating drop-in call (190 ms of 524 ms, nested, 1,600 results). This is also why the one-constraint published case is only 3.5× drop-in: ~25 of its 69.5 ms is report decode. | Violating drop-in calls 1.3–1.6×; the one-constraint published case ≈ 1.5×. |
| 8 | **Evaluate focus nodes in parallel.** The engine is single-threaded (CPU = wall in every unloaded row); focus nodes of one shape are independent, the report needs a deterministic merge. | All conforming rows. | Up to the core count on large inputs (bigger change; after 1–5). |
| 9 | Copying RDFLib graphs into the native store each call (`_input`, 0.27–2.3 s per 10,000 nodes) is Python-iteration-bound in RDFLib itself and cannot be skipped safely without mutation tracking; the remedy is the alias/native path, which already avoids it. | Phase table, RDFLib Graph rows: 21–62% of the call. | — (document; keep pointing users at the aliases). |

## Appendix: reproduce

```sh
# Headline matrix (creates two isolated published-wheel uv environments).
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --output benchmark-artifacts/realistic.json
# Python phase boundaries for the turbo arms.
uv run --no-project --python 3.13 python benchmarks/realistic_validation.py \
  --nodes 10000 --arms dropin rdflib-graph native --phases \
  --output benchmark-artifacts/realistic-phases.json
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
the phase and frame tables above.
