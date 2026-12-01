# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T00:43:45.206097+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `e1b920114ee589dfc579dcec8a98c58cdc676c2e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.395 | 7.184–7.597 | 80.10 | equal | 9.20× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.069 | 67.198–71.157 | 55.63 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.184 | 21.032–25.267 | 54.12 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.427 | 16.232–16.465 | 80.83 | equal | 9.94× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.343 | 162.286–168.352 | 55.91 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.295 | 32.859–36.695 | 54.03 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 214.883 | 208.092–300.776 | 82.43 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 707.810 | 702.684–786.891 | 61.19 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.774 | 53.214–55.487 | 83.94 | equal | 12.92× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1117.523 | 1105.458–1212.537 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 102.960 | 102.806–104.443 | 84.72 | equal | 10.85× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 289.210 | 283.613–356.575 | 88.93 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.824 | 24.646–25.601 | 52.42 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.026 | 3.943–4.038 | 77.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.923 | 27.646–29.808 | 86.29 | reference | — | — | — |
| literal-type | 32 | candidate | 4.493 | 4.447–4.605 | 95.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.040 | 58.737–60.281 | 120.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.675 | 6.660–6.804 | 120.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.278 | 8.226–8.501 | 229.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 77.557 | 77.278–80.452 | 229.08 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.761 | 17.459–18.035 | 340.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.480 | 200.346–233.249 | 340.31 | reference | — | — | — |
| literal-type | 512 | python-reference | 257.546 | 254.770–292.624 | 656.47 | reference | — | — | — |
| literal-type | 512 | candidate | 23.871 | 23.663–24.074 | 656.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.009 | 372.699–464.273 | 1064.70 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.957 | 31.714–32.392 | 1064.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 499.588 | 497.448–506.091 | 1660.33 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.223 | 43.700–44.697 | 1660.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-historical: owlrl-turbo 0.1.0a2, pyshacl-turbo 0.2.4, rdflib-turbo 0.1.0a2
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
