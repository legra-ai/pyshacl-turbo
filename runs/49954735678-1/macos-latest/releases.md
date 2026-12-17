# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T02:36:11.941289+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `d3e39396154902b967c99e1c60d4ccafcdff0be4`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.874 | 7.414–10.529 | 59.20 | equal | 9.61× | — | — |
| pipeline_rdfs | 100 | python-reference | 75.681 | 67.934–86.599 | 59.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 41.141 | 30.933–55.517 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 25.046 | 19.347–44.033 | 59.70 | equal | 8.06× | — | — |
| pipeline_owlrl | 100 | python-reference | 201.904 | 162.848–231.234 | 59.94 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.647 | 28.113–38.902 | 56.94 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 212.549 | 186.350–276.344 | 110.56 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 761.859 | 692.552–920.948 | 65.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.435 | 53.199–73.432 | 64.86 | equal | 13.50× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1171.101 | 1106.348–1507.066 | 66.20 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 98.677 | 81.568–129.106 | 64.09 | equal | 11.87× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 299.275 | 285.346–427.403 | 120.58 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.569 | 20.835–26.556 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.192 | 4.943–5.442 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.253 | 25.532–33.203 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 5.610 | 4.822–7.263 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 65.960 | 60.760–80.007 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.832 | 7.406–9.783 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.443 | 8.990–11.402 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 93.630 | 87.144–97.775 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.508 | 19.107–24.042 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 212.077 | 187.029–238.830 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 311.483 | 267.744–370.255 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 24.384 | 22.912–31.954 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.870 | 358.498–458.557 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.613 | 32.933–42.279 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 553.227 | 517.254–600.280 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.451 | 37.733–54.588 | 63.44 | different | — | logical_inplace_owlrl_different | — |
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
