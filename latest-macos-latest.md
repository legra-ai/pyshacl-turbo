# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T08:25:49.228081+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `2e601689d317883f436817371f54e6fd5a67d1c8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.253 | 7.029–8.264 | 58.64 | equal | 9.74× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.646 | 64.378–79.439 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.950 | 20.224–23.050 | 54.48 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.802 | 16.436–23.518 | 59.28 | equal | 12.08× | — | — |
| pipeline_owlrl | 100 | python-reference | 215.109 | 170.149–271.184 | 59.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 56.116 | 47.856–88.323 | 56.64 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 286.386 | 239.641–342.580 | 106.98 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1045.670 | 870.593–1179.013 | 65.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.123 | 58.303–72.191 | 64.27 | equal | 17.39× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1219.299 | 1134.173–1677.317 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 100.889 | 88.229–104.888 | 63.66 | equal | 12.09× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 384.459 | 308.605–445.345 | 116.84 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.206 | 24.670–40.650 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.992 | 4.665–6.690 | 56.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.060 | 24.448–41.605 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 4.695 | 4.519–10.389 | 56.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 67.334 | 54.764–82.460 | 47.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.219 | 6.903–8.737 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.431 | 8.755–21.081 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.538 | 67.668–78.699 | 47.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.994 | 15.804–27.179 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 184.666 | 177.352–235.403 | 49.38 | reference | — | — | — |
| literal-type | 512 | python-reference | 229.341 | 226.046–260.654 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 24.207 | 21.307–44.590 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 368.969 | 346.943–580.661 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.593 | 28.164–36.761 | 62.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 512.598 | 453.304–673.435 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.981 | 38.760–48.267 | 63.05 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.17, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
