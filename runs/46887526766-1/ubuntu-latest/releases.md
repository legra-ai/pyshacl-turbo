# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T14:09:48.311438+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `6915292cacfb406e97b25aa86406b0cefff13ef7`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.520 | 9.287–9.707 | 79.98 | equal | 9.22× | — | — |
| pipeline_rdfs | 100 | python-reference | 87.787 | 87.172–91.289 | 55.64 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.688 | 27.530–33.154 | 54.33 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.417 | 21.255–28.451 | 80.82 | equal | 9.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 209.406 | 206.526–212.616 | 55.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.173 | 41.277–50.785 | 54.36 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 278.329 | 270.137–383.487 | 82.58 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 925.069 | 913.023–1036.767 | 61.16 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 69.994 | 67.887–70.494 | 83.86 | equal | 13.22× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1451.759 | 1446.692–1581.373 | 62.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 131.605 | 131.241–133.600 | 84.49 | equal | 11.03× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 380.759 | 370.751–472.683 | 88.80 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 30.759 | 30.414–31.473 | 52.32 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.137 | 5.045–5.417 | 77.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.414 | 35.657–37.603 | 86.20 | reference | — | — | — |
| literal-type | 32 | candidate | 5.757 | 5.646–5.921 | 95.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 76.182 | 75.930–76.908 | 120.57 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.909 | 8.693–9.711 | 120.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.741 | 10.565–11.055 | 229.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 95.945 | 95.364–99.311 | 229.03 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.607 | 22.380–23.069 | 340.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 260.183 | 257.707–298.287 | 340.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 342.352 | 338.514–391.158 | 656.31 | reference | — | — | — |
| literal-type | 512 | candidate | 31.313 | 30.838–32.056 | 656.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 486.124 | 477.029–589.398 | 1064.80 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.171 | 40.642–41.623 | 1064.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 637.114 | 626.632–648.145 | 1660.34 | reference | — | — | — |
| literal-type | 1000 | candidate | 56.780 | 56.473–57.704 | 1660.34 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.13, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
