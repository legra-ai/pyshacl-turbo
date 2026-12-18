# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T06:36:53.990279+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b7596a6ae6f1304fd4cec4e8c26b5b1c76d9e784`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.291 | 8.840–13.373 | 59.31 | equal | 9.21× | — | — |
| pipeline_rdfs | 100 | python-reference | 85.584 | 69.105–103.534 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 25.655 | 19.743–30.173 | 54.48 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.991 | 19.844–25.137 | 59.67 | equal | 10.58× | — | — |
| pipeline_owlrl | 100 | python-reference | 232.630 | 200.116–283.304 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.063 | 30.658–49.719 | 56.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 260.396 | 223.023–354.552 | 107.42 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 892.605 | 796.796–1031.964 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.049 | 57.052–76.884 | 64.95 | equal | 13.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1501.555 | 1345.637–1709.540 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 116.398 | 102.122–125.282 | 64.12 | equal | 12.90× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 382.259 | 323.562–497.633 | 116.41 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 28.178 | 22.898–33.199 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.859 | 4.668–9.244 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 39.303 | 33.429–46.644 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 6.467 | 5.018–8.949 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 67.390 | 57.204–82.636 | 47.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.582 | 6.200–7.173 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.399 | 9.540–11.750 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 83.659 | 78.653–127.680 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.711 | 18.046–26.828 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 263.119 | 200.722–314.591 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 326.391 | 266.135–455.536 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 26.069 | 22.089–33.671 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 494.341 | 472.830–752.426 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.887 | 32.698–51.367 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 582.712 | 534.995–688.621 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.301 | 38.187–89.158 | 63.47 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.29, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
