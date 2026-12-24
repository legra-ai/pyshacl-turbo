# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T07:40:40.075072+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `34bb90fb3f1caf16d44d32e00e498c1d147f924c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.976 | 6.906–7.143 | 80.36 | equal | 11.28× | — | — |
| pipeline_rdfs | 100 | python-reference | 78.706 | 77.728–83.030 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.112 | 21.549–25.880 | 77.91 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.271 | 9.766–13.760 | 81.15 | equal | 17.58× | — | — |
| pipeline_owlrl | 100 | python-reference | 180.532 | 179.526–183.006 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 38.515 | 35.138–39.996 | 81.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 185.251 | 183.397–276.069 | 93.33 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 804.082 | 798.149–887.907 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 46.664 | 45.567–48.113 | 83.87 | equal | 17.23× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1259.093 | 1248.747–1371.238 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 55.265 | 53.680–55.888 | 85.04 | equal | 22.78× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 245.861 | 241.646–340.887 | 97.76 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.768 | 3.731–3.964 | 75.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.518 | 26.148–26.912 | 61.65 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.672 | 2.594–2.856 | 77.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.588 | 30.431–30.938 | 110.77 | reference | — | — | — |
| literal-type | 32 | candidate | 2.906 | 2.829–3.062 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.285 | 4.169–4.507 | 110.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.703 | 6.671–6.814 | 171.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.624 | 64.044–66.234 | 171.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.858 | 3.802–3.922 | 183.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.402 | 8.286–8.433 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.870 | 4.809–4.929 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 80.703 | 79.631–81.636 | 319.39 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.733 | 8.491–8.958 | 485.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.343 | 18.277–18.738 | 485.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 216.812 | 214.013–253.277 | 485.53 | reference | — | — | — |
| literal-type | 512 | python-reference | 283.955 | 278.147–320.142 | 953.77 | reference | — | — | — |
| literal-type | 512 | candidate | 12.286 | 11.742–12.562 | 953.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.441 | 25.092–25.758 | 953.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.019 | 34.394–35.549 | 1558.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 431.518 | 427.267–509.794 | 1558.51 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.909 | 14.831–15.435 | 1558.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 49.355 | 48.492–50.055 | 2470.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 548.694 | 543.776–558.039 | 2470.50 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.455 | 22.031–23.103 | 2470.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
