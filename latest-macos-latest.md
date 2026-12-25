# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T00:27:25.038074+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7a517649fd352b917a4a723ddeaf974dbf6ac59c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.512 | 6.747–9.623 | 60.00 | equal | 9.91× | — | — |
| pipeline_rdfs | 100 | python-reference | 84.342 | 63.824–97.315 | 59.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.206 | 18.348–22.964 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.096 | 9.389–11.203 | 60.47 | equal | 21.26× | — | — |
| pipeline_owlrl | 100 | python-reference | 214.685 | 161.242–248.367 | 59.97 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.248 | 33.859–37.727 | 62.42 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 214.197 | 164.205–279.712 | 77.77 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 729.156 | 709.918–906.556 | 65.16 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 47.308 | 37.914–53.761 | 65.55 | equal | 15.41× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1146.489 | 1119.818–1387.572 | 66.28 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.347 | 48.053–68.898 | 64.52 | equal | 22.33× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 226.281 | 200.387–289.470 | 78.83 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.887 | 4.406–10.011 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 25.143 | 24.418–27.325 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.234 | 2.758–4.952 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.118 | 25.741–33.295 | 47.53 | reference | — | — | — |
| literal-type | 32 | candidate | 3.530 | 2.824–4.428 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.619 | 4.204–5.235 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.768 | 6.489–7.730 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.226 | 54.915–58.996 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.892 | 3.777–5.322 | 57.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.810 | 8.330–9.878 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.806 | 4.651–5.899 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 71.694 | 66.528–77.868 | 47.52 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.552 | 7.803–13.005 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.494 | 16.472–19.088 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.616 | 184.348–244.079 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 251.965 | 231.723–296.068 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 12.312 | 11.944–12.669 | 60.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.656 | 22.802–24.593 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.428 | 29.858–44.519 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 367.152 | 362.263–442.389 | 51.45 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.704 | 13.515–16.054 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 50.202 | 40.362–54.199 | 63.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 545.557 | 487.658–678.486 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.526 | 19.916–32.406 | 63.23 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.40, rdflib-turbo 0.2.30

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
