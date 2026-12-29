# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T04:20:14.127049+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `1f3cc2eeec4a46019861bbf264b20fd5373c5338`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.697 | 6.054–13.952 | 61.45 | equal | 7.73× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.189 | 62.116–70.370 | 59.23 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 21.922 | 20.591–25.523 | 61.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.129 | 10.382–17.049 | 61.78 | equal | 14.80× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.700 | 158.750–174.146 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.420 | 31.327–35.938 | 62.59 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.450 | 153.583–227.945 | 77.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 711.314 | 690.411–917.570 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.986 | 38.417–54.138 | 67.11 | equal | 18.25× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1174.641 | 1136.545–1424.005 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.597 | 42.719–56.709 | 65.86 | equal | 23.68× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 217.798 | 195.289–283.169 | 78.92 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.557 | 3.496–3.837 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.710 | 21.401–25.618 | 47.42 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.025 | 2.762–5.733 | 58.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.949 | 28.317–33.902 | 47.75 | reference | — | — | — |
| literal-type | 32 | candidate | 3.897 | 3.129–7.385 | 58.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.616 | 4.292–5.058 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.965 | 6.805–7.566 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.313 | 56.028–61.850 | 47.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.992 | 3.914–4.316 | 58.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.366 | 8.459–16.141 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.119 | 4.415–6.489 | 58.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.438 | 72.252–81.720 | 47.48 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.373 | 7.886–10.007 | 60.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.023 | 18.035–20.623 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.317 | 191.704–236.468 | 49.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 267.579 | 250.752–307.371 | 49.41 | reference | — | — | — |
| literal-type | 512 | candidate | 12.449 | 11.011–12.950 | 61.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.579 | 23.204–29.379 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.411 | 29.280–42.510 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.106 | 370.992–458.452 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.779 | 13.416–17.746 | 63.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 47.320 | 42.236–54.186 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 539.844 | 513.705–728.395 | 52.17 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.009 | 21.085–26.829 | 64.45 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
