# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-29T16:22:32.577852+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `c0a024fee1a3220d614e79a8b0d01fe20ed5c980`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.574 | 6.393–9.519 | 58.33 | equal | 11.39× | — | — |
| pipeline_rdfs | 100 | python-reference | 86.284 | 73.332–122.398 | 59.17 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.423 | 20.233–39.433 | 54.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.556 | 16.757–18.357 | 58.89 | equal | 9.79× | — | — |
| pipeline_owlrl | 100 | python-reference | 171.830 | 159.426–205.743 | 59.52 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.886 | 29.349–54.306 | 56.59 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 244.802 | 212.466–337.241 | 107.44 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 614.107 | 577.997–690.072 | 64.67 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 55.975 | 48.894–77.402 | 64.16 | equal | 10.97× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1434.737 | 1173.945–1711.023 | 65.80 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 125.453 | 109.198–144.466 | 63.39 | equal | 11.44× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 388.194 | 339.234–633.606 | 116.30 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.586 | 22.685–28.161 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.044 | 4.464–7.865 | 55.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 31.462 | 23.933–36.810 | 47.52 | reference | — | — | — |
| literal-type | 32 | candidate | 5.071 | 4.216–7.275 | 55.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 69.155 | 62.313–193.280 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.635 | 6.349–7.228 | 56.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.654 | 8.030–12.881 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.115 | 63.012–113.032 | 47.52 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.398 | 17.809–27.315 | 58.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 190.458 | 179.242–222.269 | 49.19 | reference | — | — | — |
| literal-type | 512 | python-reference | 256.530 | 235.269–278.821 | 49.45 | reference | — | — | — |
| literal-type | 512 | candidate | 24.008 | 21.106–26.226 | 59.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 410.367 | 323.351–463.823 | 51.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.373 | 26.939–27.898 | 62.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 569.717 | 479.077–686.336 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.896 | 38.753–49.604 | 62.77 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.11, rdflib-turbo 0.2.0a49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
