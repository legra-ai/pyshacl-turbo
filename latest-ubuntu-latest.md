# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T16:13:22.636146+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `87770af54a28e028a4c937c95d33e08911b5fb20`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.680 | 9.174–10.061 | 79.82 | equal | 9.85× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.319 | 94.238–98.265 | 55.62 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.115 | 27.803–32.829 | 54.20 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.998 | 19.551–20.327 | 80.36 | equal | 11.07× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.308 | 220.265–223.688 | 55.74 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.960 | 41.130–45.037 | 54.13 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 273.829 | 264.952–370.232 | 82.52 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1015.320 | 1004.689–1095.043 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.694 | 64.628–67.299 | 83.78 | equal | 15.46× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1523.978 | 1502.544–1635.823 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 124.934 | 123.946–126.096 | 84.52 | equal | 12.20× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 364.038 | 358.389–431.540 | 88.90 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.527 | 32.042–33.053 | 52.40 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.929 | 4.835–4.989 | 77.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.020 | 37.419–38.373 | 86.40 | reference | — | — | — |
| literal-type | 32 | candidate | 5.523 | 5.410–5.625 | 95.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.044 | 79.314–80.930 | 120.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.263 | 8.083–8.426 | 136.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.348 | 9.963–11.000 | 231.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.371 | 99.068–100.975 | 231.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.343 | 21.225–21.483 | 342.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 272.863 | 271.783–310.695 | 342.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 352.136 | 346.665–393.266 | 656.62 | reference | — | — | — |
| literal-type | 512 | candidate | 29.025 | 28.933–29.486 | 656.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 516.416 | 506.066–581.403 | 1064.96 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.872 | 37.587–38.389 | 1064.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 670.926 | 662.169–687.538 | 1656.31 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.720 | 52.104–53.150 | 1656.31 | different | — | logical_inplace_owlrl_different | — |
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
