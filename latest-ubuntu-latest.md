# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T08:12:33.761675+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `2e601689d317883f436817371f54e6fd5a67d1c8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.300 | 6.061–6.424 | 79.83 | equal | 8.00× | — | — |
| pipeline_rdfs | 100 | python-reference | 50.415 | 49.309–52.568 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 16.793 | 16.007–20.050 | 54.11 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.537 | 14.195–15.352 | 80.37 | equal | 8.22× | — | — |
| pipeline_owlrl | 100 | python-reference | 119.454 | 116.939–124.125 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 25.467 | 24.938–28.004 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 165.044 | 160.223–258.590 | 82.39 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 516.043 | 500.861–618.503 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.801 | 41.568–43.785 | 83.89 | equal | 12.06× | — | — |
| pipeline_owlrl | 1000 | python-reference | 825.951 | 817.826–945.681 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 92.466 | 91.181–93.798 | 84.48 | equal | 8.93× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 223.165 | 217.604–303.300 | 88.83 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 18.123 | 17.055–18.549 | 52.30 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.515 | 3.504–3.663 | 77.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.031 | 20.268–21.288 | 86.30 | reference | — | — | — |
| literal-type | 32 | candidate | 3.924 | 3.822–4.075 | 95.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 42.717 | 41.627–43.428 | 120.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.952 | 5.703–6.053 | 136.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.095 | 6.875–7.484 | 231.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 52.127 | 51.467–52.317 | 231.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.084 | 14.818–15.974 | 342.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 139.677 | 138.367–181.151 | 342.41 | reference | — | — | — |
| literal-type | 512 | python-reference | 182.174 | 180.357–216.702 | 656.53 | reference | — | — | — |
| literal-type | 512 | candidate | 20.713 | 20.450–22.857 | 656.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 271.067 | 265.756–387.388 | 1064.82 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.965 | 27.980–29.798 | 1064.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 358.083 | 352.241–364.643 | 1656.27 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.452 | 38.079–40.135 | 1656.27 | different | — | logical_inplace_owlrl_different | — |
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
