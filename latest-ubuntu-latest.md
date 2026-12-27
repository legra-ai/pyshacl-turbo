# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T15:19:47.995469+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a8dc8801157140e801dea294ef85cf48adad4461`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.798 | 5.656–6.973 | 82.37 | equal | 12.38× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.756 | 67.704–77.676 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.087 | 18.890–22.713 | 77.29 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.379 | 8.302–9.979 | 83.14 | equal | 18.99× | — | — |
| pipeline_owlrl | 100 | python-reference | 159.094 | 158.041–188.030 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.138 | 31.304–35.166 | 80.40 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 161.185 | 159.746–245.279 | 92.18 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 693.348 | 690.259–873.430 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.770 | 36.867–42.502 | 85.91 | equal | 18.36× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1238.517 | 1094.000–1285.637 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.384 | 45.208–53.734 | 87.05 | equal | 26.70× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 222.133 | 210.840–308.988 | 97.05 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.371 | 3.289–3.398 | 74.40 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.434 | 26.127–26.706 | 61.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.347 | 2.300–2.575 | 79.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.676 | 26.440–27.362 | 96.86 | reference | — | — | — |
| literal-type | 32 | candidate | 2.548 | 2.509–2.577 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.773 | 3.726–3.828 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.850 | 5.833–6.071 | 178.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.450 | 56.602–58.588 | 178.05 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.396 | 3.342–3.454 | 182.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.540 | 7.211–12.112 | 319.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.226 | 4.090–4.317 | 319.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 72.058 | 70.565–81.606 | 319.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.665 | 7.455–7.762 | 485.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.193 | 15.918–18.903 | 485.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.665 | 191.000–227.522 | 485.56 | reference | — | — | — |
| literal-type | 512 | python-reference | 284.336 | 255.814–326.269 | 971.22 | reference | — | — | — |
| literal-type | 512 | candidate | 12.309 | 11.085–12.547 | 971.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.066 | 21.991–22.371 | 971.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.945 | 29.807–35.226 | 1573.01 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 364.317 | 361.115–454.480 | 1573.01 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.361 | 13.032–14.272 | 1573.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.217 | 42.999–44.902 | 2470.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 480.168 | 474.842–515.575 | 2470.53 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.076 | 19.543–22.518 | 2470.53 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
