# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T23:10:20.734537+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `225acd113f94466f063d1bb02227067d16347e1f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.804 | 7.631–8.086 | 79.76 | equal | 10.18× | — | — |
| pipeline_rdfs | 100 | python-reference | 79.448 | 77.846–84.994 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.394 | 22.626–27.253 | 54.20 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.818 | 18.341–19.030 | 80.34 | equal | 10.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 196.200 | 181.949–201.836 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.329 | 34.313–38.615 | 54.35 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 240.734 | 236.002–325.441 | 82.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 802.923 | 797.382–873.250 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 55.940 | 54.878–56.585 | 83.67 | equal | 14.35× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1258.803 | 1218.472–1322.311 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 123.840 | 120.642–125.193 | 84.29 | equal | 10.16× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 309.725 | 300.506–367.376 | 88.82 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 27.892 | 27.198–33.475 | 52.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.571 | 4.494–4.767 | 77.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 31.239 | 30.614–32.570 | 86.41 | reference | — | — | — |
| literal-type | 32 | candidate | 5.009 | 4.954–6.152 | 95.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 67.362 | 64.847–68.941 | 120.79 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.576 | 7.477–7.807 | 136.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.368 | 9.114–9.704 | 231.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 80.278 | 79.231–82.383 | 231.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.494 | 19.271–19.557 | 342.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 229.054 | 221.832–251.355 | 342.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 292.857 | 288.031–324.820 | 656.57 | reference | — | — | — |
| literal-type | 512 | candidate | 26.576 | 26.066–27.276 | 656.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 427.988 | 424.353–488.198 | 1064.89 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 35.769 | 35.091–36.243 | 1064.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 548.125 | 542.009–557.745 | 1661.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 49.666 | 49.327–56.136 | 1661.38 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
