# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T15:51:32.820780+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `fd924c2f49544191be6c3f1ece2a4e79d1a75a4d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.995 | 7.707–8.372 | 83.55 | equal | 11.91× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.201 | 94.713–98.332 | 55.64 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.832 | 24.835–29.923 | 77.71 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.681 | 11.531–11.776 | 84.28 | equal | 18.99× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.882 | 220.983–223.491 | 55.89 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.018 | 40.212–43.842 | 80.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 205.921 | 202.960–291.359 | 93.00 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 995.786 | 987.620–1079.065 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.815 | 50.318–53.281 | 87.07 | equal | 19.22× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1505.121 | 1498.804–1611.482 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 62.392 | 61.448–62.950 | 88.08 | equal | 24.12× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 264.970 | 261.884–366.606 | 97.43 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.270 | 4.178–4.569 | 75.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 33.847 | 33.557–34.736 | 61.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.066 | 3.007–4.141 | 80.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.374 | 36.844–37.578 | 96.77 | reference | — | — | — |
| literal-type | 32 | candidate | 3.424 | 3.323–3.486 | 96.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.768 | 4.695–5.034 | 96.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.570 | 7.461–7.752 | 177.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.084 | 80.253–81.946 | 177.95 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.728 | 4.579–4.781 | 182.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.653 | 9.488–9.807 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.132 | 5.879–6.276 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.422 | 97.945–99.847 | 319.32 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.070 | 10.691–11.351 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.338 | 20.880–21.518 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.955 | 267.961–299.741 | 485.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 344.991 | 343.661–372.811 | 971.14 | reference | — | — | — |
| literal-type | 512 | candidate | 16.197 | 15.644–16.268 | 971.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.533 | 29.019–30.335 | 971.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.797 | 38.388–39.329 | 1572.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 512.085 | 508.075–598.745 | 1572.90 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.782 | 18.438–20.132 | 1572.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 54.925 | 54.119–55.917 | 2470.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 662.406 | 656.493–670.758 | 2470.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.796 | 28.170–29.288 | 2470.52 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.50, rdflib-turbo 0.2.64

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
