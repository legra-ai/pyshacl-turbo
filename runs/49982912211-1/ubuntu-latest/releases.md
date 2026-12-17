# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T06:14:22.180040+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `5794e835293ad03489a5cf6ac459e40869e25533`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.269 | 6.530–11.803 | 79.32 | equal | 7.91× | — | — |
| pipeline_rdfs | 100 | python-reference | 57.488 | 56.648–60.100 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 18.136 | 17.828–22.403 | 54.35 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.689 | 16.077–17.867 | 80.18 | equal | 8.39× | — | — |
| pipeline_owlrl | 100 | python-reference | 140.043 | 137.715–142.575 | 55.68 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 29.698 | 28.349–34.432 | 54.39 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 186.722 | 180.844–288.580 | 82.39 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 627.161 | 607.364–715.819 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.033 | 50.719–54.449 | 83.58 | equal | 11.61× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1023.360 | 957.338–1134.092 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.083 | 106.174–108.966 | 84.21 | equal | 9.47× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 255.340 | 241.133–336.453 | 88.91 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.939 | 20.724–21.375 | 52.40 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.771 | 3.743–4.010 | 77.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.331 | 23.931–24.872 | 86.40 | reference | — | — | — |
| literal-type | 32 | candidate | 4.363 | 4.257–4.562 | 95.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.795 | 51.018–52.019 | 120.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.703 | 6.524–6.844 | 136.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.031 | 7.908–9.642 | 231.74 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 63.939 | 62.779–64.388 | 231.74 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.301 | 17.084–17.742 | 342.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 172.060 | 169.440–220.609 | 342.55 | reference | — | — | — |
| literal-type | 512 | python-reference | 229.415 | 223.401–270.912 | 656.66 | reference | — | — | — |
| literal-type | 512 | candidate | 24.585 | 24.045–24.819 | 656.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 335.656 | 327.035–446.543 | 1065.10 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.241 | 30.919–31.952 | 1065.10 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 419.530 | 410.848–436.223 | 1661.29 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.110 | 43.643–46.016 | 1661.29 | different | — | logical_inplace_owlrl_different | — |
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
