# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T03:07:56.984009+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9b338c6cc9aa24494b7bfeb3bd87ac36ca47206d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.238 | 5.099–5.617 | 80.91 | equal | 9.66× | — | — |
| pipeline_rdfs | 100 | python-reference | 50.583 | 50.333–52.332 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 13.764 | 13.559–15.534 | 78.92 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.170 | 7.047–7.265 | 81.66 | equal | 16.97× | — | — |
| pipeline_owlrl | 100 | python-reference | 121.677 | 120.619–123.974 | 55.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.562 | 25.138–29.102 | 81.32 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 116.762 | 112.992–211.722 | 94.29 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 514.310 | 499.260–596.989 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.953 | 33.182–36.278 | 84.40 | equal | 14.71× | — | — |
| pipeline_owlrl | 1000 | python-reference | 827.587 | 792.227–897.178 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.222 | 39.567–55.563 | 85.43 | equal | 20.58× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 161.004 | 158.915–284.813 | 97.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.816 | 2.723–3.034 | 76.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.030 | 16.847–17.333 | 61.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.943 | 1.861–2.037 | 77.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.556 | 20.121–21.028 | 110.59 | reference | — | — | — |
| literal-type | 32 | candidate | 2.027 | 1.988–2.063 | 110.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.156 | 3.070–3.195 | 110.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.063 | 4.966–5.086 | 171.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.688 | 43.260–44.175 | 171.45 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.890 | 2.810–2.960 | 182.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.639 | 6.510–6.717 | 319.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.515 | 3.391–3.597 | 319.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 52.013 | 51.898–52.434 | 319.31 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.560 | 6.379–6.866 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.040 | 13.847–14.442 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 139.667 | 137.721–181.318 | 485.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 180.637 | 179.488–213.292 | 953.58 | reference | — | — | — |
| literal-type | 512 | candidate | 9.575 | 9.198–9.858 | 953.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 19.814 | 19.511–20.398 | 953.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 25.973 | 25.725–26.846 | 1558.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 269.203 | 262.105–376.751 | 1558.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.281 | 10.918–11.644 | 1558.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.567 | 36.121–37.058 | 2470.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 355.709 | 353.230–367.505 | 2470.33 | reference | — | — | — |
| literal-type | 1000 | candidate | 16.752 | 16.479–17.959 | 2470.33 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.41, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
