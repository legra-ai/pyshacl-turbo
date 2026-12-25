# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T04:18:13.172446+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9b338c6cc9aa24494b7bfeb3bd87ac36ca47206d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.150 | 7.863–8.500 | 80.86 | equal | 11.28× | — | — |
| pipeline_rdfs | 100 | python-reference | 91.969 | 91.296–97.324 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.917 | 25.012–29.642 | 78.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.519 | 11.402–15.630 | 81.60 | equal | 18.53× | — | — |
| pipeline_owlrl | 100 | python-reference | 213.396 | 209.092–219.634 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 46.737 | 42.373–47.813 | 80.68 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 211.156 | 206.742–299.102 | 93.84 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 929.365 | 922.837–1004.144 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.372 | 52.681–54.287 | 84.40 | equal | 17.41× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1463.542 | 1450.162–1571.126 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.145 | 63.212–65.706 | 85.41 | equal | 22.82× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 286.769 | 282.187–383.330 | 97.35 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.662 | 4.509–4.794 | 75.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 31.776 | 30.884–32.588 | 61.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.069 | 2.938–3.114 | 77.76 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.228 | 35.754–36.598 | 110.80 | reference | — | — | — |
| literal-type | 32 | candidate | 3.533 | 3.477–3.632 | 110.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.111 | 5.045–5.528 | 110.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.147 | 7.910–8.289 | 171.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 76.393 | 74.651–77.804 | 171.82 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.691 | 4.536–4.891 | 183.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.327 | 10.062–10.464 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.803 | 5.694–5.901 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 97.025 | 96.566–99.003 | 319.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.256 | 10.136–10.641 | 485.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.376 | 22.066–22.694 | 485.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 257.460 | 254.672–300.171 | 485.42 | reference | — | — | — |
| literal-type | 512 | python-reference | 338.312 | 332.833–377.971 | 953.59 | reference | — | — | — |
| literal-type | 512 | candidate | 14.745 | 14.538–15.413 | 953.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 30.658 | 29.889–30.970 | 953.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 41.302 | 40.786–42.119 | 1558.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 489.633 | 481.903–572.719 | 1558.36 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 17.571 | 17.416–18.030 | 1558.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 58.269 | 57.774–59.773 | 2470.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 641.284 | 634.074–652.845 | 2470.33 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.244 | 25.804–26.785 | 2470.33 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.41, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
