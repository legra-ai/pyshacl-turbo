# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2027-01-02T11:58:31.173468+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.448 | 6.276–6.657 | 89.30 | equal | 10.57× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.136 | 67.526–70.930 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.258 | 19.139–22.523 | 77.07 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.709 | 9.476–12.439 | 90.09 | equal | 16.95× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.553 | 162.339–168.543 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.939 | 31.836–36.532 | 79.82 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 157.942 | 155.127–246.879 | 92.19 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 712.820 | 700.235–836.446 | 60.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.689 | 41.054–43.323 | 92.79 | equal | 17.10× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1128.249 | 1116.990–1242.630 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.470 | 50.419–52.492 | 93.81 | equal | 21.92× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 209.820 | 205.402–319.739 | 96.45 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2363.144 | 2294.561–2509.992 | 252.36 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19277.604 | 19186.285–19382.914 | 126.35 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 491.173 | 482.195–501.363 | 132.48 | equal | 39.25× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11552.954 | 11519.774–11743.807 | 134.57 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 567.350 | 552.269–1024.498 | 133.88 | equal | 20.36× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3040.533 | 2968.744–3200.374 | 257.79 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.514 | 3.462–3.608 | 178.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.265 | 23.970–24.464 | 178.84 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.612 | 2.547–3.180 | 178.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.907 | 3.868–4.072 | 228.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.874 | 2.820–2.896 | 228.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.146 | 27.741–36.739 | 228.12 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.997 | 3.818–4.149 | 286.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.419 | 6.212–7.026 | 286.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.535 | 57.458–59.527 | 286.14 | reference | — | — | — |
| literal-type | 128 | python-reference | 73.763 | 72.758–75.252 | 419.07 | reference | — | — | — |
| literal-type | 128 | candidate | 5.120 | 4.908–5.663 | 419.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.935 | 7.783–8.453 | 419.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.444 | 17.263–17.540 | 588.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.228 | 199.006–241.291 | 588.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.135 | 8.840–9.443 | 588.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.589 | 23.320–24.097 | 1056.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 257.215 | 254.095–296.972 | 1056.79 | reference | — | — | — |
| literal-type | 512 | candidate | 13.118 | 12.700–13.405 | 1056.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.726 | 15.246–15.931 | 1656.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.543 | 374.007–476.201 | 1656.39 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.402 | 32.068–33.216 | 1656.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.823 | 43.498–44.986 | 2549.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 23.081 | 22.765–23.645 | 2549.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 504.308 | 498.894–507.359 | 2549.59 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
