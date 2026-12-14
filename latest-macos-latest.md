# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T14:08:08.475576+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7999ec1f78914e7eefecd5e36ef0821c74f37efe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.707 | 6.397–6.878 | 58.70 | equal | 8.11× | — | — |
| pipeline_rdfs | 100 | python-reference | 54.408 | 51.458–57.026 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 16.962 | 16.642–21.263 | 54.53 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.856 | 13.130–15.338 | 59.17 | equal | 9.05× | — | — |
| pipeline_owlrl | 100 | python-reference | 134.480 | 126.454–144.409 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 28.919 | 26.335–32.812 | 56.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 173.135 | 165.867–237.692 | 107.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 552.055 | 544.585–620.580 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.742 | 39.415–45.412 | 64.22 | equal | 12.92× | — | — |
| pipeline_owlrl | 1000 | python-reference | 922.544 | 898.626–1005.938 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 80.637 | 75.583–97.879 | 63.64 | equal | 11.44× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 224.506 | 210.103–268.693 | 116.81 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 18.325 | 17.160–18.685 | 47.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.370 | 3.186–3.506 | 56.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.343 | 20.125–24.093 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 4.502 | 4.268–4.864 | 56.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.449 | 42.344–52.671 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.909 | 5.814–6.308 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.073 | 6.983–7.624 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 57.078 | 56.841–60.457 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.002 | 14.760–15.602 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 181.949 | 179.410–249.697 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 228.316 | 216.786–243.494 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 20.378 | 19.771–22.717 | 59.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 302.174 | 293.497–363.693 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.177 | 26.133–28.822 | 62.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 406.890 | 380.335–428.378 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 35.416 | 32.523–37.156 | 63.09 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a10, pyshacl-turbo 0.10.23, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
