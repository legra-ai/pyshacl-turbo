# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T14:13:32.552467+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b777b30d4895750064dc135c80f81514e91cf23c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.320 | 8.234–9.334 | 80.95 | equal | 11.55× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.089 | 95.465–99.415 | 55.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.549 | 25.044–28.545 | 78.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.496 | 11.322–15.449 | 81.57 | equal | 19.50× | — | — |
| pipeline_owlrl | 100 | python-reference | 224.210 | 222.780–225.148 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.625 | 41.438–44.901 | 81.37 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 208.402 | 206.373–294.488 | 93.55 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1013.724 | 1003.568–1087.882 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.666 | 52.976–55.142 | 84.36 | equal | 18.54× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1532.492 | 1517.933–1634.064 | 61.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.486 | 63.326–65.343 | 85.54 | equal | 23.76× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 264.202 | 259.404–362.331 | 97.91 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.354 | 4.268–4.535 | 75.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.619 | 32.178–33.249 | 61.57 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.063 | 2.989–3.088 | 77.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.725 | 37.533–39.265 | 110.82 | reference | — | — | — |
| literal-type | 32 | candidate | 3.401 | 3.342–3.445 | 110.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.896 | 4.852–5.185 | 110.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.615 | 7.454–7.932 | 171.76 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.378 | 79.044–79.990 | 171.76 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.696 | 4.559–4.903 | 182.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.637 | 9.422–9.734 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.860 | 5.737–6.205 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.325 | 98.862–100.811 | 319.32 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.578 | 10.398–10.822 | 485.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.187 | 20.827–21.540 | 485.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 268.212 | 266.039–299.634 | 485.57 | reference | — | — | — |
| literal-type | 512 | python-reference | 348.171 | 345.015–384.528 | 953.62 | reference | — | — | — |
| literal-type | 512 | candidate | 15.294 | 14.902–15.423 | 953.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.871 | 28.808–29.520 | 953.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.616 | 37.859–39.080 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 509.345 | 507.922–585.128 | 1558.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 17.980 | 17.582–18.716 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.577 | 52.854–54.277 | 2470.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 673.964 | 670.697–676.687 | 2470.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.458 | 26.766–27.712 | 2470.57 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
