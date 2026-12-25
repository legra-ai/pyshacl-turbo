# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T04:22:21.734248+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9b338c6cc9aa24494b7bfeb3bd87ac36ca47206d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.133 | 7.417–15.148 | 60.22 | equal | 9.65× | — | — |
| pipeline_rdfs | 100 | python-reference | 88.145 | 77.966–98.368 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 29.195 | 26.175–37.780 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.610 | 10.604–18.169 | 60.67 | equal | 17.85× | — | — |
| pipeline_owlrl | 100 | python-reference | 260.840 | 236.309–322.248 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.125 | 30.806–42.386 | 62.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 162.279 | 149.235–246.330 | 77.78 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 754.265 | 658.223–792.101 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.486 | 33.245–55.812 | 65.77 | equal | 18.63× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1218.030 | 1114.444–1343.672 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 47.960 | 41.475–57.123 | 64.62 | equal | 25.40× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 220.263 | 183.998–295.978 | 78.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.556 | 3.349–4.082 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.516 | 20.869–34.554 | 47.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.543 | 2.433–2.601 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.211 | 25.110–26.339 | 47.39 | reference | — | — | — |
| literal-type | 32 | candidate | 2.886 | 2.857–4.546 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.490 | 3.365–5.983 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.772 | 5.767–7.941 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.706 | 48.964–50.884 | 47.23 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.560 | 4.233–9.825 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.855 | 7.434–9.697 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.286 | 4.949–7.687 | 57.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 76.011 | 73.908–100.479 | 47.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.000 | 7.393–8.723 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.353 | 14.630–16.808 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.755 | 177.169–203.475 | 49.00 | reference | — | — | — |
| literal-type | 512 | python-reference | 253.241 | 224.182–282.485 | 49.28 | reference | — | — | — |
| literal-type | 512 | candidate | 14.562 | 11.451–21.628 | 60.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.347 | 26.595–47.623 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 40.421 | 34.587–45.862 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 430.298 | 411.363–530.280 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.575 | 14.186–18.860 | 62.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.485 | 39.259–54.823 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 482.876 | 431.870–528.803 | 51.84 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.703 | 19.533–36.044 | 63.33 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.41, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
