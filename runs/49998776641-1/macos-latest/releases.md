# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T07:36:02.710350+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `83fe1c049705078ae51462d157d900ef68df6489`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.849 | 7.457–8.334 | 59.22 | equal | 8.31× | — | — |
| pipeline_rdfs | 100 | python-reference | 65.249 | 57.654–69.685 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.781 | 18.784–24.084 | 54.88 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.621 | 15.652–26.015 | 59.80 | equal | 10.16× | — | — |
| pipeline_owlrl | 100 | python-reference | 168.899 | 139.104–179.787 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.557 | 29.799–38.341 | 57.00 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 216.367 | 176.856–287.477 | 111.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 714.843 | 699.646–853.722 | 65.08 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 74.831 | 57.676–93.248 | 64.77 | equal | 9.55× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1304.358 | 1045.398–1543.366 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 110.269 | 90.622–121.697 | 64.27 | equal | 11.83× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 282.481 | 268.704–338.946 | 120.19 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.169 | 21.212–24.512 | 47.75 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.519 | 4.231–4.731 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 32.941 | 27.195–37.536 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 4.591 | 4.392–6.411 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 50.403 | 47.777–60.047 | 47.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.583 | 7.112–13.665 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.173 | 8.832–11.124 | 57.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.634 | 66.911–69.548 | 47.80 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.570 | 17.779–27.244 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 198.420 | 177.460–250.333 | 49.31 | reference | — | — | — |
| literal-type | 512 | python-reference | 233.873 | 224.760–333.082 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 22.448 | 21.860–23.636 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 373.870 | 347.087–524.150 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.035 | 28.206–29.378 | 63.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 469.113 | 458.579–530.992 | 52.22 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.614 | 41.215–62.159 | 63.55 | different | — | logical_inplace_owlrl_different | — |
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
