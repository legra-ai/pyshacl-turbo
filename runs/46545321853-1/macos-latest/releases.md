# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T01:19:46.742080+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `e1b920114ee589dfc579dcec8a98c58cdc676c2e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.702 | 6.149–8.025 | 58.38 | equal | 10.85× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.713 | 65.888–79.456 | 59.17 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.980 | 20.700–26.038 | 54.67 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.669 | 16.750–19.443 | 58.88 | equal | 9.36× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.330 | 157.849–186.213 | 59.50 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.670 | 35.955–43.833 | 56.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 268.226 | 237.113–402.355 | 110.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 980.187 | 794.863–1236.718 | 64.72 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.897 | 52.816–62.275 | 64.03 | equal | 16.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1132.048 | 1008.200–1562.821 | 65.84 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 96.813 | 90.424–134.832 | 63.28 | equal | 11.69× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 336.394 | 293.291–451.425 | 119.92 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.200 | 20.811–27.648 | 47.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.403 | 3.813–5.088 | 55.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.839 | 24.319–33.031 | 47.42 | reference | — | — | — |
| literal-type | 32 | candidate | 4.815 | 4.547–9.661 | 56.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 73.448 | 54.259–87.791 | 47.48 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.142 | 6.729–8.636 | 56.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.188 | 7.939–14.261 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.281 | 59.521–71.003 | 47.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.786 | 17.369–19.701 | 59.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 198.843 | 182.635–245.125 | 49.12 | reference | — | — | — |
| literal-type | 512 | python-reference | 251.058 | 237.759–307.573 | 49.39 | reference | — | — | — |
| literal-type | 512 | candidate | 23.266 | 21.668–28.986 | 59.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 347.634 | 333.713–407.692 | 51.33 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.951 | 28.463–35.954 | 62.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 478.129 | 451.273–672.040 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.555 | 39.191–40.682 | 62.89 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
