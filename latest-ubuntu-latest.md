# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T00:15:18.580731+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `7a517649fd352b917a4a723ddeaf974dbf6ac59c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.220 | 5.050–5.364 | 81.15 | equal | 9.90× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.691 | 51.089–53.456 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.330 | 14.046–16.759 | 79.01 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.494 | 7.256–7.538 | 82.41 | equal | 16.19× | — | — |
| pipeline_owlrl | 100 | python-reference | 121.294 | 119.603–123.284 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 26.409 | 24.664–27.765 | 82.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 121.590 | 118.805–208.922 | 94.13 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 530.306 | 517.898–629.284 | 60.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.628 | 35.807–40.240 | 84.61 | equal | 14.48× | — | — |
| pipeline_owlrl | 1000 | python-reference | 842.595 | 831.610–943.220 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 42.733 | 41.820–53.765 | 86.19 | equal | 19.72× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 168.680 | 165.127–271.627 | 98.55 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.987 | 2.925–3.151 | 76.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.189 | 18.021–18.251 | 61.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.006 | 1.923–2.126 | 78.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.960 | 20.810–21.955 | 110.50 | reference | — | — | — |
| literal-type | 32 | candidate | 2.213 | 2.168–2.275 | 110.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.334 | 3.272–3.359 | 110.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.415 | 5.292–5.553 | 171.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 44.565 | 44.257–45.678 | 171.51 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.976 | 2.881–3.089 | 182.76 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.814 | 6.721–6.976 | 319.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.774 | 3.620–3.787 | 319.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 55.181 | 54.843–56.145 | 319.26 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.010 | 6.814–7.265 | 485.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.941 | 14.806–15.345 | 485.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 148.050 | 146.995–182.742 | 485.48 | reference | — | — | — |
| literal-type | 512 | python-reference | 200.088 | 191.514–228.807 | 953.52 | reference | — | — | — |
| literal-type | 512 | candidate | 10.160 | 9.952–10.223 | 953.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.710 | 20.433–21.545 | 953.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.478 | 27.186–28.385 | 1558.49 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 282.922 | 280.437–383.288 | 1558.49 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.100 | 11.847–12.353 | 1558.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.478 | 38.315–39.340 | 2470.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 369.286 | 367.215–376.492 | 2470.50 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.868 | 17.400–18.249 | 2470.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.40, rdflib-turbo 0.2.30

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
