# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T21:59:20.803796+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b577f2ab82f931695a0b2c43c589f894ea166c54`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.318 | 6.011–13.797 | 60.08 | equal | 10.09× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.743 | 60.344–66.311 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.919 | 17.065–20.974 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.823 | 8.663–11.483 | 60.56 | equal | 17.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 153.810 | 150.988–158.210 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.743 | 30.125–42.678 | 62.47 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 309.049 | 170.379–378.520 | 77.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 663.938 | 634.391–763.529 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.603 | 38.033–80.071 | 65.50 | equal | 17.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1066.770 | 1027.559–1336.952 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 60.810 | 49.880–74.278 | 64.53 | equal | 17.54× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 193.012 | 189.091–269.378 | 78.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.893 | 3.701–4.290 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.062 | 20.787–21.722 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.750 | 2.635–7.513 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.305 | 24.560–38.049 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 2.901 | 2.722–3.554 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.145 | 4.022–4.337 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.173 | 6.097–6.440 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.170 | 52.626–57.397 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.826 | 3.724–4.015 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.232 | 7.879–14.571 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.625 | 4.483–4.747 | 57.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.964 | 65.044–80.535 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.259 | 8.038–9.232 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.088 | 15.893–17.206 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 209.588 | 199.350–275.343 | 49.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 252.312 | 230.987–277.517 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 11.124 | 10.939–11.367 | 60.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.796 | 21.426–22.134 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.498 | 28.618–37.345 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 353.334 | 337.295–423.534 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.518 | 13.190–28.009 | 62.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 39.916 | 39.308–41.375 | 63.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 454.692 | 435.511–468.797 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.176 | 19.315–28.679 | 63.28 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.39, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
