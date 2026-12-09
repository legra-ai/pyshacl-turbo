# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T03:15:17.455981+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.023 | 8.845–9.258 | 80.01 | equal | 10.59× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.591 | 95.266–98.472 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.945 | 27.613–32.205 | 54.04 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.982 | 19.861–20.164 | 80.46 | equal | 11.11× | — | — |
| pipeline_owlrl | 100 | python-reference | 222.092 | 220.552–222.664 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.676 | 41.017–45.052 | 54.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 270.408 | 263.595–356.347 | 82.36 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1001.990 | 994.825–1073.420 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.478 | 64.204–66.633 | 83.82 | equal | 15.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1511.311 | 1495.709–1610.838 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 124.106 | 123.769–126.492 | 84.39 | equal | 12.18× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 356.098 | 351.327–422.512 | 89.10 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.723 | 32.676–33.118 | 52.10 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.818 | 4.717–4.918 | 77.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.453 | 37.060–37.772 | 86.10 | reference | — | — | — |
| literal-type | 32 | candidate | 5.459 | 5.336–5.550 | 95.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.913 | 80.210–83.953 | 120.60 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.034 | 7.950–8.156 | 136.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.913 | 9.836–10.163 | 231.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 100.335 | 98.886–101.830 | 231.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.937 | 20.647–21.310 | 342.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 267.221 | 265.544–294.064 | 342.32 | reference | — | — | — |
| literal-type | 512 | python-reference | 345.783 | 342.415–374.025 | 656.45 | reference | — | — | — |
| literal-type | 512 | candidate | 28.598 | 28.203–29.382 | 656.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 511.104 | 505.216–570.384 | 1064.77 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.961 | 37.558–38.469 | 1064.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 661.269 | 654.149–667.640 | 1661.20 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.882 | 52.366–53.699 | 1661.20 | different | — | logical_inplace_owlrl_different | — |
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
