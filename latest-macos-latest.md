# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T16:25:06.837115+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `87770af54a28e028a4c937c95d33e08911b5fb20`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.905 | 9.191–16.515 | 58.59 | equal | 5.70× | — | — |
| pipeline_rdfs | 100 | python-reference | 62.173 | 59.355–70.103 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.878 | 24.494–40.885 | 54.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.797 | 15.608–16.134 | 59.23 | equal | 10.90× | — | — |
| pipeline_owlrl | 100 | python-reference | 172.208 | 159.719–207.479 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 34.419 | 29.540–37.879 | 56.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 199.922 | 184.474–261.497 | 107.12 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 664.003 | 640.005–721.962 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.740 | 47.279–56.881 | 64.50 | equal | 12.83× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1296.601 | 1132.860–1510.591 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.231 | 99.791–129.173 | 63.62 | equal | 11.98× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 295.742 | 264.743–357.113 | 116.08 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 27.124 | 21.663–34.931 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.083 | 4.421–10.278 | 56.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.612 | 25.860–29.738 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 4.706 | 4.630–6.675 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.053 | 52.725–59.123 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.895 | 6.446–9.969 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.363 | 8.003–9.602 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.334 | 64.579–75.750 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.622 | 14.918–23.302 | 59.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.266 | 173.601–211.335 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 265.973 | 228.915–302.278 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 21.700 | 21.098–26.121 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 403.321 | 369.678–510.398 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.386 | 28.206–33.392 | 62.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 445.202 | 442.154–479.707 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.500 | 38.068–52.118 | 63.11 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.17, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
