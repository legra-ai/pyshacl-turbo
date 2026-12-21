# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T19:27:58.590714+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `af18b162cffd93500457826c1215dc073d552a02`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.168 | 7.313–11.218 | 59.52 | equal | 6.67× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.778 | 63.797–76.114 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 35.883 | 22.492–47.678 | 60.73 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.327 | 15.699–21.609 | 59.94 | equal | 11.27× | — | — |
| pipeline_owlrl | 100 | python-reference | 206.521 | 169.560–238.534 | 59.47 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 31.273 | 29.976–34.978 | 61.84 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 294.536 | 174.612–617.488 | 77.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 746.169 | 700.741–982.026 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.034 | 52.144–75.395 | 64.89 | equal | 13.32× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1139.746 | 1032.970–1338.070 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 91.770 | 83.728–103.380 | 64.56 | equal | 12.42× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 268.722 | 182.738–313.398 | 78.36 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 6.281 | 5.724–7.761 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 33.334 | 30.396–37.411 | 47.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 6.399 | 4.496–8.723 | 56.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 39.399 | 34.671–45.931 | 47.41 | reference | — | — | — |
| literal-type | 32 | candidate | 6.247 | 5.363–7.460 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 6.688 | 5.738–9.232 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.827 | 6.419–9.828 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 82.983 | 76.612–87.824 | 47.39 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.597 | 7.294–13.905 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 11.891 | 8.557–14.590 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.453 | 9.126–14.775 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 89.188 | 67.098–103.834 | 47.38 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.413 | 16.534–27.464 | 59.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.455 | 15.768–19.898 | 59.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.128 | 181.417–227.631 | 49.05 | reference | — | — | — |
| literal-type | 512 | python-reference | 289.204 | 249.105–329.296 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 23.579 | 21.481–27.004 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 30.142 | 27.583–48.450 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 36.708 | 31.174–42.720 | 62.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 455.021 | 360.026–754.986 | 51.28 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.287 | 30.020–41.455 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 55.365 | 44.855–70.253 | 63.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 701.567 | 521.248–827.985 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 49.708 | 45.441–60.104 | 63.31 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
