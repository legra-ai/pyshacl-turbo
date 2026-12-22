# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T03:06:10.226510+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `dfdd5f0ef03abc92643763b866ce84c37bf4cee1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.167 | 6.723–7.415 | 79.20 | equal | 9.92× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.097 | 69.982–74.967 | 55.67 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 20.904 | 20.503–24.632 | 77.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.526 | 16.326–19.998 | 81.14 | equal | 9.93× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.052 | 163.905–166.687 | 55.96 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 36.435 | 34.820–37.501 | 79.59 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 174.099 | 173.395–248.535 | 93.17 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 741.858 | 733.596–812.320 | 61.10 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.478 | 47.719–50.406 | 82.76 | equal | 15.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1160.613 | 1155.743–1279.014 | 62.22 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.375 | 109.050–110.771 | 85.24 | equal | 10.61× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 231.175 | 228.564–327.040 | 96.27 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.271 | 4.097–4.382 | 75.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.640 | 24.489–25.055 | 61.77 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.473 | 3.452–3.666 | 77.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.669 | 27.731–29.596 | 110.77 | reference | — | — | — |
| literal-type | 32 | candidate | 3.948 | 3.854–4.130 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.718 | 4.655–4.775 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.933 | 6.798–7.198 | 171.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.112 | 59.140–61.856 | 171.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.279 | 6.175–6.617 | 183.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.705 | 8.503–11.597 | 319.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.779 | 7.738–7.968 | 319.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.026 | 73.229–75.602 | 319.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.135 | 16.996–17.592 | 485.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.832 | 17.525–18.491 | 485.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.247 | 205.460–248.346 | 485.68 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.948 | 257.242–298.152 | 953.65 | reference | — | — | — |
| literal-type | 512 | candidate | 23.478 | 23.220–23.682 | 953.65 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 24.037 | 23.890–24.982 | 953.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 33.248 | 32.706–33.441 | 1558.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 383.598 | 378.392–452.446 | 1558.72 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.470 | 31.985–33.059 | 1558.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 45.982 | 45.727–46.699 | 2470.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 504.491 | 499.517–508.019 | 2470.67 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.626 | 44.490–45.838 | 2470.67 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
