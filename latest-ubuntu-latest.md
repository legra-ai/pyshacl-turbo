# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T15:04:46.643428+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `875f7b85b06171c6d63db7c32254f5d4549ba1b6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.616 | 6.436–6.736 | 82.48 | equal | 10.35× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.508 | 68.118–71.083 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.341 | 19.577–23.518 | 78.29 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.481 | 9.342–9.521 | 83.29 | equal | 18.02× | — | — |
| pipeline_owlrl | 100 | python-reference | 170.841 | 170.653–172.383 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.099 | 32.323–36.635 | 81.05 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 168.745 | 160.046–284.138 | 93.24 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 745.776 | 732.605–865.505 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.990 | 40.661–42.612 | 86.03 | equal | 17.76× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1159.795 | 1129.894–1301.459 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.726 | 49.591–51.723 | 87.21 | equal | 22.86× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 216.228 | 212.669–351.378 | 97.59 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.704 | 3.569–3.868 | 75.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.438 | 24.139–25.284 | 61.63 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.664 | 2.567–2.747 | 79.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.112 | 27.783–28.653 | 97.00 | reference | — | — | — |
| literal-type | 32 | candidate | 2.751 | 2.694–2.808 | 97.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.067 | 4.032–4.275 | 106.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.399 | 6.284–6.510 | 171.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.084 | 59.812–77.366 | 171.84 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.959 | 3.857–4.035 | 183.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.052 | 7.718–8.285 | 319.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.879 | 4.702–4.911 | 319.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.885 | 73.697–75.588 | 319.49 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.725 | 8.542–9.097 | 485.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.380 | 17.135–17.896 | 485.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 206.032 | 202.339–252.968 | 485.65 | reference | — | — | — |
| literal-type | 512 | python-reference | 269.472 | 267.186–319.241 | 971.36 | reference | — | — | — |
| literal-type | 512 | candidate | 12.753 | 12.354–13.668 | 971.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.551 | 23.336–24.035 | 971.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.191 | 31.373–33.194 | 1573.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 387.031 | 385.012–490.830 | 1573.17 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.911 | 14.602–15.360 | 1573.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.988 | 43.646–45.582 | 2470.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 510.998 | 507.568–513.777 | 2470.67 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.518 | 22.249–23.034 | 2470.67 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.44, rdflib-turbo 0.2.51

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
