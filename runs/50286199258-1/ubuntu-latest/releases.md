# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T12:53:07.732571+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `c26469317bf92dae76d6c60b3d4db21b591a55b1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.658 | 6.554–6.856 | 78.38 | equal | 10.34× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.833 | 67.293–71.022 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 19.944 | 19.859–23.826 | 54.19 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.984 | 15.809–19.255 | 79.08 | equal | 9.91× | — | — |
| pipeline_owlrl | 100 | python-reference | 158.331 | 156.275–162.547 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 30.745 | 30.489–33.806 | 54.25 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 211.438 | 207.611–296.721 | 82.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 712.206 | 697.735–795.102 | 60.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.793 | 46.352–56.931 | 81.97 | equal | 14.60× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1122.569 | 1087.069–1186.098 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.015 | 104.506–112.935 | 83.08 | equal | 10.39× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.461 | 278.699–354.466 | 88.83 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.556 | 23.215–24.095 | 52.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.923 | 3.907–3.955 | 75.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.478 | 26.363–27.043 | 86.69 | reference | — | — | — |
| literal-type | 32 | candidate | 4.452 | 4.357–4.536 | 96.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.903 | 56.470–58.072 | 121.06 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.465 | 6.409–6.634 | 136.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.958 | 7.898–8.004 | 232.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 71.459 | 69.997–74.697 | 232.07 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.909 | 16.664–17.982 | 342.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.423 | 191.288–233.058 | 342.89 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.649 | 243.799–284.629 | 656.89 | reference | — | — | — |
| literal-type | 512 | candidate | 22.935 | 22.493–23.425 | 656.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 369.689 | 361.618–429.907 | 1065.36 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.707 | 30.693–32.896 | 1065.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 469.910 | 466.168–477.928 | 1656.56 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.087 | 43.022–48.020 | 1656.56 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.31, rdflib-turbo 0.2.8

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
