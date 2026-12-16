# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T01:37:18.318805+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `29c523a828201bf1479a19425e5586023089474a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.375 | 7.712–17.918 | 59.27 | equal | 5.57× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.318 | 60.888–70.730 | 59.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.525 | 19.571–25.429 | 54.58 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.508 | 15.953–18.703 | 59.58 | equal | 10.25× | — | — |
| pipeline_owlrl | 100 | python-reference | 169.205 | 145.529–197.604 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.064 | 29.591–36.335 | 56.67 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 207.074 | 190.864–266.854 | 107.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 738.815 | 684.619–857.478 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.184 | 48.237–71.166 | 64.91 | equal | 12.28× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1173.306 | 1064.116–1435.402 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 93.533 | 89.421–116.095 | 64.09 | equal | 12.54× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 294.890 | 276.670–344.684 | 117.08 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.773 | 23.873–27.165 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.117 | 4.624–10.927 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.534 | 23.603–36.239 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 5.403 | 5.147–7.071 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.596 | 51.630–58.651 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.750 | 6.452–9.236 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.353 | 8.599–11.398 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.679 | 65.448–102.290 | 47.58 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.245 | 17.427–23.131 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 218.905 | 178.994–276.293 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 245.492 | 242.145–283.979 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 24.218 | 22.851–32.715 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 512.130 | 366.618–551.271 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.634 | 31.041–54.466 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 496.457 | 465.442–520.571 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.081 | 39.206–42.919 | 63.45 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
