# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T17:29:25.384462+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b992b579bc68c7c1cb4636657377c19413a3d61d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.753 | 6.086–10.454 | 59.67 | equal | 7.63× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.766 | 59.909–71.995 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.659 | 17.091–20.263 | 61.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.911 | 8.687–11.571 | 60.27 | equal | 16.58× | — | — |
| pipeline_owlrl | 100 | python-reference | 147.779 | 144.330–183.112 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.923 | 28.038–31.573 | 62.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 155.332 | 139.320–206.497 | 77.69 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 646.097 | 590.916–693.523 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.083 | 35.497–41.765 | 65.22 | equal | 15.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1199.172 | 1092.618–1370.297 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.984 | 43.267–50.578 | 64.22 | equal | 26.08× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 266.740 | 228.752–546.662 | 78.88 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 7.148 | 3.465–9.185 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.718 | 21.037–26.486 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.706 | 2.421–3.328 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.614 | 23.759–33.811 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 2.922 | 2.793–2.996 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.382 | 4.282–4.595 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.817 | 5.535–6.540 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.963 | 50.841–59.376 | 47.58 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.566 | 3.453–3.880 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.694 | 7.228–8.199 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.561 | 4.177–6.098 | 57.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.510 | 63.289–71.985 | 47.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.940 | 7.184–8.342 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.894 | 14.798–22.906 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 177.459 | 172.904–207.960 | 49.31 | reference | — | — | — |
| literal-type | 512 | python-reference | 229.196 | 221.609–264.712 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 10.348 | 10.015–11.993 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.232 | 19.403–22.576 | 60.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.904 | 26.791–34.995 | 63.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 356.563 | 329.758–430.674 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.349 | 12.121–16.670 | 62.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 48.365 | 42.113–62.477 | 63.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 449.979 | 405.634–466.608 | 52.08 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.294 | 17.457–25.523 | 62.97 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
