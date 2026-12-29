# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T03:30:24.721883+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `bdaf93700d52842d5db68f0867ec566c7b923876`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.094 | 4.903–5.621 | 84.33 | equal | 10.17× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.829 | 50.823–54.607 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.224 | 15.623–19.589 | 77.37 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.944 | 7.295–10.894 | 84.77 | equal | 15.26× | — | — |
| pipeline_owlrl | 100 | python-reference | 121.200 | 119.347–125.170 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.280 | 25.215–29.489 | 80.57 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 119.495 | 115.904–235.520 | 92.42 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 539.321 | 526.304–652.433 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 35.011 | 32.803–35.955 | 87.91 | equal | 15.40× | — | — |
| pipeline_owlrl | 1000 | python-reference | 837.061 | 802.668–900.846 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.495 | 39.417–49.684 | 88.67 | equal | 20.67× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 171.285 | 168.396–276.095 | 96.90 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.971 | 2.898–3.034 | 75.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.378 | 18.170–18.533 | 61.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.990 | 1.946–2.023 | 80.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.079 | 20.743–21.298 | 96.90 | reference | — | — | — |
| literal-type | 32 | candidate | 2.167 | 2.117–2.410 | 96.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.358 | 3.274–3.490 | 96.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.649 | 5.376–6.117 | 178.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.794 | 43.184–43.944 | 178.09 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.918 | 2.831–3.097 | 182.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.033 | 6.884–7.299 | 319.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.748 | 3.673–3.918 | 319.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 55.438 | 55.037–56.413 | 319.28 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.329 | 7.056–7.595 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.207 | 15.132–15.540 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 152.926 | 149.155–187.342 | 485.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 199.018 | 197.063–243.576 | 971.23 | reference | — | — | — |
| literal-type | 512 | candidate | 9.874 | 9.630–10.176 | 971.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.834 | 20.022–21.294 | 971.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.306 | 26.945–27.620 | 1572.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 279.258 | 268.439–370.382 | 1572.93 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.551 | 10.980–12.568 | 1572.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.269 | 39.387–40.694 | 2470.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 385.922 | 383.610–404.606 | 2470.60 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.457 | 17.993–18.793 | 2470.60 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
