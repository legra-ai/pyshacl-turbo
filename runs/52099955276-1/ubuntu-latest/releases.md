# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T12:28:52.739901+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b777b30d4895750064dc135c80f81514e91cf23c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.429 | 6.234–6.609 | 80.85 | equal | 10.70× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.794 | 68.473–72.263 | 55.60 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.786 | 18.569–21.869 | 79.12 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.446 | 9.142–12.606 | 81.62 | equal | 17.20× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.515 | 162.374–164.226 | 55.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.261 | 31.367–34.559 | 82.11 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 157.375 | 154.418–267.338 | 94.43 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 712.457 | 706.667–845.159 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.178 | 42.950–45.372 | 84.37 | equal | 16.13× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1131.841 | 1114.401–1245.582 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.698 | 51.407–52.450 | 85.49 | equal | 21.89× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 206.713 | 200.860–330.369 | 98.49 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2282.757 | 2200.562–2448.938 | 254.21 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19425.572 | 19294.950–19549.025 | 126.41 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 489.941 | 477.969–522.049 | 124.19 | equal | 39.65× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11780.359 | 11597.491–11934.463 | 134.66 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 603.830 | 580.812–1152.877 | 125.83 | equal | 19.51× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3006.438 | 2937.957–3121.980 | 260.07 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.518 | 3.456–3.781 | 164.29 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.740 | 24.282–26.444 | 164.29 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.519 | 2.415–2.599 | 164.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.919 | 3.850–3.968 | 213.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.855 | 2.810–2.975 | 213.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.124 | 27.716–28.626 | 213.60 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.776 | 3.641–4.124 | 271.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.212 | 6.128–6.441 | 271.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.155 | 58.704–60.335 | 271.67 | reference | — | — | — |
| literal-type | 128 | python-reference | 74.405 | 73.117–74.700 | 404.54 | reference | — | — | — |
| literal-type | 128 | candidate | 4.809 | 4.593–4.840 | 404.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.690 | 7.581–8.355 | 404.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.487 | 17.236–17.665 | 570.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.359 | 198.568–239.466 | 570.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.646 | 8.322–8.917 | 570.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.164 | 22.970–23.516 | 1047.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 257.154 | 254.088–306.880 | 1047.62 | reference | — | — | — |
| literal-type | 512 | candidate | 12.396 | 12.130–12.571 | 1047.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 14.750 | 14.305–15.366 | 1656.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 378.254 | 376.222–475.175 | 1656.33 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.822 | 31.435–32.141 | 1656.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.459 | 42.942–44.425 | 2549.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 21.844 | 21.533–22.365 | 2549.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 497.973 | 487.986–502.518 | 2549.75 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
