# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T16:20:25.889427+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `875f7b85b06171c6d63db7c32254f5d4549ba1b6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.460 | 6.294–6.763 | 82.48 | equal | 11.79× | — | — |
| pipeline_rdfs | 100 | python-reference | 76.149 | 75.124–79.992 | 55.59 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.123 | 21.558–25.697 | 76.94 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.646 | 9.540–9.697 | 83.33 | equal | 18.71× | — | — |
| pipeline_owlrl | 100 | python-reference | 180.450 | 178.775–184.886 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 39.156 | 36.373–40.278 | 80.17 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 183.311 | 180.250–259.273 | 92.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 828.771 | 794.295–882.627 | 60.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.527 | 43.037–44.379 | 86.07 | equal | 19.04× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1256.425 | 1254.309–1348.469 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.270 | 51.373–53.566 | 87.21 | equal | 24.04× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 245.768 | 244.405–329.829 | 96.71 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.863 | 3.814–4.099 | 74.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.661 | 26.130–26.938 | 61.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.662 | 2.621–2.713 | 79.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.417 | 30.034–30.629 | 96.85 | reference | — | — | — |
| literal-type | 32 | candidate | 2.918 | 2.852–2.994 | 96.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.335 | 4.304–4.469 | 96.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.055 | 6.932–7.378 | 178.01 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 66.127 | 64.777–69.517 | 178.01 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.902 | 3.837–4.040 | 182.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.659 | 8.567–8.803 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.899 | 4.760–5.058 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 81.799 | 80.351–84.029 | 319.32 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.982 | 8.815–9.131 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.826 | 18.750–19.147 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 221.646 | 216.583–254.230 | 485.55 | reference | — | — | — |
| literal-type | 512 | python-reference | 282.084 | 278.453–315.815 | 971.32 | reference | — | — | — |
| literal-type | 512 | candidate | 12.589 | 12.319–12.683 | 971.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 26.017 | 25.556–27.008 | 971.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.393 | 34.522–35.902 | 1573.13 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 424.288 | 411.304–479.631 | 1573.13 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.086 | 14.899–15.236 | 1573.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 49.555 | 48.550–50.719 | 2470.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 546.689 | 538.770–553.585 | 2470.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.157 | 21.784–22.574 | 2470.57 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
