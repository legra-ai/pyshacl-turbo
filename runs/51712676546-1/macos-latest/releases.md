# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T03:21:17.672710+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9b338c6cc9aa24494b7bfeb3bd87ac36ca47206d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.977 | 6.089–9.738 | 60.33 | equal | 8.93× | — | — |
| pipeline_rdfs | 100 | python-reference | 62.295 | 59.715–64.036 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 21.792 | 20.562–27.118 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.524 | 9.165–10.811 | 60.66 | equal | 13.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 145.078 | 141.486–149.956 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 40.118 | 29.831–52.163 | 62.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 227.892 | 187.915–337.689 | 77.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 713.648 | 638.712–831.808 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.481 | 36.644–43.376 | 65.89 | equal | 18.55× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1131.764 | 1042.321–1435.102 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.217 | 44.215–50.325 | 64.75 | equal | 24.49× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 257.615 | 176.626–277.530 | 78.75 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.744 | 3.973–10.038 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.413 | 20.680–35.204 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.995 | 2.681–3.572 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.143 | 26.646–33.454 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 3.367 | 3.036–4.426 | 57.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.726 | 4.927–9.551 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 9.813 | 6.814–12.019 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.857 | 54.625–74.105 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.043 | 4.166–7.823 | 57.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.600 | 7.225–9.153 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.784 | 4.341–5.155 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 83.350 | 65.326–88.768 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.237 | 7.788–9.737 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.096 | 16.540–19.006 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 188.157 | 178.660–238.317 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 272.856 | 242.739–322.953 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 15.603 | 12.334–18.343 | 60.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.104 | 22.849–26.623 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.956 | 33.068–38.322 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 445.661 | 427.744–568.951 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.450 | 13.572–19.676 | 62.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 55.038 | 45.022–56.989 | 63.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 596.265 | 479.475–632.574 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.296 | 20.389–47.973 | 63.34 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.41, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
