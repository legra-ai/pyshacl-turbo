# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T15:56:05.107357+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `fd924c2f49544191be6c3f1ece2a4e79d1a75a4d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.433 | 5.936–10.775 | 61.72 | equal | 8.58× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.348 | 65.279–78.929 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 23.595 | 19.559–31.749 | 61.47 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.387 | 10.322–14.650 | 62.06 | equal | 14.38× | — | — |
| pipeline_owlrl | 100 | python-reference | 192.479 | 175.678–273.456 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 39.138 | 33.683–42.175 | 62.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 231.160 | 189.038–303.737 | 77.91 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 945.041 | 735.106–1222.394 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.082 | 35.507–57.087 | 67.22 | equal | 26.19× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1119.544 | 1104.386–2139.833 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.533 | 45.331–62.632 | 66.19 | equal | 23.07× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 229.516 | 192.493–344.398 | 78.83 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.157 | 3.806–5.830 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.913 | 23.846–45.175 | 47.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.175 | 2.579–3.681 | 58.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.722 | 27.948–39.701 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 3.803 | 3.402–4.547 | 58.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.601 | 4.401–6.205 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.570 | 6.475–10.163 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.895 | 55.989–86.325 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.598 | 4.417–4.913 | 58.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.278 | 7.447–13.267 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.225 | 4.925–7.368 | 58.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 100.617 | 87.053–141.684 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.054 | 8.681–13.164 | 61.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 32.960 | 22.824–36.562 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 229.951 | 200.278–295.448 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 276.481 | 246.201–295.661 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 15.169 | 13.045–18.130 | 61.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 27.366 | 23.473–29.971 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 36.878 | 30.794–44.934 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 447.134 | 400.842–564.359 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.213 | 13.835–15.083 | 64.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 49.579 | 42.850–64.124 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 661.378 | 551.126–696.250 | 51.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 32.511 | 24.150–37.112 | 64.80 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.50, rdflib-turbo 0.2.64

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
