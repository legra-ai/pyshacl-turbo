# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T07:20:58.962371+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9fbacd245d58ceae9fc13adb3fe65131d1bdbd8d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.813 | 6.575–6.930 | 80.37 | equal | 9.99× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.068 | 67.816–70.877 | 55.62 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.473 | 18.709–22.213 | 77.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.516 | 9.370–11.936 | 81.17 | equal | 17.11× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.773 | 161.826–164.595 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.407 | 32.334–37.906 | 80.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 162.846 | 158.903–269.723 | 92.36 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 710.135 | 704.795–797.373 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.153 | 42.838–45.149 | 83.87 | equal | 16.08× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1136.423 | 1125.646–1248.423 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.403 | 51.104–55.902 | 85.08 | equal | 21.69× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 207.137 | 200.912–330.979 | 97.16 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.484 | 3.379–3.537 | 75.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.488 | 23.990–24.584 | 61.85 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.524 | 2.484–2.668 | 77.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.317 | 28.054–28.947 | 110.98 | reference | — | — | — |
| literal-type | 32 | candidate | 2.721 | 2.678–2.752 | 110.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.884 | 3.792–4.068 | 110.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.295 | 6.167–6.598 | 171.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.074 | 57.886–60.318 | 171.90 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.785 | 3.720–3.840 | 183.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.932 | 7.698–8.057 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.813 | 4.613–4.959 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.646 | 73.158–74.136 | 319.46 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.764 | 8.527–8.925 | 485.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.559 | 17.262–17.758 | 485.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.533 | 199.358–239.366 | 485.72 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.738 | 258.718–302.762 | 953.79 | reference | — | — | — |
| literal-type | 512 | candidate | 12.431 | 12.195–12.580 | 953.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.462 | 23.046–23.889 | 953.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.777 | 31.308–32.527 | 1558.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.094 | 377.392–471.325 | 1558.68 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.706 | 14.420–15.169 | 1558.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.967 | 43.271–44.981 | 2470.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 503.655 | 500.755–510.344 | 2470.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.895 | 21.392–22.428 | 2470.57 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
