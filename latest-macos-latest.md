# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T14:44:28.267695+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `fd924c2f49544191be6c3f1ece2a4e79d1a75a4d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.596 | 6.610–10.720 | 61.61 | equal | 10.66× | — | — |
| pipeline_rdfs | 100 | python-reference | 91.596 | 87.378–149.702 | 59.14 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 27.538 | 22.488–29.611 | 61.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.105 | 9.448–17.203 | 61.92 | equal | 17.53× | — | — |
| pipeline_owlrl | 100 | python-reference | 229.699 | 189.552–243.371 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 52.598 | 38.358–67.554 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 243.672 | 169.627–311.980 | 78.05 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1032.314 | 977.344–1130.852 | 64.86 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 58.622 | 39.970–61.412 | 67.16 | equal | 17.61× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1586.931 | 1392.102–1745.776 | 65.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 73.793 | 63.509–91.602 | 66.16 | equal | 21.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 316.722 | 242.733–461.304 | 78.91 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 5.921 | 4.181–8.175 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 42.884 | 37.280–55.924 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.114 | 3.394–7.346 | 58.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.101 | 34.340–46.017 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 3.710 | 3.535–6.506 | 58.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.561 | 3.807–11.093 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 10.101 | 6.946–16.147 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 69.566 | 60.193–81.790 | 47.42 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.482 | 3.824–4.938 | 58.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.855 | 8.085–10.038 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.720 | 4.997–10.984 | 58.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 87.451 | 76.713–127.091 | 47.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.519 | 8.425–11.009 | 61.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 23.639 | 18.594–30.270 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 271.983 | 264.338–338.806 | 49.08 | reference | — | — | — |
| literal-type | 512 | python-reference | 441.357 | 405.828–483.030 | 49.70 | reference | — | — | — |
| literal-type | 512 | candidate | 21.598 | 16.001–25.145 | 61.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 43.168 | 30.394–53.160 | 60.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 53.941 | 43.758–62.663 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 602.892 | 562.853–763.570 | 51.30 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 16.267 | 15.210–24.057 | 64.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 65.007 | 53.904–77.147 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 555.322 | 535.264–811.652 | 51.89 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.472 | 20.009–31.569 | 64.70 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.50, rdflib-turbo 0.2.64

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
