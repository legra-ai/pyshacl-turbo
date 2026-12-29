# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T00:23:56.500443+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `457445c4efed04b415c8f94717f4a89507c2c03a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.277 | 6.159–6.373 | 84.16 | equal | 10.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.993 | 67.440–70.566 | 55.46 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.043 | 18.620–21.556 | 76.46 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.142 | 8.884–12.084 | 84.68 | equal | 17.68× | — | — |
| pipeline_owlrl | 100 | python-reference | 161.655 | 160.185–163.736 | 55.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.342 | 31.510–35.164 | 78.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 158.642 | 155.131–243.344 | 91.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 715.849 | 704.322–804.032 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.694 | 40.356–52.386 | 87.95 | equal | 17.17× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1133.575 | 1115.371–1218.877 | 62.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.093 | 48.254–49.947 | 88.77 | equal | 23.09× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 206.964 | 202.962–323.174 | 95.69 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.567 | 3.488–3.617 | 73.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.315 | 24.187–26.976 | 61.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.589 | 2.465–2.671 | 80.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.946 | 27.815–30.353 | 96.89 | reference | — | — | — |
| literal-type | 32 | candidate | 2.747 | 2.714–2.806 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.926 | 3.845–4.135 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.216 | 6.111–6.331 | 178.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.264 | 59.149–59.960 | 178.08 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.760 | 3.664–3.833 | 183.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.781 | 7.607–7.917 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.742 | 4.580–4.926 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.478 | 73.345–75.508 | 319.39 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.718 | 8.398–8.869 | 485.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.134 | 16.988–17.424 | 485.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.545 | 198.427–232.450 | 485.68 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.552 | 258.775–295.676 | 971.34 | reference | — | — | — |
| literal-type | 512 | candidate | 12.348 | 12.041–12.489 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.331 | 23.138–23.571 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.128 | 31.965–32.463 | 1573.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.215 | 376.473–458.123 | 1573.17 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.699 | 14.340–15.233 | 1573.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.770 | 43.125–45.292 | 2470.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 498.276 | 494.365–507.902 | 2470.63 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.710 | 21.370–22.114 | 2470.63 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.46, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
