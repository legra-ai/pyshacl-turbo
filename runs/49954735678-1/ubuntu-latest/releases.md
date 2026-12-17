# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T02:11:32.395121+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `d3e39396154902b967c99e1c60d4ccafcdff0be4`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.898 | 7.654–12.896 | 79.39 | equal | 9.02× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.258 | 70.554–75.102 | 55.69 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.151 | 20.930–25.406 | 54.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.451 | 17.089–17.495 | 80.18 | equal | 9.40× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.008 | 162.991–166.889 | 56.00 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.523 | 31.938–35.770 | 54.29 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 219.426 | 211.431–299.383 | 82.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 733.787 | 721.109–800.627 | 61.14 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 55.591 | 53.823–56.177 | 83.70 | equal | 13.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1148.796 | 1129.922–1227.243 | 62.23 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 111.223 | 109.394–112.358 | 84.38 | equal | 10.33× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 292.995 | 289.223–362.279 | 89.03 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.360 | 24.266–24.751 | 52.39 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.189 | 4.038–4.283 | 77.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.267 | 28.007–28.666 | 86.52 | reference | — | — | — |
| literal-type | 32 | candidate | 4.681 | 4.545–5.018 | 96.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.050 | 60.178–62.413 | 121.02 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.056 | 6.667–9.161 | 136.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.513 | 8.372–10.814 | 231.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.007 | 73.972–76.236 | 231.90 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.107 | 17.751–21.241 | 342.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.913 | 197.771–237.002 | 342.71 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.345 | 257.800–292.723 | 656.85 | reference | — | — | — |
| literal-type | 512 | candidate | 24.057 | 23.759–24.933 | 656.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.955 | 381.566–447.616 | 1065.18 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.178 | 32.986–34.017 | 1065.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 502.641 | 496.987–509.194 | 1661.61 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.320 | 45.384–46.754 | 1661.61 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.28, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
