# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T14:38:02.254246+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.110 | 5.674–8.483 | 59.73 | equal | 9.62× | — | — |
| pipeline_rdfs | 100 | python-reference | 58.751 | 57.057–66.958 | 59.14 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.318 | 17.763–27.325 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.647 | 7.993–10.676 | 60.22 | equal | 15.91× | — | — |
| pipeline_owlrl | 100 | python-reference | 137.577 | 136.075–152.318 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.262 | 29.964–43.525 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 136.937 | 124.255–183.311 | 77.44 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 644.362 | 630.179–712.297 | 65.12 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 39.989 | 35.483–67.488 | 65.30 | equal | 16.11× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1015.023 | 989.010–1488.051 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 44.867 | 43.644–49.037 | 64.22 | equal | 22.62× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 224.985 | 180.920–300.781 | 78.89 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.446 | 3.936–6.256 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.562 | 20.996–23.143 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.609 | 2.461–2.681 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.099 | 23.585–27.006 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 2.733 | 2.692–2.964 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.379 | 4.158–4.731 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.002 | 5.779–6.304 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.737 | 48.143–51.959 | 47.81 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.022 | 3.732–4.223 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.129 | 6.900–8.796 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.190 | 4.149–4.577 | 57.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.876 | 61.772–78.733 | 47.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.097 | 7.122–9.830 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.923 | 15.978–19.649 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 171.496 | 164.681–206.640 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 218.573 | 214.805–249.523 | 49.38 | reference | — | — | — |
| literal-type | 512 | candidate | 10.680 | 10.301–10.843 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.486 | 20.161–21.988 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.806 | 28.024–33.856 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 341.949 | 322.777–438.199 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.879 | 12.524–13.211 | 62.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.580 | 36.300–40.431 | 63.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 451.066 | 423.825–476.178 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.057 | 18.790–21.725 | 63.12 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.36, rdflib-turbo 0.2.20

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
