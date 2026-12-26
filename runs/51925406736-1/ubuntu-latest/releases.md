# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T09:20:02.477504+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `5fe40c06803e6629bd0eb27709fc4e0820aeda2b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.520 | 6.389–7.064 | 81.04 | equal | 11.18× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.872 | 71.822–76.447 | 55.70 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.251 | 19.744–23.700 | 79.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.417 | 9.124–9.723 | 81.73 | equal | 17.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.441 | 166.031–169.252 | 55.90 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 36.092 | 33.535–37.559 | 81.99 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 168.582 | 165.572–242.900 | 94.72 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 738.575 | 731.190–820.770 | 61.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.825 | 41.983–44.159 | 84.57 | equal | 17.25× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1157.724 | 1146.270–1258.220 | 62.23 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.730 | 49.894–51.819 | 85.55 | equal | 22.82× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 226.498 | 224.730–322.066 | 98.44 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.466 | 3.407–3.757 | 76.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.459 | 23.905–25.591 | 61.63 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.397 | 2.335–2.547 | 78.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.357 | 27.819–28.854 | 110.63 | reference | — | — | — |
| literal-type | 32 | candidate | 2.625 | 2.548–3.079 | 110.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.872 | 3.800–3.996 | 110.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.292 | 6.161–6.568 | 171.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.224 | 59.570–61.815 | 171.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.920 | 3.641–4.007 | 183.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.007 | 7.719–8.302 | 319.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.430 | 4.375–4.779 | 319.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.965 | 73.458–75.941 | 319.51 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.267 | 7.951–8.615 | 485.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.307 | 16.606–17.779 | 485.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 204.435 | 199.842–237.302 | 485.72 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.116 | 259.454–293.567 | 953.77 | reference | — | — | — |
| literal-type | 512 | candidate | 11.629 | 11.442–11.839 | 953.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.491 | 23.043–23.880 | 953.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.413 | 31.771–32.737 | 1558.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 389.093 | 377.839–448.684 | 1558.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.064 | 13.777–14.554 | 1558.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.999 | 44.665–45.863 | 2470.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 500.652 | 492.333–506.715 | 2470.62 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.684 | 20.407–20.995 | 2470.62 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
