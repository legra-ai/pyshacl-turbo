# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T19:35:39.064811+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `7223fb3c50017b0630dd08b4471cd5995c6a3b67`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.343 | 6.148–7.050 | 83.81 | equal | 10.76× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.266 | 67.765–70.541 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.211 | 18.672–22.613 | 78.33 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.308 | 8.994–9.565 | 84.32 | equal | 19.45× | — | — |
| pipeline_owlrl | 100 | python-reference | 181.050 | 180.772–182.521 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.870 | 31.442–36.431 | 80.49 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.319 | 157.403–243.503 | 93.70 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 716.849 | 703.270–802.090 | 61.04 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.669 | 41.156–43.419 | 87.21 | equal | 17.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1137.887 | 1118.604–1242.646 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.971 | 50.129–52.870 | 88.06 | equal | 22.32× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 207.248 | 203.642–323.307 | 97.07 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.507 | 3.480–3.668 | 74.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.534 | 23.978–24.750 | 61.76 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.556 | 2.526–2.641 | 79.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.778 | 27.676–28.317 | 97.07 | reference | — | — | — |
| literal-type | 32 | candidate | 2.842 | 2.782–3.059 | 97.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.908 | 3.846–4.167 | 97.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.334 | 6.229–6.467 | 178.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.443 | 58.537–59.934 | 178.26 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.018 | 3.952–4.124 | 183.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.889 | 7.855–8.925 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.058 | 4.912–5.189 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.822 | 73.367–75.546 | 319.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.041 | 8.779–9.542 | 485.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.418 | 17.153–17.549 | 485.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.066 | 197.722–240.711 | 485.84 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.065 | 260.175–296.430 | 971.59 | reference | — | — | — |
| literal-type | 512 | candidate | 13.176 | 13.046–13.216 | 971.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.562 | 23.448–23.854 | 971.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.555 | 32.017–33.425 | 1573.40 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.470 | 380.857–478.909 | 1573.40 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.481 | 15.223–16.372 | 1573.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.938 | 43.703–44.792 | 2470.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 498.916 | 491.486–507.272 | 2470.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.036 | 22.693–24.232 | 2470.97 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.52, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
