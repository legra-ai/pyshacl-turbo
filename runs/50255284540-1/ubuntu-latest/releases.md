# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T08:48:11.998496+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `381ec74a7e622c5144400e95e801f477873af40c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.274 | 8.833–9.401 | 78.02 | equal | 10.35× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.015 | 94.536–98.617 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.358 | 27.118–32.044 | 54.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.473 | 20.167–23.261 | 79.48 | equal | 10.76× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.283 | 219.152–222.636 | 55.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.811 | 41.428–45.665 | 54.35 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 271.229 | 265.212–359.031 | 82.54 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1000.543 | 993.609–1089.709 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 63.425 | 61.880–65.151 | 81.52 | equal | 15.78× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1544.628 | 1528.319–1632.580 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 128.256 | 127.473–129.691 | 83.46 | equal | 12.04× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 361.775 | 354.650–430.346 | 88.96 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.529 | 32.373–32.997 | 52.34 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.999 | 4.868–5.046 | 75.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.897 | 37.504–38.258 | 86.46 | reference | — | — | — |
| literal-type | 32 | candidate | 5.536 | 5.461–5.565 | 95.96 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.913 | 79.185–81.744 | 120.96 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.342 | 8.243–8.510 | 136.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.287 | 10.120–12.346 | 231.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.734 | 98.388–100.028 | 231.90 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.730 | 22.370–30.972 | 342.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 265.344 | 264.223–295.979 | 342.73 | reference | — | — | — |
| literal-type | 512 | python-reference | 347.829 | 345.623–375.324 | 656.85 | reference | — | — | — |
| literal-type | 512 | candidate | 30.077 | 29.594–30.347 | 656.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 518.439 | 512.249–589.413 | 1065.20 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.500 | 39.041–39.890 | 1065.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 659.527 | 654.107–668.098 | 1656.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 55.165 | 54.407–56.152 | 1656.38 | different | — | logical_inplace_owlrl_different | — |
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
