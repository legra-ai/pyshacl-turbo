# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T04:44:10.195464+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `26c3f86f70edfcbb750057cee24fe1dda2dcf9fa`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.105 | 6.539–14.008 | 60.11 | equal | 8.64× | — | — |
| pipeline_rdfs | 100 | python-reference | 78.698 | 64.695–114.109 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.065 | 16.351–32.281 | 61.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.549 | 8.243–19.011 | 60.56 | equal | 14.23× | — | — |
| pipeline_owlrl | 100 | python-reference | 178.533 | 151.427–197.409 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 28.969 | 27.633–36.508 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 131.515 | 125.005–189.034 | 77.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 646.008 | 608.563–701.181 | 65.14 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.932 | 36.624–39.454 | 65.62 | equal | 17.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1081.589 | 981.946–1207.550 | 66.19 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.467 | 44.840–48.455 | 64.61 | equal | 23.28× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 184.012 | 173.968–234.851 | 78.62 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.352 | 3.290–3.613 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.683 | 21.025–23.562 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.509 | 2.344–6.150 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.470 | 24.132–24.691 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 2.458 | 2.440–2.666 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.243 | 3.972–11.708 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.088 | 5.927–6.182 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.828 | 51.582–55.563 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.404 | 3.308–3.512 | 57.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.024 | 6.919–7.111 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.769 | 4.310–11.361 | 57.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.347 | 63.537–64.583 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.791 | 7.571–15.781 | 59.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.593 | 15.332–22.388 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 204.665 | 178.085–289.053 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 232.449 | 221.640–261.000 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 10.828 | 10.741–11.611 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.949 | 20.886–33.129 | 59.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.440 | 28.097–37.194 | 62.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.192 | 351.104–442.465 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.780 | 12.027–14.817 | 62.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.224 | 39.151–52.082 | 63.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 399.584 | 395.895–437.409 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.222 | 17.033–17.702 | 63.20 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
