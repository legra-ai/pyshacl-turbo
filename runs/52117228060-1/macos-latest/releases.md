# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T15:24:05.767074+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a8dc8801157140e801dea294ef85cf48adad4461`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.410 | 6.095–14.482 | 60.78 | equal | 6.08× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.246 | 54.802–81.550 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.270 | 14.653–33.336 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.259 | 7.647–11.003 | 61.27 | equal | 18.05× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.142 | 159.156–178.839 | 59.88 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.798 | 39.525–59.293 | 62.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 163.257 | 146.024–261.155 | 77.91 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 799.538 | 652.907–906.093 | 65.14 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.691 | 36.154–60.655 | 66.34 | equal | 18.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1095.149 | 1035.041–1591.295 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 58.480 | 48.562–85.803 | 65.33 | equal | 18.73× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 210.137 | 182.951–277.706 | 78.91 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.455 | 3.405–3.573 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.938 | 20.736–21.668 | 47.80 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.469 | 2.396–2.743 | 57.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.224 | 22.927–23.581 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 2.652 | 2.581–2.747 | 57.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.380 | 3.983–5.678 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.658 | 5.531–6.497 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.180 | 48.915–74.819 | 47.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.423 | 3.166–4.551 | 58.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.833 | 7.681–7.932 | 57.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.467 | 3.975–4.951 | 58.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 69.694 | 63.316–82.697 | 47.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.417 | 7.595–8.770 | 60.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.156 | 15.094–21.218 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 235.618 | 202.214–254.786 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 340.449 | 291.387–422.202 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 14.682 | 13.229–18.085 | 60.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 33.435 | 26.396–40.373 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.530 | 26.444–34.168 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 503.152 | 386.461–569.221 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 21.052 | 16.495–23.987 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 60.478 | 45.883–82.374 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 753.904 | 661.872–852.931 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.561 | 21.097–26.855 | 64.05 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
