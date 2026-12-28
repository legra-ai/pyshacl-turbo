# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T18:20:13.216188+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7c9c24685fa3a3ab621cc2d39481626ee5b1539e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.017 | 5.401–10.934 | 60.83 | equal | 14.02× | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 29.148 | 24.290–37.147 | 61.39 | different | — | — | — |
| pipeline_rdfs | 100 | python-reference | 98.371 | 77.048–119.619 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | latest-published | 10.032 | 5.879–12.262 | 61.16 | equal | 9.81× | — | — |
| pipeline_owlrl | 100 | candidate | 9.552 | 8.619–11.323 | 61.22 | equal | 16.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 157.776 | 134.744–194.867 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | latest-published | 7.451 | 7.189–7.633 | 61.69 | equal | 21.17× | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.953 | 29.608–32.289 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 624.302 | 581.460–810.699 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 138.787 | 122.164–207.948 | 78.09 | different | — | — | — |
| pipeline_rdfs | 1000 | latest-published | 31.637 | 31.013–32.135 | 66.86 | equal | 19.73× | — | — |
| pipeline_rdfs | 1000 | candidate | 31.733 | 31.191–47.038 | 66.34 | equal | 19.67× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1116.649 | 933.086–1376.370 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | latest-published | 50.208 | 42.814–54.537 | 65.83 | equal | 22.24× | — | — |
| pipeline_owlrl | 1000 | candidate | 52.500 | 51.245–59.824 | 65.30 | equal | 21.27× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 232.995 | 215.789–363.406 | 78.95 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2524.051 | 1962.797–3038.590 | 264.05 | different | — | — | — |
| pipeline_rdfs | 10000 | latest-published | 551.475 | 471.505–622.893 | 130.81 | equal | 44.06× | — | — |
| pipeline_rdfs | 10000 | candidate | 414.833 | 370.384–739.607 | 130.92 | equal | 58.57× | — | — |
| pipeline_rdfs | 10000 | python-reference | 24296.681 | 21130.164–34417.904 | 140.50 | reference | — | — | — |
| pipeline_owlrl | 10000 | python-reference | 11896.250 | 10610.226–15793.104 | 149.53 | reference | — | — | — |
| pipeline_owlrl | 10000 | latest-published | 517.455 | 474.288–864.333 | 115.88 | equal | 22.99× | — | — |
| pipeline_owlrl | 10000 | candidate | 502.290 | 451.382–940.313 | 115.09 | equal | 23.68× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2780.597 | 2448.458–3110.669 | 267.59 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.590 | 3.461–8.750 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.698 | 21.040–28.971 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | latest-published | 3.282 | 2.634–3.777 | 58.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | candidate | 3.959 | 3.007–6.744 | 57.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | latest-published | 2.726 | 2.661–2.826 | 58.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.965 | 2.769–5.012 | 57.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.900 | 3.856–4.334 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.073 | 25.775–32.301 | 47.44 | reference | — | — | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.377 | 6.266–11.760 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | candidate | 3.886 | 3.851–8.589 | 57.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | latest-published | 6.990 | 3.732–9.699 | 58.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.632 | 52.774–59.465 | 47.58 | reference | — | — | — |
| literal-type | 128 | python-reference | 71.494 | 67.227–77.222 | 47.56 | reference | — | — | — |
| literal-type | 128 | candidate | 10.412 | 4.622–10.706 | 58.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.857 | 7.304–9.570 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | latest-published | 11.085 | 4.619–12.540 | 58.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 198.517 | 191.344–245.025 | 49.16 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.993 | 7.851–14.153 | 60.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.553 | 16.505–30.426 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | latest-published | 12.738 | 7.789–14.109 | 61.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | latest-published | 11.457 | 10.726–17.726 | 61.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | candidate | 17.135 | 11.019–17.450 | 60.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 266.574 | 253.198–300.907 | 49.47 | reference | — | — | — |
| literal-type | 512 | turbo-stable-0-2-17 | 32.184 | 25.286–43.984 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 421.865 | 379.243–532.717 | 51.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.150 | 13.536–21.601 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.084 | 28.216–72.141 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | latest-published | 19.307 | 19.090–28.001 | 64.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 509.853 | 494.797–591.583 | 51.94 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.715 | 18.189–31.095 | 63.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 52.421 | 39.930–74.367 | 63.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | latest-published | 24.442 | 19.983–28.831 | 64.56 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- latest-published: owlrl-turbo 0.2.11, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.54
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
