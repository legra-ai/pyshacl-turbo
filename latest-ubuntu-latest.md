# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T10:05:41.836558+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `f9970cc774152621b44ea000134c31ee3fb9b3ed`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.913 | 7.581–8.685 | 79.75 | equal | 8.85× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.014 | 68.979–72.797 | 55.46 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 26.192 | 21.969–32.572 | 54.20 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.099 | 16.951–17.477 | 80.36 | equal | 9.69× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.686 | 165.114–167.700 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.724 | 33.830–38.505 | 54.34 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 223.566 | 217.526–345.600 | 82.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 719.029 | 718.331–838.905 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.881 | 53.481–55.806 | 83.63 | equal | 13.10× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1154.067 | 1133.839–1289.107 | 62.13 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 103.785 | 102.720–105.461 | 84.45 | equal | 11.12× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 293.490 | 287.007–375.793 | 88.99 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.479 | 23.837–25.507 | 52.16 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.040 | 3.926–4.067 | 77.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.985 | 27.785–28.964 | 86.29 | reference | — | — | — |
| literal-type | 32 | candidate | 4.476 | 4.359–4.517 | 95.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.738 | 58.586–60.330 | 120.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.801 | 6.567–6.907 | 136.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.469 | 8.209–8.556 | 231.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 76.337 | 75.487–77.179 | 231.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.629 | 17.386–18.041 | 342.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.600 | 198.626–238.877 | 342.39 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.706 | 257.960–309.690 | 656.63 | reference | — | — | — |
| literal-type | 512 | candidate | 24.102 | 23.774–24.584 | 656.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.573 | 379.040–473.512 | 1064.89 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.924 | 31.587–32.282 | 1064.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 517.372 | 504.002–530.859 | 1661.20 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.939 | 44.268–45.251 | 1661.20 | different | — | logical_inplace_owlrl_different | — |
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
