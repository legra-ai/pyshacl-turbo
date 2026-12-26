# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T10:14:56.190911+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `d99eb29f35453dc0bcdb50cac6fff16c99e3224c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.308 | 5.097–5.427 | 80.91 | equal | 10.03× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.246 | 52.700–54.752 | 55.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.665 | 14.520–16.632 | 76.77 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.535 | 7.347–7.748 | 81.61 | equal | 16.59× | — | — |
| pipeline_owlrl | 100 | python-reference | 125.032 | 124.682–126.748 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.344 | 25.571–28.315 | 79.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 121.850 | 121.371–202.942 | 92.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 541.350 | 537.102–629.574 | 61.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.008 | 36.136–38.669 | 84.41 | equal | 14.63× | — | — |
| pipeline_owlrl | 1000 | python-reference | 881.028 | 854.023–983.716 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 44.073 | 43.486–45.817 | 85.32 | equal | 19.99× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 181.728 | 177.943–306.249 | 96.21 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.084 | 2.942–3.220 | 74.37 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.344 | 18.763–30.358 | 61.31 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.002 | 1.981–2.107 | 77.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.043 | 21.931–22.312 | 110.56 | reference | — | — | — |
| literal-type | 32 | candidate | 2.282 | 2.254–2.433 | 110.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.393 | 3.354–3.549 | 110.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.721 | 5.488–5.796 | 171.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 44.825 | 44.362–46.135 | 171.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.948 | 2.868–3.041 | 182.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.857 | 6.758–6.898 | 319.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.837 | 3.669–3.931 | 319.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 56.827 | 56.146–57.375 | 319.27 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.140 | 6.992–7.362 | 485.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.362 | 15.315–15.882 | 485.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 154.871 | 149.164–209.493 | 485.45 | reference | — | — | — |
| literal-type | 512 | python-reference | 195.849 | 192.280–233.398 | 953.46 | reference | — | — | — |
| literal-type | 512 | candidate | 10.226 | 9.974–10.406 | 953.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.102 | 20.773–21.760 | 953.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.671 | 26.109–31.077 | 1558.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 299.830 | 281.765–419.130 | 1558.27 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.586 | 12.292–15.292 | 1558.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.136 | 36.927–39.174 | 2470.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 375.810 | 367.178–384.177 | 2470.49 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.316 | 16.822–18.128 | 2470.49 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
