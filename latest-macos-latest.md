# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T12:22:27.923711+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `79914530f52a8d14e9928fc9745725862c7e9aae`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.802 | 7.163–13.576 | 58.44 | equal | 8.19× | — | — |
| pipeline_rdfs | 100 | python-reference | 88.501 | 61.758–120.451 | 59.00 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.412 | 19.484–26.541 | 54.70 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.047 | 15.750–20.327 | 59.05 | equal | 10.76× | — | — |
| pipeline_owlrl | 100 | python-reference | 194.239 | 160.623–276.198 | 59.41 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 34.363 | 31.390–40.645 | 56.81 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 251.039 | 194.800–339.481 | 110.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 807.309 | 685.070–954.041 | 64.53 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 61.263 | 48.700–85.171 | 64.39 | equal | 13.18× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1123.756 | 1046.653–1621.165 | 65.58 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 96.680 | 93.297–121.603 | 63.61 | equal | 11.62× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 278.384 | 260.679–345.472 | 119.55 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.377 | 21.998–26.819 | 47.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.410 | 4.334–4.906 | 55.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.182 | 26.612–28.955 | 47.41 | reference | — | — | — |
| literal-type | 32 | candidate | 6.041 | 5.394–11.919 | 56.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.759 | 52.181–54.456 | 47.34 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.860 | 6.719–6.957 | 56.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.569 | 8.164–8.650 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.951 | 66.978–92.213 | 47.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.277 | 16.850–19.843 | 58.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 187.744 | 175.000–224.391 | 48.92 | reference | — | — | — |
| literal-type | 512 | python-reference | 235.777 | 228.966–289.175 | 49.31 | reference | — | — | — |
| literal-type | 512 | candidate | 24.649 | 21.515–35.472 | 59.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 393.535 | 341.198–433.633 | 51.16 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.091 | 28.269–34.283 | 62.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 468.638 | 450.887–538.188 | 51.70 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.928 | 38.617–43.323 | 62.80 | different | — | logical_inplace_owlrl_different | — |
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
