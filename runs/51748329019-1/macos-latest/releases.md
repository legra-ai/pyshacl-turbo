# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T08:24:04.229279+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.891 | 6.154–13.962 | 60.36 | equal | 6.05× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.897 | 64.498–93.805 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.840 | 17.526–21.380 | 61.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.486 | 10.695–20.556 | 60.75 | equal | 10.11× | — | — |
| pipeline_owlrl | 100 | python-reference | 156.489 | 149.227–191.014 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.088 | 31.702–45.129 | 62.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.054 | 141.993–210.482 | 77.69 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 708.742 | 660.512–733.478 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.047 | 41.228–60.374 | 65.86 | equal | 16.09× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1241.052 | 1189.420–1418.786 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 69.272 | 54.816–78.807 | 64.78 | equal | 17.92× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 232.632 | 214.965–301.940 | 78.81 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.337 | 3.992–4.534 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.668 | 24.092–36.566 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.023 | 2.613–3.185 | 57.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.944 | 27.265–30.087 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 3.558 | 3.367–4.311 | 57.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.823 | 4.502–5.114 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.271 | 6.469–7.416 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.800 | 60.727–62.761 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.473 | 4.030–7.921 | 57.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.853 | 8.596–10.246 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.278 | 5.124–5.390 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 77.919 | 76.900–79.277 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.286 | 7.853–10.771 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.476 | 18.169–20.872 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 211.190 | 206.060–236.018 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 254.623 | 243.214–382.326 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 11.967 | 10.893–15.632 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.810 | 19.624–24.493 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.969 | 27.043–30.940 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 339.612 | 327.735–409.883 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.838 | 12.281–22.545 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 39.245 | 37.344–48.222 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 453.223 | 440.558–495.679 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.146 | 18.637–23.418 | 63.47 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
