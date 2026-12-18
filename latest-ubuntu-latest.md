# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T09:22:54.975100+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `381ec74a7e622c5144400e95e801f477873af40c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.281 | 7.042–7.941 | 78.54 | equal | 9.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.550 | 70.679–75.883 | 55.68 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.975 | 20.735–24.930 | 54.37 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.280 | 16.990–20.404 | 79.16 | equal | 9.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.596 | 164.297–168.248 | 55.95 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.541 | 32.183–35.546 | 54.32 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 216.859 | 213.283–302.386 | 82.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 740.458 | 730.313–814.528 | 61.10 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.374 | 49.006–50.646 | 82.09 | equal | 15.00× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1143.496 | 1132.220–1234.812 | 62.25 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.444 | 107.404–110.494 | 83.20 | equal | 10.54× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 281.206 | 276.172–347.652 | 89.18 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.141 | 23.823–24.457 | 52.71 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.108 | 4.070–4.341 | 75.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.058 | 27.881–28.277 | 86.71 | reference | — | — | — |
| literal-type | 32 | candidate | 4.617 | 4.514–4.649 | 96.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.792 | 59.133–61.104 | 121.21 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.916 | 6.718–7.043 | 136.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.540 | 8.340–10.976 | 232.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.525 | 74.133–76.503 | 232.21 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.494 | 17.300–18.354 | 343.13 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.837 | 196.752–225.388 | 343.13 | reference | — | — | — |
| literal-type | 512 | python-reference | 262.685 | 260.725–298.456 | 657.23 | reference | — | — | — |
| literal-type | 512 | candidate | 23.930 | 23.400–24.127 | 657.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 376.520 | 373.447–438.075 | 1065.45 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.765 | 32.104–33.113 | 1065.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 493.103 | 485.496–511.190 | 1656.81 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.497 | 45.089–45.992 | 1656.81 | different | — | logical_inplace_owlrl_different | — |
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
