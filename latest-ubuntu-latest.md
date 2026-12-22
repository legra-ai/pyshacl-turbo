# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T18:38:33.930360+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `17294b7e8c8fd17b1d6986f60230aa40c1e9b7a3`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.968 | 5.850–6.429 | 81.45 | equal | 8.93× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.275 | 52.726–57.435 | 55.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.128 | 16.463–19.697 | 77.66 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.813 | 8.721–12.278 | 83.38 | equal | 14.81× | — | — |
| pipeline_owlrl | 100 | python-reference | 130.511 | 128.491–133.736 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.170 | 28.922–41.923 | 80.20 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 133.045 | 128.887–267.966 | 93.00 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 582.140 | 567.475–731.936 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.797 | 36.827–40.265 | 85.02 | equal | 15.00× | — | — |
| pipeline_owlrl | 1000 | python-reference | 915.427 | 899.794–1096.589 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.761 | 44.081–47.147 | 87.31 | equal | 20.00× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 191.340 | 187.610–347.389 | 96.96 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.202 | 3.121–3.420 | 74.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.769 | 18.435–24.370 | 61.68 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.221 | 2.139–2.271 | 79.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.207 | 21.882–22.768 | 110.93 | reference | — | — | — |
| literal-type | 32 | candidate | 2.433 | 2.319–2.568 | 110.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.649 | 3.512–3.716 | 110.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.863 | 5.753–6.006 | 171.87 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 46.767 | 46.259–47.961 | 171.87 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.271 | 3.258–3.481 | 183.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.382 | 7.292–7.530 | 319.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.429 | 4.261–5.001 | 319.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 57.390 | 56.878–58.581 | 319.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.516 | 7.333–7.894 | 485.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.880 | 15.780–16.636 | 485.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 156.742 | 156.021–216.417 | 485.64 | reference | — | — | — |
| literal-type | 512 | python-reference | 205.129 | 203.243–258.497 | 953.70 | reference | — | — | — |
| literal-type | 512 | candidate | 10.802 | 10.497–10.934 | 953.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.566 | 21.962–22.664 | 953.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.538 | 29.143–30.243 | 1558.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 303.033 | 293.713–423.524 | 1558.54 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.026 | 12.410–25.915 | 1558.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.518 | 40.103–43.379 | 2470.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 390.511 | 388.026–398.661 | 2470.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.620 | 18.060–19.154 | 2470.52 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
