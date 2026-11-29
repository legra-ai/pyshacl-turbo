# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-29T19:11:28.997936+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `cff9ede205bf15ddbdd585ec63f2de04df6a3f9a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.216 | 8.997–9.650 | 79.99 | equal | 10.31× | — | — |
| pipeline_rdfs | 100 | python-reference | 94.994 | 94.339–98.487 | 55.63 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.643 | 27.237–32.699 | 54.10 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.129 | 19.835–20.455 | 80.86 | equal | 10.91× | — | — |
| pipeline_owlrl | 100 | python-reference | 219.604 | 217.332–222.403 | 55.93 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.774 | 41.565–45.576 | 54.24 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 273.366 | 264.173–354.864 | 82.43 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1008.584 | 1003.816–1085.908 | 61.20 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.482 | 63.732–66.849 | 83.80 | equal | 15.40× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1570.998 | 1546.095–1647.736 | 62.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 125.081 | 123.898–126.857 | 84.73 | equal | 12.56× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 362.701 | 354.469–429.599 | 89.04 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.621 | 32.319–32.948 | 52.46 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.829 | 4.733–6.047 | 77.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.646 | 37.454–37.891 | 86.33 | reference | — | — | — |
| literal-type | 32 | candidate | 5.450 | 5.366–5.510 | 95.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.958 | 80.090–81.732 | 120.71 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.106 | 7.940–8.289 | 120.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.076 | 9.735–10.279 | 229.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.688 | 99.403–101.410 | 229.14 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.054 | 20.971–21.600 | 340.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 268.404 | 264.287–295.027 | 340.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 348.926 | 347.815–378.814 | 656.46 | reference | — | — | — |
| literal-type | 512 | candidate | 28.717 | 28.313–28.906 | 656.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 501.755 | 496.032–576.353 | 1064.75 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.269 | 37.871–38.612 | 1064.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 662.985 | 658.757–672.754 | 1660.30 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.245 | 51.755–53.103 | 1660.30 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
