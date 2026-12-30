# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T08:50:58.999533+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `fbed3b17a543aee15f6dd48f30193a8d495353df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.967 | 7.444–8.188 | 83.86 | equal | 11.94× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.102 | 94.763–98.338 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.174 | 24.535–28.309 | 77.66 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.189 | 10.710–11.492 | 84.36 | equal | 19.75× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.945 | 219.549–221.735 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.323 | 40.023–44.872 | 80.71 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 205.667 | 203.812–284.621 | 93.02 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1001.472 | 996.534–1082.214 | 60.93 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.962 | 49.667–52.133 | 87.31 | equal | 20.04× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1513.531 | 1510.859–1602.966 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 62.246 | 61.342–63.539 | 88.22 | equal | 24.32× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 265.121 | 259.223–361.001 | 97.40 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.283 | 4.167–5.218 | 75.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.503 | 32.375–32.807 | 61.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.146 | 3.085–3.250 | 79.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.523 | 36.821–38.305 | 96.87 | reference | — | — | — |
| literal-type | 32 | candidate | 3.432 | 3.367–4.180 | 96.87 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.768 | 4.671–4.900 | 96.87 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.535 | 7.425–7.646 | 177.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 82.978 | 81.663–84.093 | 177.93 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.655 | 4.575–4.941 | 182.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.801 | 9.542–9.976 | 319.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.210 | 6.081–6.283 | 319.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 100.059 | 98.943–105.687 | 319.36 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.102 | 10.651–11.385 | 485.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.150 | 20.856–21.480 | 485.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 269.129 | 267.872–306.586 | 485.61 | reference | — | — | — |
| literal-type | 512 | python-reference | 352.810 | 351.235–393.388 | 971.34 | reference | — | — | — |
| literal-type | 512 | candidate | 16.061 | 15.710–16.517 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.898 | 28.669–29.367 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.320 | 38.038–38.933 | 1572.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 509.612 | 501.944–584.565 | 1572.95 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.920 | 18.254–19.029 | 1572.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.503 | 52.898–55.008 | 2470.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 666.430 | 659.766–670.354 | 2470.64 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.318 | 28.161–28.902 | 2470.64 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
