# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T22:57:55.613197+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `4847a8fb95c7f5e798893e407c7d764bb53dc069`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.528 | 6.067–9.139 | 59.91 | equal | 10.81× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.579 | 63.691–73.957 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.282 | 18.640–30.993 | 61.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.042 | 7.873–13.841 | 60.59 | equal | 18.66× | — | — |
| pipeline_owlrl | 100 | python-reference | 168.759 | 149.848–180.397 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.110 | 29.767–34.607 | 62.45 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 159.417 | 144.085–215.922 | 78.06 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 721.555 | 670.189–851.011 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.088 | 39.757–42.843 | 65.52 | equal | 17.56× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1070.812 | 1056.651–1179.207 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.524 | 45.908–50.828 | 64.64 | equal | 22.07× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 211.606 | 193.263–362.184 | 78.72 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.084 | 3.746–4.162 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.920 | 21.596–25.912 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.858 | 2.481–3.182 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.571 | 24.494–28.117 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 3.161 | 2.761–3.637 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.537 | 4.099–9.182 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.413 | 5.591–7.229 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.297 | 53.212–57.333 | 47.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.065 | 3.838–5.738 | 57.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.029 | 6.872–8.420 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.878 | 4.601–5.154 | 57.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.509 | 65.576–90.141 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.786 | 7.987–9.371 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.243 | 17.818–27.428 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.173 | 173.510–220.553 | 49.00 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.932 | 234.328–304.332 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 11.679 | 10.163–12.528 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.453 | 20.193–28.096 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.485 | 26.630–35.403 | 62.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 396.628 | 374.253–475.527 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.641 | 13.070–15.883 | 62.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.119 | 39.767–46.979 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 452.785 | 442.244–505.344 | 51.78 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.153 | 18.386–22.811 | 63.09 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
