# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T13:00:49.001234+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `c26469317bf92dae76d6c60b3d4db21b591a55b1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.898 | 6.201–13.098 | 59.25 | equal | 12.02× | — | — |
| pipeline_rdfs | 100 | python-reference | 82.901 | 66.393–109.421 | 59.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.274 | 20.233–28.233 | 54.61 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.252 | 17.532–30.049 | 59.81 | equal | 8.09× | — | — |
| pipeline_owlrl | 100 | python-reference | 155.840 | 143.065–172.773 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 37.936 | 31.703–44.497 | 57.03 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 258.414 | 201.213–308.634 | 110.08 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 899.958 | 781.380–1004.300 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.251 | 43.281–59.550 | 64.83 | equal | 18.65× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1199.803 | 1126.050–1325.903 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 103.347 | 95.581–116.600 | 64.41 | equal | 11.61× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 351.944 | 290.126–448.336 | 117.45 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 33.926 | 26.785–36.803 | 47.78 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.730 | 4.609–7.554 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.948 | 25.802–46.229 | 47.83 | reference | — | — | — |
| literal-type | 32 | candidate | 5.214 | 4.844–11.942 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 66.778 | 53.355–70.503 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.099 | 6.843–14.599 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 13.187 | 8.244–15.745 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 69.464 | 66.212–74.893 | 47.80 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 25.286 | 21.245–32.864 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.165 | 192.325–268.984 | 49.41 | reference | — | — | — |
| literal-type | 512 | python-reference | 279.348 | 249.003–299.711 | 49.73 | reference | — | — | — |
| literal-type | 512 | candidate | 23.275 | 22.201–25.605 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.859 | 358.278–563.946 | 51.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.449 | 28.591–29.743 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 469.479 | 444.671–557.847 | 52.19 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.268 | 40.160–67.769 | 63.44 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.31, rdflib-turbo 0.2.8

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
