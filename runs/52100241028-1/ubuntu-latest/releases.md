# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T14:05:43.357995+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a8dc8801157140e801dea294ef85cf48adad4461`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.753 | 5.523–5.975 | 82.35 | equal | 11.64× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.944 | 66.586–70.108 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.063 | 18.506–22.372 | 77.88 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.135 | 7.917–8.425 | 83.09 | equal | 19.11× | — | — |
| pipeline_owlrl | 100 | python-reference | 155.468 | 154.001–157.269 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.634 | 31.043–34.731 | 80.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 161.354 | 159.631–245.478 | 93.18 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 682.899 | 678.604–798.196 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.534 | 37.649–39.653 | 85.86 | equal | 17.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1151.177 | 1088.735–1265.115 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.440 | 44.976–46.118 | 86.96 | equal | 25.33× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 215.828 | 211.568–303.842 | 97.39 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.272 | 3.236–3.302 | 75.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.708 | 22.616–23.400 | 61.76 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.269 | 2.255–2.364 | 79.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.270 | 25.680–26.501 | 97.01 | reference | — | — | — |
| literal-type | 32 | candidate | 2.489 | 2.384–2.523 | 97.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.665 | 3.645–3.755 | 97.01 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.780 | 5.704–5.799 | 178.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.300 | 55.990–57.836 | 178.18 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.346 | 3.266–3.383 | 183.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.214 | 7.190–7.294 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.201 | 4.190–4.229 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.146 | 69.246–71.999 | 319.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.622 | 8.541–9.208 | 485.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.388 | 15.815–18.640 | 485.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 188.879 | 186.270–222.349 | 485.64 | reference | — | — | — |
| literal-type | 512 | python-reference | 243.546 | 242.916–280.656 | 971.62 | reference | — | — | — |
| literal-type | 512 | candidate | 10.708 | 10.564–11.106 | 971.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.741 | 21.501–22.307 | 971.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.343 | 29.351–31.131 | 1573.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 400.603 | 358.879–483.778 | 1573.25 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.041 | 12.622–13.195 | 1573.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.826 | 42.012–49.333 | 2470.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 470.612 | 466.486–478.677 | 2470.75 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.321 | 19.047–19.860 | 2470.75 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
