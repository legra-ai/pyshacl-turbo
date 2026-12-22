# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T22:50:54.126623+00:00; platform: Linux-7.0.0-1021-aws-x86_64-with-glibc2.43.
Harness revision: `4847a8fb95c7f5e798893e407c7d764bb53dc069`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.420 | 6.044–6.934 | 81.44 | equal | 11.03× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.829 | 69.761–73.788 | 55.60 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.952 | 19.080–23.133 | 77.76 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.161 | 8.699–11.817 | 82.65 | equal | 17.74× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.487 | 160.417–164.235 | 55.94 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.160 | 32.602–36.028 | 80.47 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 164.916 | 158.921–220.803 | 92.82 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 721.154 | 717.398–781.788 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.967 | 40.229–41.650 | 84.88 | equal | 17.60× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1134.754 | 1125.119–1200.089 | 62.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.814 | 48.227–49.301 | 86.51 | equal | 23.25× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 219.210 | 214.066–287.959 | 96.98 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.483 | 3.407–3.555 | 75.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.494 | 24.192–24.912 | 61.54 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.337 | 2.308–2.397 | 78.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.924 | 28.834–29.055 | 110.66 | reference | — | — | — |
| literal-type | 32 | candidate | 2.579 | 2.499–2.915 | 110.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.868 | 3.783–4.046 | 110.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.114 | 6.022–6.289 | 171.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.420 | 58.829–60.771 | 171.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.530 | 3.414–3.655 | 182.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.682 | 7.539–7.773 | 319.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.460 | 4.400–4.608 | 319.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.767 | 73.098–75.109 | 319.29 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.938 | 7.683–8.142 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.605 | 16.358–17.028 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 196.113 | 193.433–225.845 | 485.55 | reference | — | — | — |
| literal-type | 512 | python-reference | 254.136 | 252.709–282.405 | 953.68 | reference | — | — | — |
| literal-type | 512 | candidate | 11.158 | 10.982–11.616 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.880 | 22.751–23.356 | 953.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.432 | 31.251–31.912 | 1558.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.143 | 367.682–433.903 | 1558.51 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.403 | 13.243–13.877 | 1558.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.466 | 44.193–45.241 | 2470.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 492.599 | 489.483–501.544 | 2470.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.121 | 19.735–20.431 | 2470.52 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
