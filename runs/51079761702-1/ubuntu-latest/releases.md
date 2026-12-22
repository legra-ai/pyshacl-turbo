# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T15:30:53.467564+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.869 | 6.183–7.088 | 79.56 | equal | 10.36× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.191 | 70.039–75.125 | 55.65 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.137 | 19.657–22.879 | 78.85 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.174 | 8.985–12.337 | 81.63 | equal | 17.97× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.848 | 163.943–168.248 | 55.98 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.335 | 32.908–36.830 | 81.31 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 170.411 | 168.826–250.813 | 94.02 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 731.998 | 720.281–801.495 | 61.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.279 | 42.416–44.031 | 83.23 | equal | 16.91× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1156.329 | 1131.277–1238.096 | 62.21 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.901 | 50.005–51.750 | 85.49 | equal | 22.72× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 226.303 | 222.806–320.129 | 97.86 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.602 | 3.436–3.688 | 75.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.903 | 24.349–25.052 | 61.60 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.347 | 2.331–2.497 | 78.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.722 | 28.306–29.069 | 110.60 | reference | — | — | — |
| literal-type | 32 | candidate | 2.590 | 2.557–2.774 | 110.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.913 | 3.800–4.149 | 110.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.229 | 6.073–6.586 | 171.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.450 | 59.710–62.503 | 171.71 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.817 | 3.619–3.866 | 183.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.802 | 7.681–8.107 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.783 | 4.649–4.916 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.285 | 74.528–75.896 | 319.46 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.254 | 8.116–9.063 | 485.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.281 | 17.068–17.865 | 485.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.452 | 197.872–245.612 | 485.67 | reference | — | — | — |
| literal-type | 512 | python-reference | 267.589 | 262.359–308.920 | 953.85 | reference | — | — | — |
| literal-type | 512 | candidate | 11.573 | 11.066–11.899 | 953.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.770 | 23.503–23.993 | 953.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.279 | 31.927–32.722 | 1558.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 390.840 | 382.790–456.867 | 1558.72 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.035 | 13.527–14.456 | 1558.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.543 | 44.940–45.829 | 2470.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 500.199 | 492.684–512.581 | 2470.69 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.484 | 20.149–20.916 | 2470.69 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.36, rdflib-turbo 0.2.20

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
