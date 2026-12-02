# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T14:14:33.096816+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `6915292cacfb406e97b25aa86406b0cefff13ef7`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.466 | 7.335–7.791 | 58.62 | equal | 8.64× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.492 | 59.981–65.920 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 30.140 | 25.473–45.702 | 54.73 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.542 | 17.453–23.273 | 59.14 | equal | 8.83× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.778 | 156.634–169.182 | 59.62 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 37.131 | 28.854–44.784 | 56.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 354.452 | 278.623–438.112 | 107.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 810.027 | 742.732–944.394 | 64.80 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.218 | 54.569–84.240 | 64.27 | equal | 13.45× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1293.941 | 1073.163–1648.504 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 111.290 | 98.535–129.253 | 63.59 | equal | 11.63× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 330.795 | 284.749–357.616 | 117.11 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.913 | 23.758–28.936 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.538 | 4.390–5.411 | 56.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.602 | 29.072–39.447 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 5.022 | 4.650–6.691 | 56.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.125 | 55.732–68.546 | 47.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.462 | 6.858–9.429 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.944 | 8.769–18.233 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 87.016 | 70.905–127.035 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.308 | 19.066–22.272 | 59.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 215.913 | 188.944–268.981 | 49.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.492 | 256.217–301.351 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 27.429 | 24.524–40.270 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 460.800 | 385.569–553.825 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.768 | 33.163–50.133 | 62.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 657.330 | 540.564–682.173 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.566 | 40.963–65.853 | 62.84 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.13, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
