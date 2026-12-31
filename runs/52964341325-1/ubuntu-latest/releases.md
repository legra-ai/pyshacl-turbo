# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T12:46:32.266666+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.030 | 4.842–5.194 | 91.88 | equal | 10.40× | — | — |
| pipeline_rdfs | 100 | python-reference | 52.323 | 51.756–56.996 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.401 | 14.035–16.622 | 78.13 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.495 | 7.332–9.716 | 92.84 | equal | 16.27× | — | — |
| pipeline_owlrl | 100 | python-reference | 121.977 | 121.633–124.756 | 55.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.271 | 25.106–28.332 | 81.07 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 119.981 | 116.681–209.078 | 93.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 533.002 | 519.653–649.721 | 61.07 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.878 | 32.448–34.669 | 95.42 | equal | 15.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 817.757 | 814.190–914.309 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.157 | 38.782–41.774 | 96.71 | equal | 20.36× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 163.691 | 158.968–255.523 | 97.72 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1681.527 | 1655.986–1784.168 | 249.39 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 13573.013 | 13468.147–13741.910 | 126.36 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 342.587 | 334.498–749.818 | 135.35 | equal | 39.62× | — | — |
| pipeline_owlrl | 10000 | python-reference | 8533.609 | 8325.301–8787.828 | 134.65 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 411.240 | 395.350–787.100 | 137.00 | equal | 20.75× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2230.938 | 2157.281–2386.425 | 259.10 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.822 | 2.788–2.847 | 173.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.210 | 17.029–17.372 | 173.95 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.904 | 1.865–1.960 | 173.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.194 | 3.094–3.245 | 223.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.130 | 2.083–2.218 | 223.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 19.979 | 19.837–20.300 | 223.24 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.867 | 2.789–3.014 | 281.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.187 | 4.951–5.250 | 281.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.855 | 41.296–43.750 | 281.25 | reference | — | — | — |
| literal-type | 128 | python-reference | 52.423 | 52.065–54.962 | 414.12 | reference | — | — | — |
| literal-type | 128 | candidate | 3.986 | 3.915–4.127 | 414.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.510 | 6.385–7.227 | 414.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.406 | 14.073–15.378 | 581.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 146.492 | 140.248–182.571 | 581.85 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.165 | 6.967–7.315 | 581.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 19.990 | 19.732–21.516 | 1050.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 181.340 | 179.167–214.561 | 1050.22 | reference | — | — | — |
| literal-type | 512 | candidate | 9.761 | 9.632–10.512 | 1050.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 11.687 | 11.403–11.921 | 1656.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 266.885 | 261.584–348.825 | 1656.26 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 25.955 | 25.543–27.194 | 1656.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.939 | 36.107–38.127 | 2549.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 17.528 | 17.095–18.322 | 2549.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 352.822 | 344.640–355.806 | 2549.61 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
