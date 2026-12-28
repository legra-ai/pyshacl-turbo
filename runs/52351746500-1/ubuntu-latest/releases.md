# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T18:12:58.319920+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `7c9c24685fa3a3ab621cc2d39481626ee5b1539e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.095 | 7.876–8.431 | 82.52 | equal | 11.78× | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.190 | 25.067–29.117 | 76.75 | different | — | — | — |
| pipeline_rdfs | 100 | python-reference | 95.341 | 94.476–98.807 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | latest-published | 7.840 | 7.678–7.974 | 80.75 | equal | 12.16× | — | — |
| pipeline_owlrl | 100 | candidate | 11.642 | 11.345–12.022 | 83.35 | equal | 19.28× | — | — |
| pipeline_owlrl | 100 | python-reference | 224.441 | 223.006–225.661 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | latest-published | 11.383 | 11.116–11.468 | 82.28 | equal | 19.72× | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.634 | 40.504–44.952 | 80.05 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1029.595 | 1016.672–1131.182 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 210.874 | 207.346–303.460 | 92.12 | different | — | — | — |
| pipeline_rdfs | 1000 | latest-published | 51.811 | 49.975–52.422 | 84.33 | equal | 19.87× | — | — |
| pipeline_rdfs | 1000 | candidate | 51.400 | 49.224–52.523 | 86.07 | equal | 20.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1567.309 | 1555.890–1665.687 | 62.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | latest-published | 61.630 | 60.289–62.623 | 86.24 | equal | 25.43× | — | — |
| pipeline_owlrl | 1000 | candidate | 62.084 | 60.888–63.807 | 87.04 | equal | 25.25× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 275.539 | 266.634–388.032 | 96.64 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2784.237 | 2719.201–2931.799 | 247.95 | different | — | — | — |
| pipeline_rdfs | 10000 | latest-published | 571.731 | 547.053–961.555 | 124.41 | equal | 48.55× | — | — |
| pipeline_rdfs | 10000 | candidate | 546.862 | 530.938–568.879 | 125.70 | equal | 50.76× | — | — |
| pipeline_rdfs | 10000 | python-reference | 27759.109 | 27615.610–27913.242 | 126.33 | reference | — | — | — |
| pipeline_owlrl | 10000 | python-reference | 15620.346 | 15497.900–15866.259 | 136.71 | reference | — | — | — |
| pipeline_owlrl | 10000 | latest-published | 644.480 | 633.846–1064.548 | 136.71 | equal | 24.24× | — | — |
| pipeline_owlrl | 10000 | candidate | 655.743 | 644.235–1072.653 | 136.71 | equal | 23.82× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3572.412 | 3473.822–3667.097 | 258.07 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.465 | 4.295–4.680 | 221.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.530 | 32.321–32.941 | 221.52 | reference | — | — | — |
| literal-reflexivity | 32 | latest-published | 3.117 | 3.036–3.199 | 221.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | candidate | 3.148 | 3.059–3.265 | 221.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | latest-published | 3.453 | 3.379–3.483 | 287.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.525 | 3.474–3.636 | 287.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.006 | 4.871–5.335 | 287.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.236 | 38.024–38.841 | 287.32 | reference | — | — | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.910 | 7.761–8.077 | 364.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | candidate | 4.821 | 4.639–4.917 | 364.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | latest-published | 4.836 | 4.716–4.930 | 364.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.964 | 79.211–80.739 | 364.64 | reference | — | — | — |
| literal-type | 128 | python-reference | 99.904 | 99.258–100.753 | 541.85 | reference | — | — | — |
| literal-type | 128 | candidate | 5.993 | 5.780–6.116 | 541.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.699 | 9.460–9.955 | 541.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | latest-published | 6.091 | 5.775–6.340 | 541.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 272.719 | 269.637–305.056 | 763.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.706 | 10.407–10.908 | 763.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.452 | 21.179–22.693 | 763.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | latest-published | 10.850 | 10.564–11.159 | 763.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | latest-published | 15.526 | 15.174–15.734 | 1389.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | candidate | 15.697 | 15.259–15.955 | 1389.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 350.976 | 347.103–386.891 | 1389.64 | reference | — | — | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.837 | 28.517–29.415 | 1389.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 517.773 | 511.184–597.355 | 2188.86 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.295 | 18.011–18.884 | 2188.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.521 | 38.203–39.183 | 2188.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | latest-published | 18.124 | 17.735–18.673 | 2188.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 665.722 | 664.047–681.317 | 3395.55 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.796 | 27.357–28.071 | 3395.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.375 | 52.824–54.102 | 3395.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | latest-published | 27.635 | 26.702–27.985 | 3395.55 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- latest-published: owlrl-turbo 0.2.11, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.54
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
