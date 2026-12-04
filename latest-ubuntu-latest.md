# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T03:01:34.417620+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `4fa9a94c4aedce529b9bce12047c02fe13261576`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.622 | 7.416–8.142 | 79.88 | equal | 9.46× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.104 | 71.440–76.053 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.136 | 20.957–25.292 | 54.43 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.852 | 16.527–17.746 | 80.66 | equal | 9.77× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.608 | 162.600–167.612 | 55.89 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.101 | 31.922–35.344 | 54.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 215.441 | 213.216–295.180 | 82.58 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 730.584 | 727.780–818.101 | 61.11 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.237 | 52.295–54.930 | 83.97 | equal | 13.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1182.111 | 1172.643–1278.871 | 62.24 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 110.451 | 109.447–111.177 | 84.60 | equal | 10.70× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 294.581 | 290.643–370.288 | 89.01 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.461 | 24.236–24.813 | 52.39 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.049 | 3.995–4.170 | 77.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.953 | 27.636–28.421 | 86.26 | reference | — | — | — |
| literal-type | 32 | candidate | 4.674 | 4.538–4.718 | 95.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.912 | 58.982–62.489 | 120.76 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.895 | 6.729–7.251 | 120.76 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.639 | 8.268–8.720 | 229.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.380 | 73.347–75.474 | 229.22 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.729 | 17.521–18.003 | 340.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 208.916 | 205.647–241.034 | 340.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 267.577 | 266.310–310.837 | 656.79 | reference | — | — | — |
| literal-type | 512 | candidate | 23.956 | 23.619–24.084 | 656.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.477 | 380.645–462.618 | 1065.06 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.728 | 32.190–33.076 | 1065.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 513.655 | 508.073–517.755 | 1660.62 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.295 | 44.933–45.620 | 1660.62 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.14, rdflib-turbo 0.2.0a54

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
