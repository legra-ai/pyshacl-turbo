# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T08:25:13.349137+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `d813d18d8aaef83987161cb355eea3432c6e6052`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.345 | 9.071–10.254 | 79.71 | equal | 10.27× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.947 | 94.829–98.116 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.031 | 26.887–31.514 | 54.15 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.262 | 19.994–20.659 | 80.35 | equal | 10.90× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.863 | 219.765–224.651 | 55.71 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.971 | 41.414–45.269 | 54.20 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 273.990 | 267.153–372.962 | 82.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 999.660 | 995.294–1096.482 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.760 | 64.087–67.176 | 83.63 | equal | 15.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1531.793 | 1511.935–1632.483 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 125.007 | 123.943–125.555 | 84.44 | equal | 12.25× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 366.190 | 353.042–441.044 | 88.86 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.678 | 32.418–33.091 | 52.37 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.912 | 4.815–5.077 | 77.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.929 | 37.591–38.411 | 86.37 | reference | — | — | — |
| literal-type | 32 | candidate | 5.447 | 5.391–5.593 | 95.99 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.232 | 80.434–82.002 | 120.87 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.183 | 8.120–8.350 | 136.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.055 | 9.923–10.298 | 231.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.441 | 99.262–100.209 | 231.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.339 | 21.133–21.573 | 342.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.657 | 268.269–302.250 | 342.55 | reference | — | — | — |
| literal-type | 512 | python-reference | 350.535 | 349.066–379.636 | 656.66 | reference | — | — | — |
| literal-type | 512 | candidate | 28.998 | 28.627–29.342 | 656.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 517.101 | 505.157–583.668 | 1064.95 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.902 | 37.431–38.450 | 1064.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 662.593 | 653.438–666.449 | 1661.32 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.883 | 52.251–53.647 | 1661.32 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.21, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
