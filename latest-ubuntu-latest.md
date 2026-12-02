# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T12:15:17.131293+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `79914530f52a8d14e9928fc9745725862c7e9aae`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.999 | 9.622–10.319 | 80.09 | equal | 9.53× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.339 | 95.018–98.134 | 55.64 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.330 | 27.039–32.137 | 54.25 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.186 | 20.974–23.486 | 80.83 | equal | 10.41× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.468 | 219.666–220.845 | 55.94 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.001 | 42.331–47.355 | 54.19 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 281.826 | 270.790–379.848 | 82.59 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1003.773 | 994.759–1088.256 | 61.25 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 66.277 | 65.030–67.748 | 83.95 | equal | 15.15× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1529.356 | 1522.345–1629.717 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 126.074 | 125.581–128.606 | 84.59 | equal | 12.13× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 377.295 | 363.906–448.115 | 89.04 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.166 | 31.911–32.578 | 52.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.419 | 5.022–5.814 | 77.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.999 | 37.795–38.697 | 86.46 | reference | — | — | — |
| literal-type | 32 | candidate | 5.922 | 5.574–5.973 | 95.96 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.006 | 80.249–81.146 | 120.83 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.237 | 8.147–8.443 | 120.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.576 | 10.507–10.735 | 229.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.081 | 98.042–100.494 | 229.33 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.854 | 21.345–22.167 | 340.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 269.693 | 263.175–298.750 | 340.61 | reference | — | — | — |
| literal-type | 512 | python-reference | 351.863 | 349.882–388.803 | 656.71 | reference | — | — | — |
| literal-type | 512 | candidate | 29.279 | 28.827–30.106 | 656.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 511.458 | 504.941–577.854 | 1064.91 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.846 | 38.336–40.015 | 1064.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 659.404 | 655.865–666.878 | 1660.56 | reference | — | — | — |
| literal-type | 1000 | candidate | 53.268 | 52.865–54.288 | 1660.56 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
