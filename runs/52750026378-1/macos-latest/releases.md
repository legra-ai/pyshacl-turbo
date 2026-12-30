# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T14:22:22.052724+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `5fe6bfb4d8c0cbade22123de0a0e59a422e05b27`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.211 | 4.748–12.370 | 61.98 | equal | 12.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.816 | 60.279–87.808 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.278 | 17.892–28.083 | 61.53 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.937 | 7.593–10.948 | 62.47 | equal | 16.82× | — | — |
| pipeline_owlrl | 100 | python-reference | 150.340 | 135.676–164.517 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 28.083 | 25.256–30.602 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 124.730 | 119.204–167.648 | 77.91 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 684.774 | 616.412–794.950 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.321 | 33.310–45.897 | 67.56 | equal | 18.85× | — | — |
| pipeline_owlrl | 1000 | python-reference | 991.589 | 923.286–1186.657 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 39.358 | 37.875–54.529 | 66.62 | equal | 25.19× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 229.054 | 158.024–268.940 | 78.94 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.164 | 3.074–3.347 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.212 | 19.097–21.130 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.102 | 2.043–2.237 | 58.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.315 | 21.780–26.213 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 2.349 | 2.291–2.771 | 58.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.448 | 3.319–3.909 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.322 | 5.959–7.505 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.047 | 46.662–52.002 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.207 | 3.078–3.320 | 58.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.631 | 6.430–7.093 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.280 | 3.938–5.844 | 58.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.075 | 59.183–72.478 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.093 | 7.920–11.000 | 61.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.339 | 14.078–15.929 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 165.985 | 161.639–195.827 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 273.163 | 232.257–306.569 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 11.775 | 10.010–14.085 | 61.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.957 | 19.017–25.524 | 60.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.992 | 25.922–31.461 | 63.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 361.471 | 333.424–459.027 | 51.62 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.570 | 13.201–16.958 | 64.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.601 | 33.592–39.455 | 63.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 400.233 | 388.881–430.113 | 52.00 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.550 | 17.081–22.977 | 64.67 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.55, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
