# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T01:42:28.357173+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `457445c4efed04b415c8f94717f4a89507c2c03a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.138 | 5.852–14.417 | 61.27 | equal | 9.30× | — | — |
| pipeline_rdfs | 100 | python-reference | 94.267 | 76.514–109.856 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 29.909 | 22.531–46.513 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.382 | 9.670–15.717 | 61.78 | equal | 25.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 264.921 | 206.421–314.812 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 50.960 | 34.431–61.723 | 62.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 216.135 | 171.509–270.379 | 77.98 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 983.923 | 799.987–1107.986 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.153 | 44.451–70.393 | 66.72 | equal | 17.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1351.617 | 1269.098–1625.048 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 57.198 | 53.276–72.930 | 65.92 | equal | 23.63× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 324.792 | 272.210–381.397 | 78.91 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 6.277 | 4.783–7.705 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 48.753 | 29.508–59.911 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.218 | 2.823–6.469 | 58.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 48.951 | 42.380–80.394 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 4.217 | 2.987–6.523 | 58.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.190 | 4.832–10.620 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.186 | 6.841–9.664 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.383 | 55.752–67.236 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.643 | 4.198–6.442 | 58.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.743 | 6.786–11.309 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.559 | 4.422–4.704 | 58.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 72.019 | 68.886–82.044 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.283 | 8.312–10.225 | 61.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.527 | 15.737–21.181 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 195.302 | 185.248–236.824 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 330.369 | 277.170–403.920 | 49.72 | reference | — | — | — |
| literal-type | 512 | candidate | 12.234 | 10.465–16.751 | 61.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.941 | 22.399–31.425 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.044 | 28.343–37.923 | 63.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 402.760 | 346.229–480.366 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 16.671 | 13.553–19.607 | 63.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.983 | 38.290–64.259 | 63.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 560.236 | 513.224–578.460 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.845 | 19.168–26.997 | 64.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.46, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
