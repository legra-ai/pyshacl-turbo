# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T11:51:41.509413+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `d99eb29f35453dc0bcdb50cac6fff16c99e3224c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.969 | 5.780–6.261 | 60.31 | equal | 11.52× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.775 | 61.194–109.434 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.477 | 16.772–21.317 | 61.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.757 | 8.238–11.081 | 60.77 | equal | 16.93× | — | — |
| pipeline_owlrl | 100 | python-reference | 148.248 | 142.930–161.394 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 36.629 | 32.494–46.057 | 62.45 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 184.528 | 153.598–272.068 | 77.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 793.352 | 729.373–1061.541 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.419 | 39.230–55.193 | 65.80 | equal | 16.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1251.110 | 1160.588–1335.365 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 54.574 | 46.983–58.575 | 64.89 | equal | 22.93× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 243.328 | 183.941–293.577 | 78.84 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1963.425 | 1740.343–2244.442 | 266.45 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 21110.989 | 18913.136–22456.180 | 140.64 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 385.928 | 370.080–620.457 | 130.75 | equal | 54.70× | — | — |
| pipeline_owlrl | 10000 | python-reference | 13242.745 | 10637.804–14351.612 | 149.73 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 570.874 | 546.754–933.341 | 115.02 | equal | 23.20× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2589.049 | 2304.713–3473.938 | 266.86 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.577 | 3.477–3.776 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.233 | 20.757–22.185 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.763 | 2.591–2.871 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.226 | 4.313–6.523 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.911 | 2.797–3.059 | 57.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.944 | 25.913–37.199 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.539 | 3.474–4.023 | 57.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.937 | 5.839–6.078 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.622 | 51.061–54.779 | 47.56 | reference | — | — | — |
| literal-type | 128 | python-reference | 72.019 | 68.164–74.021 | 47.61 | reference | — | — | — |
| literal-type | 128 | candidate | 5.958 | 5.042–9.037 | 57.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.626 | 8.090–10.455 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.637 | 15.763–18.302 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.301 | 183.420–214.264 | 49.19 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.102 | 7.742–8.744 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.476 | 21.966–27.769 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 255.376 | 227.285–278.307 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 11.706 | 10.877–14.277 | 60.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 13.035 | 12.804–14.176 | 62.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 376.403 | 345.169–471.685 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.807 | 28.651–32.668 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.571 | 39.768–48.547 | 63.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 19.801 | 19.259–22.514 | 63.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 470.682 | 441.309–488.825 | 52.00 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
