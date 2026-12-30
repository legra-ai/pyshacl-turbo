# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T11:23:03.025668+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9a293385b0741a65137a36eca95d05bd4458620c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.206 | 5.542–8.199 | 62.08 | equal | 8.79× | — | — |
| pipeline_rdfs | 100 | python-reference | 54.547 | 52.781–57.746 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.996 | 16.079–19.621 | 61.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.064 | 7.513–9.511 | 62.44 | equal | 16.36× | — | — |
| pipeline_owlrl | 100 | python-reference | 148.260 | 142.534–179.689 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.610 | 24.835–30.621 | 62.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 143.788 | 123.832–173.717 | 77.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 686.889 | 586.060–871.102 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.684 | 34.147–41.011 | 67.61 | equal | 18.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1036.361 | 981.059–1118.437 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.781 | 40.605–55.044 | 66.42 | equal | 22.64× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 187.943 | 179.828–275.105 | 78.75 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.902 | 3.367–4.238 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.972 | 21.008–23.885 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.245 | 2.125–4.333 | 58.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.313 | 23.814–27.297 | 47.72 | reference | — | — | — |
| literal-type | 32 | candidate | 2.552 | 2.495–2.731 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.334 | 3.775–4.489 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.513 | 5.666–12.378 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 65.276 | 61.265–87.042 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.993 | 3.553–10.537 | 58.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.641 | 6.983–8.806 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.201 | 3.916–5.165 | 58.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.306 | 62.444–69.510 | 47.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.936 | 7.880–10.398 | 61.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.163 | 14.220–19.296 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 181.055 | 175.897–200.726 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 301.425 | 291.470–466.433 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 11.305 | 10.300–12.887 | 61.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.022 | 20.201–25.750 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.614 | 26.366–36.032 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.153 | 349.039–399.950 | 51.45 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.824 | 12.325–16.427 | 64.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 39.169 | 34.900–61.867 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 458.675 | 433.812–491.117 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.500 | 17.910–23.270 | 64.58 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
