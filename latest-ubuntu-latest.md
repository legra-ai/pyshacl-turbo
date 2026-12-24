# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T04:01:52.533214+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `59175bf36549f838ee25b6d105bbff15f8146b0b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.613 | 6.443–7.260 | 80.49 | equal | 10.88× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.936 | 71.238–76.510 | 55.65 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.601 | 20.189–23.493 | 78.15 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.459 | 9.143–12.129 | 81.35 | equal | 17.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.704 | 163.457–167.538 | 55.91 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.997 | 33.086–37.625 | 80.86 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 167.579 | 165.895–249.003 | 93.48 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 741.168 | 734.517–816.801 | 61.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.661 | 41.792–43.768 | 83.99 | equal | 17.37× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1151.354 | 1149.785–1236.912 | 62.25 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.780 | 49.992–51.057 | 85.13 | equal | 22.67× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 224.760 | 222.362–315.230 | 97.37 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.510 | 3.411–3.677 | 75.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.391 | 24.056–24.812 | 61.79 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.345 | 2.327–2.511 | 77.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.002 | 27.767–28.319 | 110.79 | reference | — | — | — |
| literal-type | 32 | candidate | 2.580 | 2.543–2.946 | 110.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.878 | 3.791–4.130 | 110.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.373 | 6.175–6.427 | 171.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.080 | 59.942–62.956 | 171.94 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.739 | 3.500–3.926 | 183.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.888 | 7.617–8.104 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.637 | 4.363–4.866 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.753 | 73.640–76.631 | 319.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.093 | 7.758–8.375 | 485.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.056 | 16.900–17.548 | 485.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.121 | 200.117–234.845 | 485.71 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.162 | 260.348–291.593 | 953.82 | reference | — | — | — |
| literal-type | 512 | candidate | 11.646 | 11.386–11.874 | 953.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.366 | 22.972–23.543 | 953.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.167 | 31.922–32.388 | 1558.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.230 | 376.878–447.141 | 1558.69 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.868 | 13.370–14.119 | 1558.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.065 | 44.287–45.363 | 2470.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 505.754 | 502.186–510.469 | 2470.66 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.671 | 20.454–20.982 | 2470.66 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
