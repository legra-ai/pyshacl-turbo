# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T04:07:38.342007+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.112 | 7.748–15.838 | 58.77 | equal | 7.69× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.025 | 67.155–73.232 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.685 | 21.505–31.439 | 54.70 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.291 | 15.865–26.993 | 59.20 | equal | 9.49× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.177 | 162.167–244.447 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 45.030 | 36.014–51.418 | 56.97 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 241.935 | 207.515–405.271 | 110.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 794.068 | 670.971–923.674 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.439 | 47.683–79.862 | 64.47 | equal | 13.82× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1294.547 | 1081.853–1509.108 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 159.660 | 118.872–209.348 | 63.72 | equal | 8.11× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 281.714 | 267.317–352.185 | 118.61 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.995 | 22.609–28.405 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.609 | 4.705–8.740 | 56.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.797 | 25.795–28.747 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 5.422 | 4.932–10.693 | 56.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.367 | 54.170–58.407 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.184 | 6.708–7.901 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.983 | 8.584–12.940 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 87.908 | 74.677–101.962 | 47.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.145 | 16.644–20.916 | 59.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 193.317 | 179.250–237.256 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 289.643 | 228.169–363.235 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 24.018 | 22.419–24.744 | 59.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 450.319 | 369.982–588.713 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.833 | 30.726–54.625 | 62.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 649.758 | 489.442–994.144 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.829 | 44.416–54.751 | 63.06 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a3, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
