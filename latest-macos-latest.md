# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T17:30:10.033813+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7c9c24685fa3a3ab621cc2d39481626ee5b1539e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.965 | 5.245–7.825 | 60.83 | equal | 12.97× | — | — |
| pipeline_rdfs | 100 | python-reference | 77.389 | 58.933–88.722 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.598 | 14.966–23.257 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.525 | 7.489–9.014 | 61.30 | equal | 17.37× | — | — |
| pipeline_owlrl | 100 | python-reference | 148.107 | 146.050–189.504 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.010 | 29.011–34.713 | 62.31 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.295 | 138.461–242.827 | 77.77 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 688.048 | 664.179–722.839 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.895 | 34.018–47.419 | 66.42 | equal | 18.16× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1083.695 | 1027.837–1230.113 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 47.932 | 41.171–64.893 | 65.23 | equal | 22.61× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 203.420 | 191.011–264.651 | 78.89 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.843 | 3.778–3.994 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 30.073 | 25.166–34.063 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.684 | 2.548–2.834 | 57.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.928 | 27.004–29.308 | 47.39 | reference | — | — | — |
| literal-type | 32 | candidate | 2.882 | 2.739–5.023 | 57.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 6.020 | 4.195–9.842 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.715 | 6.449–10.952 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.477 | 51.034–59.062 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.029 | 3.882–4.570 | 58.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.226 | 7.603–8.910 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.045 | 4.774–5.205 | 58.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.979 | 67.418–70.620 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.308 | 8.023–10.189 | 60.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.066 | 17.141–24.605 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 186.712 | 176.917–212.460 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 246.382 | 238.566–283.004 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 11.554 | 11.335–13.455 | 60.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.070 | 22.416–25.957 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.018 | 27.363–42.751 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 347.773 | 317.062–446.015 | 51.45 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.315 | 11.491–12.958 | 63.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.038 | 34.080–55.985 | 63.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 429.032 | 412.928–437.425 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.555 | 17.131–21.956 | 63.81 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
