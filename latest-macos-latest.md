# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-05T07:28:37.060929+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `39b2c36b12b9c58c973521ae1f6836923c9a9f49`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.365 | 7.621–16.297 | 58.77 | equal | 9.09× | — | — |
| pipeline_rdfs | 100 | python-reference | 85.091 | 75.734–99.927 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.866 | 20.692–25.907 | 54.72 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 23.626 | 19.625–27.173 | 59.33 | equal | 8.19× | — | — |
| pipeline_owlrl | 100 | python-reference | 193.542 | 175.314–306.719 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.332 | 29.413–40.996 | 56.97 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 361.430 | 264.330–527.284 | 110.17 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 724.962 | 666.993–833.625 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.134 | 49.070–67.062 | 64.53 | equal | 13.64× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1275.140 | 1164.048–1808.269 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.589 | 84.959–142.517 | 63.78 | equal | 11.64× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 409.490 | 319.210–558.848 | 119.47 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.750 | 21.236–26.520 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.468 | 4.289–7.083 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.720 | 25.009–26.722 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 5.185 | 4.799–9.302 | 56.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 68.574 | 52.776–75.446 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.671 | 6.507–11.183 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.496 | 7.825–8.940 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 72.842 | 67.627–126.208 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.344 | 17.044–29.972 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 212.039 | 167.936–231.852 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 257.931 | 246.136–306.171 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 23.653 | 20.819–35.659 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 446.921 | 419.851–574.716 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.680 | 29.042–46.535 | 62.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 544.005 | 477.307–897.719 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.835 | 36.683–60.842 | 63.08 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
