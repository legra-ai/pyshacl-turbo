# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T00:33:05.004858+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `457445c4efed04b415c8f94717f4a89507c2c03a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.812 | 5.939–11.996 | 61.23 | equal | 9.39× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.936 | 60.090–70.495 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.880 | 15.843–19.883 | 61.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.938 | 7.574–20.114 | 61.73 | equal | 15.06× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.697 | 145.599–187.934 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.035 | 28.041–32.547 | 62.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 201.988 | 132.069–228.103 | 78.08 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 640.793 | 612.666–738.915 | 64.86 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.269 | 32.604–38.698 | 66.89 | equal | 18.70× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1074.053 | 998.584–1166.415 | 65.94 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.415 | 44.021–57.017 | 65.92 | equal | 22.18× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 254.946 | 206.877–332.840 | 78.81 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.042 | 3.822–6.418 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.339 | 19.156–24.190 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.318 | 2.103–3.258 | 58.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.106 | 22.431–28.046 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 2.639 | 2.413–3.003 | 58.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.210 | 3.864–4.470 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.453 | 6.130–11.846 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.542 | 46.576–59.439 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.747 | 3.245–5.152 | 58.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.235 | 7.774–9.414 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.580 | 4.314–5.133 | 58.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.175 | 61.441–69.893 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.387 | 7.550–9.359 | 60.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.468 | 15.381–20.617 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.859 | 186.128–229.298 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 235.108 | 215.723–266.518 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 10.556 | 9.920–13.180 | 61.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.174 | 19.469–26.993 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.341 | 26.350–32.384 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 341.750 | 329.989–423.059 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.269 | 11.879–13.690 | 63.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.978 | 36.093–43.673 | 63.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 432.250 | 428.184–438.333 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.344 | 17.424–24.700 | 64.55 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.46, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
