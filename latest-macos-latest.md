# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T23:27:28.017638+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `234c4cd944acd4f59e04217dfc715bf1fbd5d82c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 4.884 | 4.615–5.787 | 62.97 | equal | 11.00× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.709 | 52.802–55.843 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.091 | 14.403–19.217 | 61.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.329 | 7.018–9.447 | 63.45 | equal | 17.90× | — | — |
| pipeline_owlrl | 100 | python-reference | 131.185 | 129.988–174.272 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.284 | 28.274–33.582 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 129.248 | 119.881–168.743 | 77.86 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 568.563 | 561.554–673.089 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.018 | 31.807–39.362 | 68.61 | equal | 17.22× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1023.943 | 899.290–1060.653 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 39.494 | 37.798–44.904 | 67.59 | equal | 25.93× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 168.942 | 163.143–226.432 | 78.94 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.014 | 2.970–3.357 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.289 | 19.125–21.201 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.124 | 2.060–2.224 | 59.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.410 | 22.060–22.687 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 2.992 | 2.751–3.220 | 59.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.441 | 3.380–3.705 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.337 | 5.266–7.597 | 57.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 47.064 | 46.573–49.766 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.209 | 3.132–3.782 | 59.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.791 | 6.573–8.247 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.943 | 3.877–4.637 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.341 | 64.883–75.058 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.151 | 6.936–9.766 | 61.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.415 | 14.053–16.661 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 170.743 | 156.874–203.503 | 49.12 | reference | — | — | — |
| literal-type | 512 | python-reference | 277.123 | 233.837–307.799 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 13.608 | 10.839–15.586 | 62.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 26.039 | 20.340–27.905 | 60.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.876 | 32.210–40.222 | 63.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 391.407 | 367.009–433.460 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.571 | 13.085–30.125 | 64.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.615 | 36.233–49.225 | 63.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 450.254 | 425.951–544.408 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.141 | 21.062–24.688 | 65.20 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.56, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
