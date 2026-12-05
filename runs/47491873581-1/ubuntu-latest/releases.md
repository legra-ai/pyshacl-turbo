# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-05T07:21:55.827586+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `39b2c36b12b9c58c973521ae1f6836923c9a9f49`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.997 | 9.762–10.080 | 79.11 | equal | 9.89× | — | — |
| pipeline_rdfs | 100 | python-reference | 98.852 | 98.423–102.712 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.423 | 28.080–34.692 | 53.86 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.346 | 21.028–22.172 | 81.12 | equal | 10.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 226.801 | 225.069–228.981 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 44.710 | 44.356–49.481 | 54.00 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 289.310 | 283.638–418.352 | 82.22 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1029.272 | 1020.828–1159.736 | 61.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 68.377 | 66.814–70.313 | 83.17 | equal | 15.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1584.264 | 1575.390–1703.823 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 129.396 | 127.606–131.134 | 85.22 | equal | 12.24× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 381.826 | 372.125–475.660 | 88.85 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 33.261 | 32.830–33.453 | 52.18 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.248 | 5.162–5.858 | 78.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.888 | 37.591–38.849 | 86.18 | reference | — | — | — |
| literal-type | 32 | candidate | 5.922 | 5.782–6.651 | 95.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.107 | 78.846–80.685 | 120.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.666 | 8.523–8.772 | 136.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.674 | 10.601–10.802 | 231.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.994 | 99.070–102.654 | 231.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.984 | 21.726–22.055 | 342.37 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 274.691 | 272.672–324.187 | 342.37 | reference | — | — | — |
| literal-type | 512 | python-reference | 355.890 | 353.617–409.860 | 656.50 | reference | — | — | — |
| literal-type | 512 | candidate | 30.032 | 29.620–30.344 | 656.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 518.500 | 514.558–619.584 | 1064.73 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.867 | 39.788–41.209 | 1064.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 667.070 | 660.995–674.731 | 1656.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 54.509 | 53.974–56.194 | 1656.14 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
