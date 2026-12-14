# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T09:37:20.334432+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `f9970cc774152621b44ea000134c31ee3fb9b3ed`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.902 | 8.550–15.876 | 58.70 | equal | 8.51× | — | — |
| pipeline_rdfs | 100 | python-reference | 101.331 | 87.030–138.601 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 19.361 | 18.989–28.688 | 54.91 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.134 | 15.960–26.003 | 59.19 | equal | 7.85× | — | — |
| pipeline_owlrl | 100 | python-reference | 158.103 | 142.718–173.779 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 37.176 | 29.310–50.305 | 57.02 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 213.253 | 192.774–349.924 | 110.33 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 802.898 | 690.305–1484.532 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 73.322 | 61.477–104.345 | 64.45 | equal | 10.95× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1249.553 | 1229.646–1505.193 | 66.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.840 | 86.992–120.723 | 63.80 | equal | 13.18× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 283.518 | 233.071–361.305 | 118.52 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 19.745 | 19.673–21.943 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.773 | 3.719–3.971 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.216 | 22.905–24.574 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 5.055 | 4.317–7.720 | 56.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.825 | 48.153–50.459 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.076 | 6.250–8.771 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.286 | 8.651–16.461 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 61.231 | 60.583–76.215 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.503 | 17.207–26.500 | 59.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 252.357 | 201.030–283.543 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 271.194 | 228.664–292.757 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 29.156 | 25.433–33.096 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 386.743 | 360.149–466.117 | 51.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.869 | 34.863–84.994 | 62.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 768.562 | 628.443–959.105 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 57.608 | 46.109–70.638 | 63.25 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.22, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
