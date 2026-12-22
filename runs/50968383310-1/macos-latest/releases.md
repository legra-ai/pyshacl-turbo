# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T05:15:53.132944+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `cacd459c9e952c92ce0248d40fc2ab4fa9704442`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.002 | 5.746–8.966 | 59.61 | equal | 10.18× | — | — |
| pipeline_rdfs | 100 | python-reference | 61.120 | 58.675–63.759 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 29.079 | 24.190–43.595 | 60.66 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.419 | 16.947–20.866 | 60.25 | equal | 8.00× | — | — |
| pipeline_owlrl | 100 | python-reference | 147.353 | 144.460–148.326 | 59.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 32.283 | 27.582–34.125 | 61.98 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 146.927 | 139.193–206.309 | 77.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 683.945 | 605.340–731.718 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 47.103 | 40.496–57.128 | 65.28 | equal | 14.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1109.972 | 986.959–1288.747 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 86.003 | 84.308–94.300 | 64.72 | equal | 12.91× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 184.288 | 174.032–250.701 | 78.08 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.794 | 4.538–4.888 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.275 | 21.379–24.701 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.465 | 3.348–3.722 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.143 | 25.807–43.700 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 4.342 | 4.042–4.575 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 6.549 | 5.384–9.491 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 8.026 | 7.069–9.589 | 56.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.802 | 53.127–65.525 | 47.48 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.246 | 5.514–7.969 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 9.827 | 8.790–9.995 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.100 | 8.396–11.195 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 69.279 | 62.970–78.985 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.344 | 15.199–17.120 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 14.875 | 14.621–15.744 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 195.233 | 166.164–280.619 | 49.11 | reference | — | — | — |
| literal-type | 512 | python-reference | 206.078 | 202.294–228.483 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 18.713 | 18.554–19.258 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 21.769 | 19.531–24.362 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 26.070 | 25.372–31.013 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.225 | 309.164–423.286 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 24.847 | 24.612–27.099 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 41.261 | 38.209–53.244 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 521.463 | 458.476–594.110 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.635 | 40.252–49.346 | 63.48 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
