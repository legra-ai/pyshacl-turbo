# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-03T01:22:14.493638+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `9b3f51885443bc0d9d6d4274c704eec274833587`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.777 | 7.435–8.141 | 80.20 | equal | 9.26× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.038 | 71.052–75.752 | 55.75 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.574 | 21.272–25.919 | 54.24 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.745 | 17.347–18.490 | 81.00 | equal | 9.38× | — | — |
| pipeline_owlrl | 100 | python-reference | 166.400 | 166.005–170.514 | 56.09 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.746 | 32.045–36.451 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 221.603 | 216.771–306.562 | 82.68 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 735.083 | 730.345–814.315 | 61.32 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.754 | 52.507–53.838 | 84.09 | equal | 13.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1189.500 | 1158.321–1269.223 | 62.30 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 110.472 | 108.764–111.172 | 84.65 | equal | 10.77× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 294.970 | 290.145–367.688 | 89.04 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.773 | 24.378–25.407 | 52.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.170 | 4.072–4.242 | 77.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.300 | 28.996–29.457 | 86.36 | reference | — | — | — |
| literal-type | 32 | candidate | 4.630 | 4.477–4.821 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.850 | 59.402–61.515 | 120.86 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.075 | 6.784–7.172 | 120.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.655 | 8.491–8.838 | 229.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.808 | 74.636–77.534 | 229.27 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.803 | 17.653–18.293 | 340.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.979 | 201.868–237.453 | 340.54 | reference | — | — | — |
| literal-type | 512 | python-reference | 268.437 | 267.124–309.301 | 656.73 | reference | — | — | — |
| literal-type | 512 | candidate | 23.903 | 23.559–24.413 | 656.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 383.862 | 380.018–446.158 | 1065.13 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.568 | 31.866–32.663 | 1065.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 511.836 | 504.909–521.368 | 1660.63 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.820 | 44.412–45.572 | 1660.63 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.14, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
