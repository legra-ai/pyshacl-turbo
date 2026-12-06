# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T20:09:08.076694+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `8587824d63a8b2b7650983f0115b4b66f5d9189b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.181 | 6.707–7.563 | 58.62 | equal | 8.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.327 | 60.325–69.549 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 19.326 | 18.934–30.231 | 54.70 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.519 | 15.664–21.265 | 59.16 | equal | 9.24× | — | — |
| pipeline_owlrl | 100 | python-reference | 152.563 | 145.464–215.050 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.637 | 31.882–39.884 | 56.86 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 214.006 | 192.762–282.954 | 110.02 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 712.985 | 638.297–858.327 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.194 | 49.643–63.154 | 64.44 | equal | 13.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1085.218 | 1024.770–1258.443 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 92.961 | 89.469–95.070 | 63.75 | equal | 11.67× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 272.946 | 259.395–333.487 | 119.44 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.288 | 19.892–29.262 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.684 | 4.479–5.829 | 56.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.928 | 24.672–35.390 | 47.50 | reference | — | — | — |
| literal-type | 32 | candidate | 4.508 | 4.359–4.844 | 56.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.926 | 52.178–59.626 | 47.53 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.569 | 6.634–15.841 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.040 | 8.576–10.688 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 62.041 | 61.412–73.160 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.225 | 16.355–21.109 | 59.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 179.786 | 175.805–209.427 | 49.16 | reference | — | — | — |
| literal-type | 512 | python-reference | 253.102 | 225.663–280.909 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 20.619 | 20.333–23.952 | 59.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 369.696 | 345.888–414.840 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.809 | 27.735–39.791 | 62.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 481.674 | 451.290–564.962 | 52.00 | reference | — | — | — |
| literal-type | 1000 | candidate | 38.778 | 36.948–39.481 | 62.94 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.17, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
