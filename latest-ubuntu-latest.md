# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T10:19:12.843749+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `3474c91d5600863830629596233e85f503741d10`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.232 | 6.983–7.638 | 78.62 | equal | 9.87× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.379 | 70.347–74.232 | 55.70 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.900 | 20.742–24.774 | 54.37 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.154 | 16.542–20.096 | 79.32 | equal | 9.68× | — | — |
| pipeline_owlrl | 100 | python-reference | 166.117 | 165.331–168.537 | 55.99 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.075 | 31.733–34.915 | 54.39 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 211.627 | 208.021–288.973 | 82.56 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 724.524 | 719.597–779.268 | 61.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.818 | 48.066–50.361 | 82.07 | equal | 14.84× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1131.393 | 1128.290–1228.209 | 62.18 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.805 | 108.745–110.434 | 83.39 | equal | 10.30× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.549 | 282.720–350.722 | 88.92 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.210 | 24.079–25.151 | 52.71 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.106 | 4.019–4.225 | 75.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.144 | 27.821–28.371 | 86.59 | reference | — | — | — |
| literal-type | 32 | candidate | 4.611 | 4.520–4.667 | 96.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.437 | 57.932–60.013 | 121.09 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.893 | 6.725–9.117 | 136.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.508 | 8.307–10.787 | 232.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 76.243 | 75.540–76.879 | 232.14 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.519 | 17.290–18.120 | 342.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.480 | 201.007–232.382 | 342.85 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.344 | 255.878–291.412 | 657.04 | reference | — | — | — |
| literal-type | 512 | candidate | 23.903 | 23.485–24.410 | 657.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.887 | 373.052–434.653 | 1065.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.043 | 32.378–33.212 | 1065.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 511.962 | 502.711–520.371 | 1656.54 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.397 | 44.900–45.902 | 1656.54 | different | — | logical_inplace_owlrl_different | — |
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
