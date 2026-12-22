# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T14:35:18.137618+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.903 | 7.780–8.127 | 79.44 | equal | 10.05× | — | — |
| pipeline_rdfs | 100 | python-reference | 79.454 | 77.932–86.293 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 23.141 | 22.592–26.746 | 77.35 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.176 | 10.780–15.433 | 81.50 | equal | 16.28× | — | — |
| pipeline_owlrl | 100 | python-reference | 181.899 | 179.637–188.056 | 55.68 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 41.634 | 38.568–43.701 | 79.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 208.906 | 195.753–338.653 | 92.46 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 834.454 | 828.151–964.226 | 60.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.829 | 49.039–50.834 | 83.07 | equal | 16.75× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1308.116 | 1271.937–1467.292 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 58.701 | 57.477–61.903 | 85.43 | equal | 22.28× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 277.809 | 263.101–424.527 | 96.40 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.494 | 4.208–4.608 | 74.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.022 | 26.393–27.462 | 61.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.773 | 2.660–2.817 | 77.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.614 | 30.446–31.106 | 110.73 | reference | — | — | — |
| literal-type | 32 | candidate | 3.084 | 2.960–3.349 | 110.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.326 | 4.247–4.481 | 110.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.785 | 7.333–8.107 | 171.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 66.480 | 65.298–68.697 | 171.53 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.405 | 4.313–4.663 | 182.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.418 | 9.244–9.743 | 319.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.369 | 4.991–5.438 | 319.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 82.136 | 81.481–84.022 | 319.21 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.515 | 9.298–9.867 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 20.554 | 19.825–21.892 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 224.737 | 218.157–264.381 | 485.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 290.236 | 282.069–364.743 | 953.65 | reference | — | — | — |
| literal-type | 512 | candidate | 13.844 | 13.415–14.178 | 953.65 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.016 | 27.130–28.747 | 953.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 39.388 | 37.627–40.278 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 428.727 | 413.257–522.383 | 1558.32 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.356 | 15.232–15.576 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 55.763 | 55.294–57.784 | 2470.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 587.179 | 549.497–617.779 | 2470.34 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.779 | 22.377–24.150 | 2470.34 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.36, rdflib-turbo 0.2.20

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
