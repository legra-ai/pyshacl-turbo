# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T23:59:34.840465+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `4847a8fb95c7f5e798893e407c7d764bb53dc069`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.433 | 8.243–8.599 | 80.27 | equal | 10.91× | — | — |
| pipeline_rdfs | 100 | python-reference | 92.015 | 91.088–96.714 | 55.49 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.261 | 25.525–30.194 | 77.72 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.871 | 11.378–15.752 | 81.22 | equal | 18.19× | — | — |
| pipeline_owlrl | 100 | python-reference | 215.924 | 214.031–224.015 | 55.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 46.755 | 43.023–48.412 | 80.69 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 217.267 | 213.344–310.547 | 93.08 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 980.527 | 959.184–1047.323 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.762 | 54.014–56.443 | 83.86 | equal | 17.91× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1493.601 | 1477.178–1625.999 | 62.01 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 65.011 | 64.351–66.339 | 84.96 | equal | 22.97× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 291.883 | 289.431–402.444 | 97.22 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.731 | 4.650–4.770 | 75.37 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.058 | 31.775–32.234 | 61.72 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.176 | 3.092–3.320 | 77.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.027 | 35.967–37.529 | 110.85 | reference | — | — | — |
| literal-type | 32 | candidate | 3.509 | 3.465–3.601 | 110.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.232 | 5.160–5.411 | 110.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.385 | 8.319–8.503 | 171.76 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.356 | 77.554–80.070 | 171.76 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.744 | 4.648–4.828 | 182.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.439 | 10.289–10.639 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.895 | 5.830–6.021 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 96.892 | 96.209–100.281 | 319.39 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.553 | 10.406–10.765 | 485.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.603 | 22.474–22.859 | 485.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 266.978 | 263.529–310.903 | 485.63 | reference | — | — | — |
| literal-type | 512 | python-reference | 346.081 | 340.322–385.487 | 953.68 | reference | — | — | — |
| literal-type | 512 | candidate | 14.884 | 14.623–15.327 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.248 | 30.818–31.522 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 42.052 | 41.358–42.527 | 1558.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 508.571 | 501.178–603.873 | 1558.62 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.080 | 17.707–18.512 | 1558.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 58.797 | 58.632–59.328 | 2470.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 661.737 | 646.182–669.973 | 2470.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.672 | 26.399–26.879 | 2470.52 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
