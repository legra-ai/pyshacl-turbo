# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T18:34:24.539283+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `35f8501e73afabf94f1ce07b6b7c525a5bfdd67e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.951 | 6.339–7.351 | 61.95 | equal | 9.93× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.994 | 61.941–91.582 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.278 | 18.160–22.115 | 61.17 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.879 | 9.437–10.245 | 62.28 | equal | 16.59× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.887 | 152.802–182.013 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 51.319 | 41.002–56.656 | 62.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 184.313 | 160.964–245.516 | 77.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 799.019 | 703.810–1020.471 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.528 | 38.196–47.804 | 67.25 | equal | 19.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1137.674 | 1111.081–1218.372 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.110 | 44.187–56.987 | 66.33 | equal | 22.26× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 283.626 | 213.047–384.792 | 78.75 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.237 | 4.029–5.044 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.015 | 21.325–25.560 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.694 | 2.527–3.018 | 58.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.546 | 26.994–31.957 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 3.000 | 2.804–5.095 | 58.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.056 | 4.519–9.658 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.885 | 6.197–7.780 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.028 | 53.558–67.980 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.402 | 3.842–4.621 | 58.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.542 | 7.497–9.402 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.146 | 4.964–6.955 | 58.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.013 | 69.541–77.226 | 47.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.196 | 8.811–11.267 | 61.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.477 | 17.824–21.697 | 59.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 235.594 | 197.415–292.219 | 49.09 | reference | — | — | — |
| literal-type | 512 | python-reference | 262.689 | 251.807–299.290 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 13.455 | 12.565–14.595 | 61.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.857 | 23.262–30.740 | 59.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 37.915 | 31.435–42.334 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 417.909 | 375.302–449.883 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.005 | 13.464–19.577 | 64.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 46.123 | 38.404–59.675 | 63.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 501.760 | 479.789–616.074 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.202 | 17.939–20.242 | 64.48 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.51, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
