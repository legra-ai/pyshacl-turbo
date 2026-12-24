# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T12:02:38.871579+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `34bb90fb3f1caf16d44d32e00e498c1d147f924c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.674 | 8.544–9.262 | 80.27 | equal | 11.17× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.905 | 95.576–100.198 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.687 | 26.070–30.109 | 79.60 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.587 | 12.380–16.103 | 81.28 | equal | 17.91× | — | — |
| pipeline_owlrl | 100 | python-reference | 225.381 | 223.403–229.064 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 46.527 | 42.615–50.051 | 82.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 217.547 | 214.842–329.413 | 94.73 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1033.305 | 1028.595–1152.045 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.893 | 55.893–66.780 | 83.82 | equal | 18.16× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1563.279 | 1550.778–1706.244 | 62.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 67.833 | 66.843–68.887 | 84.94 | equal | 23.05× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 282.393 | 273.290–415.656 | 99.18 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 3045.907 | 2875.960–3226.001 | 254.57 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 27678.616 | 27614.033–27869.599 | 126.44 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 611.803 | 595.752–1043.495 | 123.58 | equal | 45.24× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15375.176 | 15172.076–15541.637 | 134.61 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 687.346 | 679.946–1261.347 | 125.58 | equal | 22.37× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3458.353 | 3448.647–3823.754 | 260.82 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.445 | 4.234–4.604 | 178.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.963 | 32.408–33.233 | 178.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.018 | 2.996–3.119 | 178.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.795 | 4.728–4.845 | 227.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.419 | 3.308–3.535 | 227.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.847 | 37.625–38.219 | 227.94 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.647 | 4.532–4.823 | 285.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.849 | 7.626–7.966 | 285.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.808 | 79.957–81.588 | 285.91 | reference | — | — | — |
| literal-type | 128 | python-reference | 99.675 | 98.732–100.227 | 419.00 | reference | — | — | — |
| literal-type | 128 | candidate | 5.945 | 5.822–6.177 | 419.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.044 | 9.668–10.330 | 419.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.673 | 21.290–22.048 | 585.29 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 275.357 | 270.956–313.076 | 585.29 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.749 | 10.300–11.375 | 585.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.901 | 28.652–29.471 | 1053.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 353.542 | 349.306–394.310 | 1053.27 | reference | — | — | — |
| literal-type | 512 | candidate | 15.357 | 15.024–15.658 | 1053.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 18.205 | 18.068–19.056 | 1656.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 516.729 | 514.126–591.126 | 1656.07 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 39.288 | 39.180–40.430 | 1656.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 56.091 | 55.257–60.689 | 2549.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 28.190 | 27.454–28.624 | 2549.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 676.844 | 673.395–681.939 | 2549.47 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
