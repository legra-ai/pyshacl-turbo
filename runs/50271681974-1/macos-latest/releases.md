# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T10:41:49.411251+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `3474c91d5600863830629596233e85f503741d10`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.371 | 7.313–11.123 | 59.12 | equal | 13.11× | — | — |
| pipeline_rdfs | 100 | python-reference | 109.761 | 98.374–131.736 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 36.358 | 27.092–48.499 | 54.72 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 27.388 | 22.428–30.668 | 59.66 | equal | 9.24× | — | — |
| pipeline_owlrl | 100 | python-reference | 253.170 | 216.616–293.867 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 53.111 | 40.060–63.544 | 56.78 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 348.556 | 233.146–429.867 | 110.70 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1164.103 | 897.251–1217.654 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 71.396 | 49.628–205.726 | 64.83 | equal | 16.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1560.655 | 1377.566–2160.527 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 154.320 | 111.329–162.221 | 64.23 | equal | 10.11× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 422.491 | 393.043–459.294 | 119.89 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 38.312 | 29.409–50.669 | 47.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 7.133 | 4.803–8.757 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 40.533 | 30.425–47.233 | 47.30 | reference | — | — | — |
| literal-type | 32 | candidate | 5.850 | 5.185–9.496 | 56.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.273 | 55.351–84.598 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.694 | 7.419–13.120 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 13.794 | 11.477–17.287 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.876 | 71.937–109.766 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.323 | 18.399–35.347 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 305.916 | 260.300–412.766 | 49.09 | reference | — | — | — |
| literal-type | 512 | python-reference | 388.238 | 291.640–491.868 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 34.120 | 27.531–39.236 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 446.282 | 387.406–532.493 | 51.33 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 46.184 | 39.350–48.301 | 62.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 618.646 | 562.023–671.665 | 51.94 | reference | — | — | — |
| literal-type | 1000 | candidate | 54.379 | 49.187–62.137 | 63.39 | different | — | logical_inplace_owlrl_different | — |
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
