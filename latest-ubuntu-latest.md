# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T11:14:16.939193+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `3474c91d5600863830629596233e85f503741d10`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.273 | 9.135–9.569 | 78.41 | equal | 10.35× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.933 | 94.991–99.467 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.235 | 27.094–32.069 | 54.08 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.946 | 20.388–24.243 | 79.09 | equal | 10.75× | — | — |
| pipeline_owlrl | 100 | python-reference | 225.208 | 222.225–225.864 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.516 | 42.176–46.630 | 54.10 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 274.377 | 264.445–357.131 | 82.49 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1004.551 | 998.770–1103.016 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 62.944 | 61.757–63.369 | 81.96 | equal | 15.96× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1531.899 | 1506.326–1611.415 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 127.825 | 126.192–128.966 | 82.98 | equal | 11.98× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 376.958 | 360.140–458.374 | 89.05 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3761.318 | 3680.654–3950.562 | 400.66 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 27646.952 | 27537.604–27746.644 | 126.44 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 746.364 | 651.276–1071.507 | 119.79 | equal | 37.04× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15348.355 | 15200.709–15436.492 | 134.66 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1408.229 | 1363.284–1758.861 | 116.61 | equal | 10.90× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5433.520 | 5295.569–5601.013 | 459.27 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.761 | 32.233–33.154 | 169.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.879 | 4.819–4.959 | 169.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.510 | 5.368–5.646 | 202.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.335 | 37.301–37.820 | 202.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.235 | 8.124–8.309 | 241.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.801 | 79.375–80.463 | 241.28 | reference | — | — | — |
| literal-type | 128 | python-reference | 99.146 | 98.421–100.283 | 329.95 | reference | — | — | — |
| literal-type | 128 | candidate | 10.209 | 9.950–10.332 | 329.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 269.746 | 265.541–294.401 | 442.11 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.733 | 21.372–21.810 | 442.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 348.679 | 343.145–379.854 | 754.33 | reference | — | — | — |
| literal-type | 512 | candidate | 29.340 | 28.887–29.766 | 754.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 38.850 | 38.363–39.226 | 1160.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 509.088 | 503.035–579.551 | 1160.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 53.689 | 53.477–54.619 | 1754.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 662.659 | 657.185–670.232 | 1754.24 | reference | — | — | — |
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
