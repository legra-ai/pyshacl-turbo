# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T18:03:46.117077+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b992b579bc68c7c1cb4636657377c19413a3d61d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.446 | 8.200–8.637 | 81.45 | equal | 10.49× | — | — |
| pipeline_rdfs | 100 | python-reference | 88.621 | 87.654–92.359 | 55.62 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.027 | 24.649–28.726 | 78.11 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.514 | 12.086–16.021 | 83.48 | equal | 16.70× | — | — |
| pipeline_owlrl | 100 | python-reference | 209.044 | 204.643–212.545 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.030 | 41.114–45.819 | 80.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 208.237 | 200.417–319.115 | 93.20 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 906.904 | 896.298–1011.821 | 61.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.172 | 54.635–57.118 | 85.01 | equal | 16.15× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1470.917 | 1449.071–1596.685 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 66.505 | 65.402–66.867 | 87.31 | equal | 22.12× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 267.083 | 260.084–389.775 | 97.28 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.517 | 4.401–4.636 | 74.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 31.397 | 31.098–32.197 | 61.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.177 | 3.069–3.363 | 79.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.967 | 35.780–36.068 | 110.84 | reference | — | — | — |
| literal-type | 32 | candidate | 3.556 | 3.448–3.603 | 110.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.067 | 4.969–5.238 | 110.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.989 | 7.940–8.177 | 171.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 75.567 | 74.743–76.544 | 171.81 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.847 | 4.748–5.026 | 182.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.039 | 9.833–10.157 | 319.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.104 | 5.961–6.190 | 319.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 93.763 | 93.504–95.509 | 319.40 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.917 | 10.691–11.250 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.388 | 22.027–26.030 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 257.007 | 254.578–296.149 | 485.58 | reference | — | — | — |
| literal-type | 512 | python-reference | 338.774 | 332.362–378.383 | 953.61 | reference | — | — | — |
| literal-type | 512 | candidate | 16.148 | 15.492–16.895 | 953.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 30.216 | 29.793–30.646 | 953.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 40.857 | 40.465–41.259 | 1558.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 486.196 | 484.770–597.324 | 1558.68 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.715 | 18.308–19.041 | 1558.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 56.192 | 55.323–57.134 | 2470.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 639.897 | 632.119–660.526 | 2470.62 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.125 | 27.684–28.846 | 2470.62 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
