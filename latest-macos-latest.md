# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T16:34:15.785330+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `875f7b85b06171c6d63db7c32254f5d4549ba1b6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.542 | 5.571–11.485 | 60.81 | equal | 9.02× | — | — |
| pipeline_rdfs | 100 | python-reference | 77.036 | 70.191–90.197 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 21.746 | 18.284–30.900 | 61.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.315 | 10.179–15.034 | 61.30 | equal | 17.60× | — | — |
| pipeline_owlrl | 100 | python-reference | 234.349 | 213.443–260.478 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 55.804 | 42.388–62.806 | 62.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 244.632 | 218.290–316.848 | 77.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1002.667 | 984.111–1141.129 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.906 | 43.082–61.834 | 66.41 | equal | 20.50× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1460.929 | 1270.084–1625.907 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 55.544 | 45.526–69.756 | 65.34 | equal | 26.30× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 256.077 | 224.243–381.195 | 78.73 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.719 | 3.896–11.981 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.816 | 25.256–36.951 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.666 | 3.572–4.598 | 57.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.561 | 26.799–43.813 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 3.390 | 2.885–4.967 | 57.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.590 | 4.125–10.022 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.513 | 6.801–7.673 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 85.699 | 66.427–103.103 | 47.41 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.723 | 3.957–5.782 | 57.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.287 | 9.156–12.451 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.294 | 5.174–8.115 | 58.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 109.627 | 89.776–117.373 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.614 | 9.290–21.023 | 60.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.726 | 19.239–26.497 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 235.652 | 201.333–279.767 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 364.133 | 246.159–426.397 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 15.586 | 12.117–21.689 | 60.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 27.783 | 23.723–35.366 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.099 | 30.709–46.802 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.342 | 357.945–490.468 | 51.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.581 | 12.558–15.642 | 63.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.058 | 37.791–64.376 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 476.869 | 460.311–551.919 | 52.00 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.712 | 18.631–25.864 | 63.84 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
