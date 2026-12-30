# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T10:17:47.024452+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `fbed3b17a543aee15f6dd48f30193a8d495353df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.774 | 5.770–8.689 | 61.97 | equal | 12.29× | — | — |
| pipeline_rdfs | 100 | python-reference | 83.237 | 61.203–101.147 | 59.20 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.705 | 16.344–43.981 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.243 | 8.908–10.738 | 62.34 | equal | 18.42× | — | — |
| pipeline_owlrl | 100 | python-reference | 170.235 | 164.502–208.555 | 59.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.773 | 31.888–38.374 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 176.082 | 147.607–226.584 | 77.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 746.263 | 666.684–856.718 | 64.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.375 | 33.716–37.611 | 67.62 | equal | 20.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1007.034 | 979.818–1062.860 | 65.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 44.617 | 42.783–48.126 | 66.53 | equal | 22.57× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 253.214 | 201.046–314.400 | 78.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.929 | 3.955–5.247 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.018 | 24.026–40.104 | 47.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.359 | 3.140–5.746 | 58.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.297 | 27.031–34.510 | 47.44 | reference | — | — | — |
| literal-type | 32 | candidate | 3.753 | 3.376–5.086 | 58.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 6.557 | 4.887–8.777 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.831 | 6.318–13.794 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 74.106 | 66.432–88.692 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.304 | 3.821–7.166 | 58.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.207 | 7.695–13.233 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.017 | 5.167–9.234 | 58.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 79.180 | 76.061–91.159 | 47.48 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.775 | 8.301–9.879 | 61.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.477 | 16.215–18.733 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 213.259 | 190.074–237.554 | 49.19 | reference | — | — | — |
| literal-type | 512 | python-reference | 278.437 | 240.944–332.565 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 9.987 | 9.796–13.333 | 61.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.020 | 19.626–27.798 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.378 | 26.528–33.195 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 392.511 | 332.554–452.832 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.493 | 12.143–18.966 | 63.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.354 | 39.945–61.880 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 604.613 | 544.551–710.287 | 51.88 | reference | — | — | — |
| literal-type | 1000 | candidate | 25.493 | 22.290–28.772 | 64.59 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
