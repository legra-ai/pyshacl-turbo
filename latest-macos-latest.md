# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T10:24:41.602146+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `d99eb29f35453dc0bcdb50cac6fff16c99e3224c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.693 | 7.596–15.541 | 60.39 | equal | 10.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 108.276 | 102.207–152.694 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.776 | 20.036–26.889 | 61.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.926 | 9.560–27.414 | 60.80 | equal | 13.09× | — | — |
| pipeline_owlrl | 100 | python-reference | 156.130 | 150.382–160.799 | 59.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 53.829 | 41.336–63.363 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 144.041 | 134.096–195.686 | 77.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 688.330 | 623.213–941.626 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.822 | 33.165–40.328 | 65.77 | equal | 20.35× | — | — |
| pipeline_owlrl | 1000 | python-reference | 932.535 | 904.409–1162.627 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 53.477 | 39.459–68.401 | 64.81 | equal | 17.44× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 160.068 | 154.489–217.784 | 78.80 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.029 | 2.938–3.046 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.184 | 19.043–19.918 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.067 | 2.013–2.254 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.532 | 22.317–22.813 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 2.438 | 2.298–2.537 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.363 | 3.348–3.598 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.228 | 5.127–5.403 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 46.548 | 46.295–46.817 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.274 | 3.054–3.871 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.571 | 6.502–7.541 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.899 | 3.843–4.028 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.676 | 59.784–83.105 | 47.58 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.044 | 6.897–8.740 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.253 | 14.042–14.848 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 160.604 | 157.094–245.693 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 240.468 | 231.171–333.253 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 9.924 | 9.649–10.110 | 60.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.343 | 20.613–27.270 | 59.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 25.308 | 24.523–30.738 | 63.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 315.440 | 296.590–404.278 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.570 | 11.454–13.721 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.412 | 36.230–48.380 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 388.370 | 386.445–431.836 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.185 | 16.965–17.708 | 63.30 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
