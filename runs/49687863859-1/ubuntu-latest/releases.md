# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T01:20:43.465561+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `29c523a828201bf1479a19425e5586023089474a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.688 | 7.485–7.840 | 79.41 | equal | 8.86× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.121 | 66.810–70.075 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.373 | 20.913–25.654 | 54.15 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.763 | 16.556–16.935 | 80.05 | equal | 9.65× | — | — |
| pipeline_owlrl | 100 | python-reference | 161.693 | 160.177–163.858 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.069 | 32.438–36.816 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 218.619 | 211.786–321.987 | 82.42 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 708.163 | 704.572–797.761 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.616 | 55.730–57.800 | 83.61 | equal | 12.51× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1121.521 | 1105.394–1230.804 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 105.765 | 104.227–106.606 | 84.18 | equal | 10.60× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 287.844 | 283.036–373.251 | 88.83 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.302 | 24.053–24.605 | 52.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.092 | 3.961–4.179 | 77.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.186 | 27.933–28.791 | 86.24 | reference | — | — | — |
| literal-type | 32 | candidate | 4.516 | 4.444–4.578 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.411 | 57.992–63.152 | 120.74 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.863 | 6.689–7.011 | 136.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.407 | 8.315–8.511 | 231.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.082 | 73.380–75.607 | 231.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.994 | 17.896–18.140 | 342.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.539 | 196.834–235.106 | 342.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.690 | 256.351–295.046 | 656.64 | reference | — | — | — |
| literal-type | 512 | candidate | 24.365 | 23.979–24.542 | 656.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.682 | 377.630–464.371 | 1064.96 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.513 | 32.446–33.274 | 1064.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 496.159 | 490.283–500.819 | 1661.45 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.961 | 44.381–45.830 | 1661.45 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
