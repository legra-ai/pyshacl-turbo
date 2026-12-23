# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T12:03:21.269181+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9fbacd245d58ceae9fc13adb3fe65131d1bdbd8d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.478 | 8.719–14.805 | 59.97 | equal | 5.68× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.926 | 60.636–95.478 | 59.31 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.359 | 16.684–20.714 | 61.33 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.746 | 9.292–13.534 | 60.55 | equal | 22.29× | — | — |
| pipeline_owlrl | 100 | python-reference | 217.259 | 182.103–242.408 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.898 | 31.846–36.483 | 62.45 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 156.515 | 145.446–213.098 | 77.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 791.163 | 687.721–799.289 | 64.78 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.789 | 38.302–60.497 | 65.73 | equal | 15.28× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1249.441 | 1020.030–1416.459 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.092 | 46.643–59.279 | 64.58 | equal | 23.99× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 316.716 | 216.393–380.124 | 78.81 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2067.372 | 1974.398–2588.570 | 266.38 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 24405.632 | 20692.688–28238.312 | 140.44 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 418.201 | 399.773–819.656 | 130.03 | equal | 58.36× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11129.286 | 11087.610–12699.210 | 149.58 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 518.993 | 470.870–861.164 | 114.80 | equal | 21.44× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2893.721 | 2600.471–3316.542 | 267.42 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.662 | 3.562–3.837 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.728 | 22.007–25.813 | 47.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.076 | 2.506–4.038 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.197 | 3.998–5.099 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.816 | 2.721–3.358 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.120 | 25.335–33.239 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.507 | 4.692–7.744 | 57.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.143 | 5.760–7.929 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.405 | 49.743–61.793 | 47.53 | reference | — | — | — |
| literal-type | 128 | python-reference | 73.562 | 69.862–91.419 | 47.48 | reference | — | — | — |
| literal-type | 128 | candidate | 4.526 | 4.320–4.665 | 57.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 12.961 | 8.882–19.688 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.289 | 14.321–22.311 | 59.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 214.604 | 190.655–260.141 | 49.16 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.000 | 8.550–10.418 | 59.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.170 | 22.504–24.740 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 265.405 | 246.177–318.858 | 49.42 | reference | — | — | — |
| literal-type | 512 | candidate | 13.151 | 12.389–25.311 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 14.985 | 14.166–23.043 | 62.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 436.729 | 348.578–499.388 | 51.45 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.525 | 27.757–37.048 | 62.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.071 | 41.760–48.612 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 21.819 | 19.348–24.869 | 63.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 465.104 | 460.520–566.910 | 51.98 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
