# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T12:54:51.631057+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `7999ec1f78914e7eefecd5e36ef0821c74f37efe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.693 | 7.450–8.008 | 79.78 | equal | 9.27× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.305 | 70.942–74.239 | 55.68 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.104 | 20.802–24.924 | 54.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.796 | 16.600–17.098 | 80.53 | equal | 10.01× | — | — |
| pipeline_owlrl | 100 | python-reference | 168.110 | 166.704–169.771 | 56.01 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.068 | 31.624–34.876 | 54.39 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 211.027 | 210.278–285.838 | 82.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 731.881 | 722.697–799.728 | 61.16 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.831 | 51.035–54.141 | 83.79 | equal | 14.12× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1121.811 | 1119.259–1208.115 | 62.24 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 106.877 | 106.194–107.626 | 84.44 | equal | 10.50× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.728 | 276.784–351.019 | 88.99 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.427 | 23.888–24.846 | 52.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.022 | 3.957–4.088 | 77.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.530 | 27.749–28.680 | 86.36 | reference | — | — | — |
| literal-type | 32 | candidate | 4.486 | 4.390–4.642 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.758 | 59.147–61.071 | 120.74 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.791 | 6.575–6.960 | 136.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.366 | 8.138–8.445 | 231.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.986 | 72.394–74.532 | 231.68 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.145 | 17.014–17.253 | 342.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 204.456 | 201.992–228.902 | 342.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.995 | 258.647–288.878 | 656.70 | reference | — | — | — |
| literal-type | 512 | candidate | 23.485 | 23.021–23.694 | 656.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.352 | 372.579–439.664 | 1065.15 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.077 | 31.815–32.663 | 1065.15 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 503.490 | 501.731–509.104 | 1661.32 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.189 | 43.728–45.149 | 1661.32 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a10, pyshacl-turbo 0.10.23, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
