# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T05:37:07.508540+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `5794e835293ad03489a5cf6ac459e40869e25533`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.878 | 7.782–8.019 | 79.30 | equal | 8.65× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.167 | 67.382–70.732 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.437 | 21.235–26.998 | 53.96 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.997 | 16.836–20.065 | 79.91 | equal | 9.65× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.984 | 161.255–166.980 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.517 | 32.983–36.729 | 54.10 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 222.073 | 213.797–323.289 | 82.37 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 711.862 | 703.673–808.476 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.781 | 55.883–57.330 | 83.70 | equal | 12.54× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1154.270 | 1146.103–1281.423 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 105.968 | 105.582–107.592 | 84.11 | equal | 10.89× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 296.444 | 291.844–374.986 | 88.80 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.670 | 24.510–24.814 | 52.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.067 | 3.994–4.131 | 77.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.657 | 27.302–27.973 | 86.39 | reference | — | — | — |
| literal-type | 32 | candidate | 4.579 | 4.485–4.746 | 96.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.827 | 58.315–59.957 | 120.89 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.103 | 6.899–9.527 | 136.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.587 | 8.296–8.835 | 231.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.772 | 72.800–75.663 | 231.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.048 | 17.759–18.340 | 342.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 204.325 | 201.181–252.024 | 342.56 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.880 | 256.984–315.491 | 656.59 | reference | — | — | — |
| literal-type | 512 | candidate | 24.804 | 24.299–25.057 | 656.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.115 | 377.514–485.374 | 1064.96 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.332 | 33.095–33.733 | 1064.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 507.673 | 501.480–515.298 | 1661.23 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.393 | 44.557–46.453 | 1661.23 | different | — | logical_inplace_owlrl_different | — |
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
