# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T08:34:28.394074+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `68c64a88263f7841efddc464f7edd1fc2cd3b0df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.215 | 8.041–8.404 | 79.13 | equal | 10.54× | — | — |
| pipeline_rdfs | 100 | python-reference | 86.594 | 85.411–90.006 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 24.906 | 24.248–28.995 | 76.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.907 | 20.551–24.373 | 80.98 | equal | 9.61× | — | — |
| pipeline_owlrl | 100 | python-reference | 201.003 | 198.665–215.515 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 44.514 | 41.830–45.760 | 78.95 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 211.828 | 206.282–297.096 | 92.21 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 890.483 | 882.244–979.903 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 59.105 | 57.013–68.181 | 82.76 | equal | 15.07× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1443.169 | 1411.968–1518.411 | 61.93 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 133.646 | 131.732–135.792 | 85.15 | equal | 10.80× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 277.208 | 269.754–372.770 | 95.30 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.155 | 4.608–5.667 | 74.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 29.814 | 28.800–30.860 | 61.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.488 | 4.352–4.674 | 77.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 34.771 | 34.508–36.265 | 110.64 | reference | — | — | — |
| literal-type | 32 | candidate | 5.037 | 4.826–5.197 | 110.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 5.840 | 5.554–6.002 | 110.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 8.279 | 8.106–11.620 | 171.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 72.184 | 72.022–75.295 | 171.53 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.871 | 7.587–7.996 | 182.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 10.630 | 10.464–11.223 | 319.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.962 | 9.723–10.033 | 319.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 93.724 | 90.433–94.596 | 319.14 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.393 | 20.733–21.589 | 485.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 22.464 | 21.771–22.898 | 485.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 253.661 | 246.992–289.156 | 485.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 311.778 | 309.150–375.644 | 953.39 | reference | — | — | — |
| literal-type | 512 | candidate | 28.954 | 28.408–34.184 | 953.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 30.298 | 29.665–30.535 | 953.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 40.399 | 39.795–41.935 | 1558.35 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 464.727 | 455.500–546.212 | 1558.35 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.441 | 38.026–39.965 | 1558.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 55.686 | 55.157–57.585 | 2470.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 616.846 | 613.818–621.139 | 2470.27 | reference | — | — | — |
| literal-type | 1000 | candidate | 54.596 | 53.519–54.969 | 2470.27 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
