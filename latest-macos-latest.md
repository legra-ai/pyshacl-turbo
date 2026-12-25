# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T09:05:20.257768+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.790 | 9.852–15.932 | 60.31 | equal | 4.79× | — | — |
| pipeline_rdfs | 100 | python-reference | 56.473 | 54.379–61.538 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.206 | 15.586–21.892 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.341 | 8.035–15.970 | 60.77 | equal | 16.38× | — | — |
| pipeline_owlrl | 100 | python-reference | 169.356 | 148.633–201.200 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 55.685 | 49.548–61.360 | 62.64 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 181.920 | 176.519–237.796 | 77.84 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 705.595 | 663.806–915.634 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.463 | 35.876–48.416 | 65.88 | equal | 19.35× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1224.848 | 1146.083–1347.826 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 53.530 | 44.144–59.399 | 64.91 | equal | 22.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 281.328 | 233.265–424.799 | 78.89 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.044 | 3.869–5.671 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 25.529 | 21.647–27.417 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.636 | 2.367–3.269 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.647 | 22.582–28.935 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 3.468 | 3.046–7.184 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 6.377 | 5.769–10.803 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.375 | 6.642–11.498 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.643 | 56.672–68.554 | 47.59 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.427 | 3.940–4.939 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.461 | 6.803–8.978 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.247 | 4.675–7.103 | 57.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 105.304 | 81.196–134.698 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.479 | 8.495–10.751 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.268 | 17.218–21.475 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 225.940 | 203.906–254.613 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 266.866 | 261.435–298.249 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 11.694 | 10.858–17.195 | 60.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.095 | 23.325–24.380 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 25.761 | 24.682–36.160 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 348.662 | 327.478–412.405 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.713 | 13.299–15.197 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 35.746 | 33.524–43.599 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 466.616 | 453.077–532.659 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.582 | 17.101–21.890 | 63.30 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
