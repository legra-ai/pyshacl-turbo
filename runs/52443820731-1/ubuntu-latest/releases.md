# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T04:11:52.732644+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `1f3cc2eeec4a46019861bbf264b20fd5373c5338`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.235 | 7.126–7.617 | 84.27 | equal | 10.98× | — | — |
| pipeline_rdfs | 100 | python-reference | 79.411 | 78.399–83.872 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.899 | 22.279–27.247 | 76.59 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.249 | 10.034–10.322 | 84.74 | equal | 17.72× | — | — |
| pipeline_owlrl | 100 | python-reference | 181.662 | 179.000–184.992 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 41.057 | 37.118–42.469 | 79.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 190.810 | 187.705–283.281 | 91.94 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 810.826 | 801.870–905.583 | 60.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.528 | 43.593–45.649 | 87.87 | equal | 18.21× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1331.014 | 1258.012–1460.717 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 53.439 | 52.271–55.249 | 88.73 | equal | 24.91× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 254.930 | 250.567–365.137 | 95.50 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.922 | 3.842–4.128 | 72.99 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.527 | 26.217–27.466 | 61.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.828 | 2.788–2.885 | 80.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 31.436 | 30.826–32.001 | 96.89 | reference | — | — | — |
| literal-type | 32 | candidate | 3.105 | 3.047–3.169 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.308 | 4.284–4.375 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.931 | 6.887–7.091 | 177.96 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 66.533 | 65.924–70.483 | 177.96 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.071 | 3.996–4.137 | 182.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.744 | 8.613–8.918 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.071 | 4.948–5.299 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 83.267 | 81.468–84.114 | 319.39 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.892 | 8.788–9.151 | 485.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.874 | 18.498–19.387 | 485.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 225.540 | 221.264–271.586 | 485.57 | reference | — | — | — |
| literal-type | 512 | python-reference | 290.593 | 287.731–338.711 | 971.32 | reference | — | — | — |
| literal-type | 512 | candidate | 12.743 | 12.515–12.852 | 971.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.893 | 25.409–26.448 | 971.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.452 | 34.937–36.038 | 1573.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 421.805 | 415.106–509.350 | 1573.16 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.293 | 14.888–15.695 | 1573.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 49.971 | 49.454–50.656 | 2470.74 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 564.183 | 557.011–568.550 | 2470.74 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.572 | 22.453–23.170 | 2470.74 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
