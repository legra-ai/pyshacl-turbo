# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T18:07:23.756105+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `7c9c24685fa3a3ab621cc2d39481626ee5b1539e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.687 | 5.527–6.050 | 82.62 | equal | 8.87× | — | — |
| pipeline_rdfs | 100 | python-reference | 50.453 | 49.370–54.695 | 55.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.157 | 15.861–19.386 | 78.70 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.327 | 8.146–8.719 | 83.33 | equal | 14.88× | — | — |
| pipeline_owlrl | 100 | python-reference | 123.915 | 120.813–129.314 | 55.68 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.403 | 26.691–30.861 | 81.65 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 124.317 | 121.375–221.380 | 94.07 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 525.487 | 518.679–653.159 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 32.641 | 31.406–34.854 | 86.03 | equal | 16.10× | — | — |
| pipeline_owlrl | 1000 | python-reference | 837.559 | 825.405–967.258 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 39.091 | 38.091–41.802 | 87.27 | equal | 21.43× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 170.259 | 164.081–283.675 | 98.39 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.829 | 2.765–2.883 | 76.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.333 | 17.010–18.000 | 61.60 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.884 | 1.865–1.963 | 79.87 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.879 | 20.138–27.255 | 96.86 | reference | — | — | — |
| literal-type | 32 | candidate | 2.172 | 2.126–2.319 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.232 | 3.169–3.388 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.165 | 5.057–5.301 | 178.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.561 | 41.454–42.636 | 178.05 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.910 | 2.838–3.068 | 182.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.490 | 6.431–6.514 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.698 | 3.565–3.820 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 52.471 | 51.919–54.519 | 319.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.738 | 6.564–6.865 | 485.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.321 | 14.238–15.186 | 485.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 142.759 | 141.431–186.021 | 485.59 | reference | — | — | — |
| literal-type | 512 | python-reference | 185.513 | 185.108–227.768 | 971.23 | reference | — | — | — |
| literal-type | 512 | candidate | 9.842 | 9.395–10.252 | 971.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.561 | 20.484–20.873 | 971.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.332 | 26.643–27.953 | 1573.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 280.460 | 275.728–370.414 | 1573.05 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.711 | 11.273–12.383 | 1573.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.626 | 36.468–38.263 | 2470.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 364.353 | 357.275–370.964 | 2470.61 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.774 | 16.686–18.168 | 2470.61 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
