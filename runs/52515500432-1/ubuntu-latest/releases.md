# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T12:13:45.531083+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9929baa5540024d6b4c1340d53e2200cba682f87`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 4.773 | 4.743–5.108 | 83.67 | equal | 10.40× | — | — |
| pipeline_rdfs | 100 | python-reference | 49.661 | 48.836–52.809 | 55.59 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.624 | 14.144–17.269 | 77.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.940 | 7.615–11.071 | 84.23 | equal | 14.68× | — | — |
| pipeline_owlrl | 100 | python-reference | 116.557 | 115.808–118.476 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.817 | 24.354–29.613 | 80.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 117.088 | 115.738–220.010 | 92.46 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 509.046 | 499.479–645.354 | 60.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.019 | 31.828–33.847 | 87.07 | equal | 15.42× | — | — |
| pipeline_owlrl | 1000 | python-reference | 829.636 | 816.299–967.192 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.176 | 39.368–41.214 | 88.07 | equal | 20.65× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 166.783 | 163.202–287.488 | 96.92 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.937 | 2.850–3.000 | 74.87 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.176 | 17.019–21.474 | 61.79 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.915 | 1.853–2.076 | 79.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.359 | 19.899–21.748 | 97.04 | reference | — | — | — |
| literal-type | 32 | candidate | 2.217 | 2.159–2.339 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.234 | 3.181–3.432 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.332 | 5.154–5.500 | 178.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.723 | 41.555–42.643 | 178.21 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.091 | 2.934–3.216 | 183.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.779 | 6.654–6.925 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.940 | 3.696–4.085 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 53.095 | 51.918–54.024 | 319.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.911 | 6.706–7.232 | 485.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.447 | 14.291–14.642 | 485.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 141.782 | 139.695–179.734 | 485.77 | reference | — | — | — |
| literal-type | 512 | python-reference | 185.140 | 182.991–236.216 | 971.39 | reference | — | — | — |
| literal-type | 512 | candidate | 10.057 | 9.841–10.200 | 971.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.001 | 19.551–20.932 | 971.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.505 | 25.791–26.748 | 1573.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 273.969 | 264.572–349.008 | 1573.21 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.967 | 11.735–12.625 | 1573.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 37.340 | 37.167–38.820 | 2470.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 359.288 | 352.462–360.088 | 2470.80 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.302 | 17.166–17.615 | 2470.80 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
