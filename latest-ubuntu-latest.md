# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T01:25:32.435478+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `457445c4efed04b415c8f94717f4a89507c2c03a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.207 | 6.106–6.558 | 84.23 | equal | 11.01× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.314 | 67.912–70.679 | 55.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.333 | 18.826–21.953 | 78.09 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.017 | 8.802–9.158 | 84.72 | equal | 18.28× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.862 | 161.857–166.984 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.899 | 31.258–34.844 | 80.63 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 157.209 | 153.825–246.063 | 93.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 709.622 | 704.775–788.670 | 61.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.328 | 40.272–42.283 | 87.85 | equal | 17.17× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1140.845 | 1123.396–1228.856 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.583 | 48.449–49.556 | 88.68 | equal | 23.48× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 207.170 | 202.833–307.821 | 97.09 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.493 | 3.433–3.565 | 75.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.246 | 23.950–24.819 | 61.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.486 | 2.390–2.521 | 80.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.995 | 27.699–28.429 | 96.94 | reference | — | — | — |
| literal-type | 32 | candidate | 2.758 | 2.673–2.848 | 96.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.923 | 3.847–4.109 | 96.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.235 | 6.065–6.317 | 178.13 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.705 | 59.736–62.543 | 178.13 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.759 | 3.692–3.849 | 183.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.930 | 7.771–8.256 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.756 | 4.588–4.779 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.827 | 73.936–75.700 | 319.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.627 | 8.382–8.855 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.475 | 17.269–17.692 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.503 | 198.618–244.200 | 485.74 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.124 | 255.555–291.993 | 971.49 | reference | — | — | — |
| literal-type | 512 | candidate | 12.368 | 12.015–12.493 | 971.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.373 | 23.090–23.558 | 971.49 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.130 | 31.583–32.384 | 1573.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.749 | 379.629–465.590 | 1573.32 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.837 | 14.333–15.062 | 1573.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.263 | 42.847–44.348 | 2470.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 507.396 | 504.307–508.436 | 2470.79 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.703 | 21.329–22.270 | 2470.79 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.46, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
