# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T15:20:58.631119+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.032 | 7.668–8.316 | 89.21 | equal | 11.95× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.022 | 94.794–98.082 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.504 | 24.962–27.954 | 77.98 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.708 | 11.466–11.846 | 90.01 | equal | 18.92× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.544 | 220.316–223.058 | 55.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.943 | 41.367–45.098 | 80.22 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 207.235 | 201.541–286.405 | 93.33 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1002.288 | 999.101–1095.024 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.244 | 50.729–53.450 | 92.71 | equal | 19.56× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1530.760 | 1517.995–1634.081 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.419 | 61.942–64.626 | 93.80 | equal | 24.14× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 264.521 | 260.658–362.653 | 97.01 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.403 | 4.297–4.480 | 74.99 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.721 | 32.562–33.615 | 61.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.146 | 3.054–3.190 | 83.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.770 | 37.580–38.030 | 103.65 | reference | — | — | — |
| literal-type | 32 | candidate | 3.490 | 3.411–3.593 | 113.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.840 | 4.706–5.073 | 122.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.661 | 7.534–7.764 | 156.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.813 | 79.267–80.528 | 163.17 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.741 | 4.638–4.878 | 184.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.531 | 9.452–9.671 | 321.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.119 | 5.918–6.245 | 321.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.681 | 99.323–100.941 | 321.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.126 | 10.853–11.588 | 487.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.322 | 21.189–21.680 | 487.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 265.342 | 264.027–293.513 | 487.75 | reference | — | — | — |
| literal-type | 512 | python-reference | 346.880 | 345.816–374.689 | 955.85 | reference | — | — | — |
| literal-type | 512 | candidate | 16.166 | 15.931–16.571 | 955.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.361 | 28.781–30.390 | 955.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.534 | 37.991–39.698 | 1558.43 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 519.789 | 506.799–604.718 | 1558.43 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.854 | 18.511–19.420 | 1558.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.357 | 52.857–54.534 | 2470.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 656.382 | 649.423–680.304 | 2470.42 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.629 | 28.040–29.108 | 2470.42 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
