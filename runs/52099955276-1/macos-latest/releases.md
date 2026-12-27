# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T12:41:48.238871+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b777b30d4895750064dc135c80f81514e91cf23c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.523 | 6.224–12.890 | 60.45 | equal | 11.38× | — | — |
| pipeline_rdfs | 100 | python-reference | 108.385 | 80.444–176.566 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.871 | 17.099–38.858 | 61.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.301 | 8.868–11.975 | 60.62 | equal | 17.64× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.038 | 158.298–178.923 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 39.384 | 37.431–46.175 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 173.344 | 157.501–260.024 | 77.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 744.881 | 660.415–1172.323 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.368 | 42.098–45.744 | 65.95 | equal | 17.18× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1673.757 | 1564.493–2102.499 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 76.510 | 67.655–116.737 | 64.56 | equal | 21.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 285.807 | 230.945–416.949 | 78.89 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 3043.468 | 2843.075–3537.005 | 264.70 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 25636.662 | 19990.502–45895.474 | 140.55 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 437.785 | 379.835–682.894 | 130.33 | equal | 58.56× | — | — |
| pipeline_owlrl | 10000 | python-reference | 12820.014 | 11461.759–15752.949 | 149.67 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 590.834 | 527.589–1137.537 | 114.80 | equal | 21.70× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2820.776 | 2402.829–3225.747 | 267.19 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.856 | 3.661–6.542 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.059 | 20.625–21.993 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.494 | 2.444–3.839 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.657 | 4.770–9.274 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.390 | 3.812–5.236 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.949 | 23.895–30.071 | 47.36 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.672 | 3.475–4.071 | 57.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.060 | 6.054–8.075 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.781 | 50.913–54.594 | 47.72 | reference | — | — | — |
| literal-type | 128 | python-reference | 84.140 | 72.373–136.650 | 47.44 | reference | — | — | — |
| literal-type | 128 | candidate | 5.055 | 4.868–6.657 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.306 | 7.460–8.562 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.719 | 16.253–24.396 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.046 | 182.839–254.421 | 49.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.394 | 7.863–10.978 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.665 | 19.958–24.791 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 255.692 | 250.956–318.665 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 12.964 | 10.674–13.574 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.246 | 12.447–19.713 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 372.571 | 356.993–428.782 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.221 | 30.851–50.098 | 62.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.501 | 38.964–59.045 | 63.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 19.935 | 19.228–23.890 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 478.689 | 429.513–642.036 | 52.11 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
