# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T08:55:55.353276+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.562 | 8.351–8.747 | 81.03 | equal | 11.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.271 | 94.310–98.099 | 55.62 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.427 | 24.820–28.357 | 79.52 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.436 | 11.170–11.571 | 82.64 | equal | 19.22× | — | — |
| pipeline_owlrl | 100 | python-reference | 219.799 | 218.286–220.595 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.708 | 41.022–45.636 | 82.48 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 219.584 | 211.055–332.566 | 94.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1016.140 | 1013.363–1124.205 | 60.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 55.309 | 53.933–56.241 | 84.48 | equal | 18.37× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1538.829 | 1533.166–1653.590 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 65.044 | 64.562–66.363 | 86.52 | equal | 23.66× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 268.920 | 261.333–374.054 | 99.02 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.292 | 4.169–4.722 | 77.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 33.408 | 33.164–33.642 | 61.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.268 | 3.182–4.526 | 78.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.193 | 36.607–38.527 | 110.77 | reference | — | — | — |
| literal-type | 32 | candidate | 3.420 | 3.327–3.676 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.816 | 4.776–4.897 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.673 | 7.574–7.884 | 171.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.067 | 79.545–81.418 | 171.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.663 | 4.586–4.831 | 183.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.716 | 9.527–9.929 | 319.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.039 | 5.867–6.123 | 319.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.577 | 99.038–101.044 | 319.38 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.674 | 10.212–10.984 | 485.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 20.963 | 20.816–21.154 | 485.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 266.831 | 264.838–299.424 | 485.63 | reference | — | — | — |
| literal-type | 512 | python-reference | 344.199 | 340.199–378.496 | 953.68 | reference | — | — | — |
| literal-type | 512 | candidate | 15.326 | 14.993–15.502 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.930 | 28.456–29.119 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.544 | 38.355–39.252 | 1558.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 512.623 | 511.132–598.973 | 1558.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.007 | 17.823–18.465 | 1558.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 54.459 | 53.224–55.854 | 2470.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 672.380 | 668.052–678.649 | 2470.50 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.658 | 27.044–28.224 | 2470.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
