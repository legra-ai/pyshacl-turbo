# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T07:43:10.547317+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `0d767ccf2744a888e2f0f9913b039c754426b722`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.305 | 10.495–16.701 | 59.30 | equal | 5.64× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.408 | 60.476–74.491 | 59.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.885 | 18.752–28.613 | 54.80 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.554 | 15.335–20.710 | 59.64 | equal | 9.05× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.842 | 153.842–177.754 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.904 | 31.136–36.767 | 57.00 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 210.434 | 208.497–291.768 | 111.36 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 761.128 | 674.704–834.582 | 65.08 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.263 | 45.928–61.546 | 64.91 | equal | 15.14× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1519.358 | 1121.691–2164.718 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 101.535 | 98.480–122.275 | 64.20 | equal | 14.96× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 277.703 | 268.197–353.161 | 119.42 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 77.961 | 42.817–99.394 | 47.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.927 | 5.052–8.454 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 42.991 | 29.414–68.096 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 4.721 | 4.547–5.902 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.160 | 52.722–62.408 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.015 | 6.721–8.548 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.688 | 9.621–18.164 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.391 | 62.275–96.554 | 47.55 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.579 | 15.704–24.977 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 181.215 | 174.915–217.716 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 225.720 | 222.298–301.138 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 21.616 | 20.959–37.573 | 59.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 375.117 | 348.751–448.356 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.140 | 28.628–36.825 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 448.239 | 428.161–489.669 | 51.91 | reference | — | — | — |
| literal-type | 1000 | candidate | 38.277 | 37.864–43.135 | 63.39 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.30, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
