# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T21:06:12.417672+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b577f2ab82f931695a0b2c43c589f894ea166c54`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.232 | 7.673–8.473 | 81.97 | equal | 11.62× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.657 | 94.587–98.553 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 24.938 | 24.555–28.327 | 77.83 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.428 | 11.145–14.444 | 82.65 | equal | 19.33× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.874 | 219.707–224.343 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.228 | 40.749–44.361 | 80.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 205.530 | 202.703–283.731 | 92.90 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 993.776 | 986.054–1076.048 | 60.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.228 | 52.679–54.996 | 85.41 | equal | 18.33× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1513.728 | 1505.800–1609.891 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.843 | 63.107–64.510 | 86.48 | equal | 23.71× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 266.415 | 260.242–365.054 | 97.07 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.259 | 4.226–4.501 | 75.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.941 | 32.475–33.159 | 61.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.028 | 2.955–3.214 | 78.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.626 | 37.184–38.366 | 110.98 | reference | — | — | — |
| literal-type | 32 | candidate | 3.345 | 3.303–3.413 | 110.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.829 | 4.716–5.095 | 110.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.649 | 7.483–7.851 | 171.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.276 | 80.388–81.969 | 171.89 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.595 | 4.455–4.771 | 183.10 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.732 | 9.427–9.908 | 319.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.830 | 5.722–6.152 | 319.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 98.911 | 98.659–100.751 | 319.48 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.608 | 10.201–10.828 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.205 | 20.915–21.539 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 266.044 | 264.550–299.562 | 485.74 | reference | — | — | — |
| literal-type | 512 | python-reference | 347.843 | 346.469–382.498 | 953.89 | reference | — | — | — |
| literal-type | 512 | candidate | 15.179 | 14.893–15.431 | 953.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.576 | 28.093–29.525 | 953.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.132 | 38.065–38.952 | 1558.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 514.651 | 508.803–588.315 | 1558.67 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 17.913 | 17.529–18.817 | 1558.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.219 | 52.374–55.066 | 2470.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 663.737 | 660.664–685.383 | 2470.64 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.972 | 26.377–27.899 | 2470.64 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.39, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
