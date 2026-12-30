# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T14:14:45.591495+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `5fe6bfb4d8c0cbade22123de0a0e59a422e05b27`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.842 | 5.790–6.087 | 83.93 | equal | 9.20× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.733 | 53.476–57.165 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.858 | 16.438–26.594 | 77.16 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.805 | 8.603–9.457 | 84.53 | equal | 14.58× | — | — |
| pipeline_owlrl | 100 | python-reference | 128.353 | 128.081–137.226 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.424 | 28.744–31.517 | 79.68 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 138.997 | 134.892–268.739 | 92.48 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 577.991 | 569.046–696.423 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.074 | 35.926–47.599 | 87.46 | equal | 15.59× | — | — |
| pipeline_owlrl | 1000 | python-reference | 970.849 | 916.732–1111.165 | 62.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.267 | 43.701–47.102 | 88.20 | equal | 21.45× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 190.951 | 189.015–353.469 | 96.16 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.198 | 3.083–3.344 | 73.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.544 | 18.346–18.767 | 61.44 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.427 | 2.342–2.569 | 80.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.060 | 21.820–22.692 | 96.69 | reference | — | — | — |
| literal-type | 32 | candidate | 2.362 | 2.236–2.468 | 96.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.696 | 3.575–3.914 | 96.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.995 | 5.833–6.063 | 177.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 46.584 | 45.640–64.441 | 177.85 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.453 | 3.423–3.554 | 182.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.371 | 7.163–7.562 | 319.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.307 | 4.092–4.354 | 319.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 57.262 | 55.898–57.690 | 319.35 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.818 | 7.482–8.340 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.849 | 15.378–16.794 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 153.844 | 152.041–203.721 | 485.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 208.275 | 205.562–284.894 | 971.21 | reference | — | — | — |
| literal-type | 512 | candidate | 11.373 | 11.052–11.623 | 971.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.431 | 21.981–23.399 | 971.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.239 | 28.986–29.548 | 1573.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 300.281 | 295.258–424.781 | 1573.07 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.311 | 13.024–13.782 | 1573.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.071 | 38.882–45.198 | 2470.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 385.082 | 377.007–390.535 | 2470.64 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.809 | 18.605–19.600 | 2470.64 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.55, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
