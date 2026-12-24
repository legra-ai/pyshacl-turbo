# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T07:42:53.033653+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `34bb90fb3f1caf16d44d32e00e498c1d147f924c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.834 | 5.908–12.438 | 59.97 | equal | 8.24× | — | — |
| pipeline_rdfs | 100 | python-reference | 56.324 | 55.601–59.206 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.238 | 14.960–17.804 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.624 | 7.443–9.530 | 60.38 | equal | 17.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 135.549 | 133.225–138.839 | 59.66 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 28.213 | 25.849–32.768 | 62.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 129.524 | 123.015–175.835 | 77.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 584.957 | 578.104–714.241 | 64.86 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.292 | 33.450–35.085 | 65.75 | equal | 17.06× | — | — |
| pipeline_owlrl | 1000 | python-reference | 976.292 | 941.295–1042.969 | 65.94 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 42.793 | 40.532–46.727 | 64.34 | equal | 22.81× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 166.428 | 160.826–271.009 | 78.72 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.207 | 3.095–3.745 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.814 | 19.718–19.999 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.177 | 2.141–2.299 | 56.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.923 | 23.029–29.228 | 47.31 | reference | — | — | — |
| literal-type | 32 | candidate | 2.373 | 2.299–2.530 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.419 | 4.123–4.645 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.518 | 5.468–7.503 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.616 | 47.897–49.072 | 47.59 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.175 | 3.106–3.289 | 57.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.307 | 6.668–8.439 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.824 | 3.720–4.250 | 57.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.284 | 62.134–69.972 | 47.52 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.264 | 7.964–8.294 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.816 | 16.009–17.221 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 180.730 | 170.388–213.747 | 49.09 | reference | — | — | — |
| literal-type | 512 | python-reference | 216.377 | 212.591–244.605 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 10.467 | 10.345–11.314 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.983 | 20.747–33.277 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.394 | 25.313–28.104 | 62.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 332.498 | 309.979–436.595 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.343 | 12.267–23.601 | 62.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 52.615 | 44.083–75.122 | 63.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 622.467 | 532.740–662.711 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 31.975 | 27.441–39.096 | 63.14 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
