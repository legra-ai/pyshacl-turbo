# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T07:30:25.753710+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `83fe1c049705078ae51462d157d900ef68df6489`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.602 | 7.342–7.809 | 79.49 | equal | 9.41× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.537 | 70.875–74.791 | 55.80 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.274 | 20.813–25.148 | 54.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.194 | 16.632–20.539 | 80.32 | equal | 9.44× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.330 | 161.582–165.282 | 55.93 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.328 | 32.014–35.544 | 54.28 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 216.931 | 212.980–287.874 | 82.46 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 733.123 | 726.759–800.842 | 61.11 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.072 | 52.919–55.214 | 83.68 | equal | 13.56× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1164.466 | 1151.212–1253.851 | 62.25 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 110.485 | 109.382–110.931 | 84.27 | equal | 10.54× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 287.150 | 282.900–347.685 | 89.07 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.719 | 24.447–25.313 | 52.75 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.087 | 4.026–4.174 | 76.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.659 | 28.292–34.334 | 86.62 | reference | — | — | — |
| literal-type | 32 | candidate | 4.636 | 4.491–4.732 | 96.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.554 | 60.376–62.041 | 121.12 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.859 | 6.691–7.169 | 136.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.568 | 8.324–10.897 | 232.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.543 | 74.833–76.719 | 232.11 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.542 | 17.403–17.848 | 342.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.699 | 199.131–235.191 | 342.84 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.844 | 258.788–296.028 | 657.02 | reference | — | — | — |
| literal-type | 512 | candidate | 24.074 | 23.780–24.235 | 657.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 387.427 | 382.447–446.266 | 1065.34 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.874 | 32.306–33.518 | 1065.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 509.733 | 504.943–513.085 | 1656.70 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.746 | 45.400–46.242 | 1656.70 | different | — | logical_inplace_owlrl_different | — |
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
