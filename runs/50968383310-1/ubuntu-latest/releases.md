# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T05:07:36.813790+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `cacd459c9e952c92ce0248d40fc2ab4fa9704442`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.017 | 6.797–7.387 | 79.15 | equal | 9.67× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.886 | 67.413–70.467 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 19.826 | 19.437–22.005 | 77.46 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.484 | 15.899–18.052 | 81.11 | equal | 9.87× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.757 | 161.340–167.745 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 34.212 | 32.369–35.899 | 79.44 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 164.073 | 160.862–243.951 | 93.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 704.551 | 699.335–779.278 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.075 | 48.964–50.640 | 82.71 | equal | 14.07× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1133.000 | 1115.503–1210.075 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 102.303 | 102.008–103.627 | 85.08 | equal | 11.07× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 207.993 | 204.632–309.329 | 95.88 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.044 | 3.962–4.179 | 74.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.304 | 24.095–24.610 | 61.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.469 | 3.434–3.501 | 77.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.044 | 27.752–28.226 | 110.60 | reference | — | — | — |
| literal-type | 32 | candidate | 3.892 | 3.819–3.920 | 110.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.468 | 4.413–4.529 | 110.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.707 | 6.644–6.774 | 171.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.881 | 58.457–60.183 | 171.54 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.184 | 6.047–6.232 | 182.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.381 | 8.192–8.431 | 319.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.720 | 7.562–7.756 | 319.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.958 | 72.883–74.813 | 319.11 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.082 | 16.897–17.411 | 485.29 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.903 | 17.817–18.092 | 485.29 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 197.343 | 196.054–229.146 | 485.29 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.902 | 258.124–292.385 | 953.28 | reference | — | — | — |
| literal-type | 512 | candidate | 23.323 | 23.015–23.690 | 953.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 23.968 | 23.670–24.379 | 953.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 32.115 | 31.897–32.532 | 1558.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 377.798 | 374.766–457.332 | 1558.18 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.379 | 30.936–32.545 | 1558.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 44.297 | 43.754–45.369 | 2470.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 497.476 | 494.605–508.661 | 2470.04 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.561 | 43.363–44.425 | 2470.04 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
