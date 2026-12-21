# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T21:07:11.466055+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `94321c60c69716fd875840f7490a705f6265b95c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.981 | 7.527–8.124 | 81.98 | equal | 8.15× | — | — |
| pipeline_rdfs | 100 | python-reference | 65.068 | 64.289–67.820 | 55.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 20.199 | 19.892–25.773 | 78.12 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.694 | 19.111–23.086 | 83.08 | equal | 8.12× | — | — |
| pipeline_owlrl | 100 | python-reference | 159.974 | 157.465–162.227 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 38.293 | 35.196–40.446 | 80.85 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 167.536 | 162.927–313.564 | 93.90 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 690.586 | 683.349–821.617 | 60.93 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.383 | 50.720–54.058 | 85.44 | equal | 13.44× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1126.855 | 1095.576–1261.712 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 119.971 | 117.519–122.344 | 87.17 | equal | 9.39× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 228.056 | 221.665–385.655 | 97.39 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.589 | 4.546–4.689 | 76.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.900 | 22.559–23.288 | 61.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.137 | 3.998–4.212 | 79.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.094 | 26.692–27.322 | 110.68 | reference | — | — | — |
| literal-type | 32 | candidate | 4.388 | 4.243–4.575 | 110.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 5.023 | 4.878–5.079 | 110.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 7.836 | 7.558–8.029 | 171.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.163 | 54.912–57.168 | 171.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.058 | 6.928–7.225 | 182.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 9.574 | 9.295–9.680 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.903 | 8.837–9.225 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.850 | 70.339–71.746 | 319.32 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.464 | 18.802–19.987 | 485.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 20.136 | 20.052–20.406 | 485.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.228 | 192.089–253.375 | 485.39 | reference | — | — | — |
| literal-type | 512 | python-reference | 254.602 | 250.684–331.184 | 953.47 | reference | — | — | — |
| literal-type | 512 | candidate | 27.692 | 27.023–28.030 | 953.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 27.610 | 27.063–28.250 | 953.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 35.241 | 34.702–35.555 | 1558.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 365.814 | 356.443–479.933 | 1558.28 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 35.825 | 35.369–36.413 | 1558.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 50.955 | 49.135–51.704 | 2470.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 488.008 | 482.671–498.489 | 2470.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 50.977 | 49.007–52.014 | 2470.12 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
