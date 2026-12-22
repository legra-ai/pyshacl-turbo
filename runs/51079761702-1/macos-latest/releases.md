# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T15:41:45.296728+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.382 | 5.852–8.547 | 59.78 | equal | 7.91× | — | — |
| pipeline_rdfs | 100 | python-reference | 58.401 | 55.564–61.095 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.783 | 15.692–22.594 | 61.23 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.289 | 7.955–11.063 | 60.23 | equal | 17.03× | — | — |
| pipeline_owlrl | 100 | python-reference | 141.164 | 136.222–142.253 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.990 | 28.111–34.552 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 139.756 | 130.466–219.174 | 77.98 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 681.611 | 619.418–701.589 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 45.102 | 38.914–50.515 | 65.17 | equal | 15.11× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1041.105 | 1025.544–1229.013 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.413 | 39.621–47.300 | 64.34 | equal | 23.98× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 177.740 | 164.377–272.289 | 78.86 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.269 | 3.019–3.592 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.102 | 20.334–21.573 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.892 | 2.710–4.368 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.689 | 24.426–25.883 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 2.683 | 2.545–3.786 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.519 | 4.389–5.342 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.668 | 6.466–7.082 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.347 | 50.396–59.435 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.521 | 3.441–4.032 | 57.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.377 | 7.234–9.841 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.551 | 4.204–5.362 | 57.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.416 | 62.958–68.853 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.486 | 8.098–9.305 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.000 | 14.261–18.368 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 184.960 | 170.789–205.030 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 239.983 | 213.388–244.660 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 11.077 | 10.340–11.845 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.544 | 18.671–21.421 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.570 | 29.363–36.535 | 62.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 351.400 | 326.271–399.992 | 51.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.416 | 11.525–12.579 | 62.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.883 | 34.324–48.349 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 441.677 | 415.589–469.894 | 51.94 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.638 | 17.797–20.965 | 63.00 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.36, rdflib-turbo 0.2.20

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
