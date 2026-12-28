# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T15:14:56.766889+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `875f7b85b06171c6d63db7c32254f5d4549ba1b6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.957 | 6.103–13.521 | 60.70 | equal | 11.40× | — | — |
| pipeline_rdfs | 100 | python-reference | 79.337 | 71.507–108.991 | 59.14 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.008 | 18.429–22.640 | 61.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.184 | 7.860–11.101 | 61.31 | equal | 21.49× | — | — |
| pipeline_owlrl | 100 | python-reference | 197.394 | 179.859–209.757 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 58.155 | 47.168–63.508 | 62.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 162.495 | 145.115–196.623 | 77.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 725.501 | 650.905–869.497 | 64.73 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.235 | 30.207–36.549 | 66.17 | equal | 21.19× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1097.765 | 985.458–1343.007 | 66.22 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.402 | 41.075–45.343 | 65.45 | equal | 25.29× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 187.515 | 165.832–244.199 | 78.66 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.836 | 3.638–4.027 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.250 | 20.307–26.245 | 47.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.421 | 2.320–2.580 | 57.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.598 | 22.982–24.212 | 47.38 | reference | — | — | — |
| literal-type | 32 | candidate | 2.562 | 2.441–2.641 | 57.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.830 | 3.679–3.978 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.479 | 5.412–5.561 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.756 | 53.205–58.979 | 47.33 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.233 | 3.180–3.337 | 57.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.779 | 6.688–6.943 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.827 | 4.501–11.505 | 58.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 62.535 | 61.866–64.188 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.974 | 7.614–8.599 | 60.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.330 | 17.293–39.962 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.177 | 168.179–217.720 | 49.02 | reference | — | — | — |
| literal-type | 512 | python-reference | 221.273 | 218.920–254.612 | 49.27 | reference | — | — | — |
| literal-type | 512 | candidate | 12.297 | 11.270–13.833 | 60.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.532 | 21.791–30.805 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 37.907 | 29.269–51.410 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.412 | 346.418–417.251 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.064 | 13.495–22.463 | 63.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 50.300 | 46.892–71.627 | 63.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 640.187 | 528.515–736.775 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.490 | 19.712–25.107 | 63.70 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
