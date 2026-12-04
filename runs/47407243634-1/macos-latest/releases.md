# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T19:44:21.412965+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `ff96f834e672ed03bba3be77d014cbdb931546a5`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 13.019 | 11.251–22.941 | 58.72 | equal | 7.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 92.799 | 73.490–106.887 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 30.722 | 20.207–33.770 | 54.47 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.495 | 20.383–29.829 | 59.23 | equal | 8.64× | — | — |
| pipeline_owlrl | 100 | python-reference | 185.726 | 161.505–199.029 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 38.948 | 30.899–44.122 | 56.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 255.085 | 222.449–327.161 | 106.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 723.613 | 682.830–861.950 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.303 | 45.745–63.614 | 64.25 | equal | 13.84× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1101.261 | 959.634–1349.865 | 66.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 97.499 | 87.593–148.443 | 63.69 | equal | 11.30× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 266.717 | 237.350–309.717 | 115.89 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.576 | 23.167–25.468 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.717 | 4.546–5.804 | 56.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 41.450 | 33.534–54.447 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 5.297 | 4.561–5.491 | 56.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.031 | 58.451–72.359 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.236 | 7.729–9.055 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.223 | 8.418–14.410 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 101.714 | 82.034–137.438 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 25.491 | 20.124–31.845 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 295.277 | 249.231–309.038 | 49.39 | reference | — | — | — |
| literal-type | 512 | python-reference | 345.179 | 289.793–389.251 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 31.336 | 24.547–39.008 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 358.465 | 348.467–448.754 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.034 | 27.413–46.862 | 62.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 477.955 | 443.852–513.748 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 57.156 | 51.333–78.224 | 63.05 | different | — | logical_inplace_owlrl_different | — |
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
