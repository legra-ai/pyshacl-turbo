# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T23:03:56.405261+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `234c4cd944acd4f59e04217dfc715bf1fbd5d82c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.661 | 8.341–9.092 | 91.54 | equal | 11.19× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.897 | 95.492–101.018 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.754 | 25.603–29.850 | 77.68 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.964 | 11.809–12.338 | 92.44 | equal | 18.36× | — | — |
| pipeline_owlrl | 100 | python-reference | 219.671 | 217.230–222.609 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 47.086 | 43.698–49.197 | 80.80 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 217.571 | 215.528–307.918 | 93.05 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 952.700 | 944.905–1046.611 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.119 | 51.929–54.566 | 95.05 | equal | 17.94× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1515.787 | 1504.748–1656.429 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.659 | 63.961–66.085 | 96.20 | equal | 23.44× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 296.398 | 291.364–405.020 | 97.25 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.708 | 4.614–4.754 | 75.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.272 | 31.726–32.432 | 61.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.268 | 3.207–3.435 | 86.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.795 | 37.349–41.548 | 103.72 | reference | — | — | — |
| literal-type | 32 | candidate | 3.654 | 3.605–3.693 | 113.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.258 | 5.160–5.437 | 122.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.347 | 8.210–8.580 | 156.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.403 | 76.376–79.382 | 163.26 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.987 | 4.859–5.072 | 185.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.549 | 10.294–10.762 | 321.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.252 | 6.098–6.368 | 321.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 97.315 | 95.751–98.510 | 321.54 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.181 | 10.975–11.476 | 487.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.840 | 22.690–23.013 | 487.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 265.451 | 258.914–301.302 | 487.61 | reference | — | — | — |
| literal-type | 512 | python-reference | 341.952 | 338.252–388.712 | 955.73 | reference | — | — | — |
| literal-type | 512 | candidate | 15.699 | 15.494–15.962 | 955.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.301 | 31.235–31.871 | 955.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 42.741 | 41.919–42.961 | 1558.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 505.221 | 501.961–599.878 | 1558.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.884 | 18.472–19.241 | 1558.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 59.283 | 58.800–59.895 | 2470.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 671.894 | 662.120–685.363 | 2470.42 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.895 | 27.529–28.145 | 2470.42 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.56, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
