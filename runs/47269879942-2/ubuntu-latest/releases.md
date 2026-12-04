# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T05:14:01.925495+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `32fe86ac5d83350e9a394d49cf1ee4ed3fe545d9`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.489 | 9.202–9.573 | 79.79 | equal | 10.09× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.767 | 95.124–98.283 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.222 | 27.098–31.867 | 53.98 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.271 | 20.837–21.573 | 80.39 | equal | 10.50× | — | — |
| pipeline_owlrl | 100 | python-reference | 223.357 | 221.170–224.241 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.681 | 42.113–50.558 | 54.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 288.106 | 276.096–409.339 | 82.56 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1014.436 | 1007.038–1137.307 | 61.11 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 67.423 | 66.520–68.668 | 83.81 | equal | 15.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1635.373 | 1633.103–1771.988 | 62.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 125.752 | 123.511–126.713 | 84.36 | equal | 13.00× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 375.271 | 362.546–461.939 | 89.01 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 33.334 | 33.041–33.857 | 52.25 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.081 | 5.014–5.197 | 77.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.534 | 37.146–37.636 | 86.25 | reference | — | — | — |
| literal-type | 32 | candidate | 5.707 | 5.628–5.832 | 95.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.964 | 80.538–85.018 | 120.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.779 | 8.517–8.887 | 136.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.426 | 10.227–10.484 | 231.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.571 | 99.268–100.719 | 231.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.364 | 21.152–21.609 | 342.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 268.249 | 266.380–302.741 | 342.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 350.726 | 346.971–391.538 | 656.52 | reference | — | — | — |
| literal-type | 512 | candidate | 28.997 | 28.559–29.812 | 656.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 516.136 | 510.563–596.004 | 1064.73 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.925 | 38.139–39.695 | 1064.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 671.771 | 667.108–681.240 | 1656.15 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.692 | 52.490–53.462 | 1656.15 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.15, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
