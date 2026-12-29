# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T22:50:55.221520+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `67cb22057d18130e551192add19258c3afa6b15e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.070 | 7.866–8.524 | 83.86 | equal | 11.94× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.338 | 95.155–98.662 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.482 | 24.639–29.108 | 79.49 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.399 | 11.250–11.503 | 84.36 | equal | 19.40× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.156 | 217.368–224.832 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.300 | 40.672–45.887 | 82.49 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 206.964 | 203.669–289.560 | 94.83 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1000.170 | 994.654–1086.934 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.486 | 49.843–52.660 | 87.23 | equal | 19.81× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1508.578 | 1504.490–1616.637 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 62.665 | 61.426–64.517 | 88.02 | equal | 24.07× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 271.058 | 262.949–364.831 | 99.19 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.370 | 4.284–4.537 | 77.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.682 | 32.389–33.516 | 61.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.080 | 3.018–3.242 | 79.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.586 | 37.024–37.803 | 97.04 | reference | — | — | — |
| literal-type | 32 | candidate | 3.489 | 3.426–3.627 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.929 | 4.889–5.181 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.619 | 7.553–7.783 | 178.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.610 | 79.183–80.162 | 178.18 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.802 | 4.665–4.949 | 183.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.958 | 9.506–10.039 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.131 | 5.845–6.245 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.460 | 98.514–99.661 | 319.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.048 | 10.649–11.438 | 485.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.444 | 21.112–21.893 | 485.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 268.822 | 266.981–297.968 | 485.62 | reference | — | — | — |
| literal-type | 512 | python-reference | 344.432 | 341.775–377.209 | 971.30 | reference | — | — | — |
| literal-type | 512 | candidate | 15.911 | 15.507–16.280 | 971.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.935 | 28.484–29.362 | 971.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.758 | 38.591–39.150 | 1573.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 515.302 | 509.389–589.023 | 1573.09 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.713 | 18.237–19.042 | 1573.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 54.593 | 54.101–55.260 | 2470.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 669.958 | 658.359–677.762 | 2470.82 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.141 | 28.094–28.834 | 2470.82 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.53, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
