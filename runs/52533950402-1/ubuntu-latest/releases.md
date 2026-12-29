# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T14:30:28.083059+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `fd924c2f49544191be6c3f1ece2a4e79d1a75a4d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.326 | 6.130–6.439 | 83.75 | equal | 10.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.448 | 67.354–70.413 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.539 | 18.624–22.324 | 77.56 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.218 | 8.902–9.925 | 85.23 | equal | 17.60× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.191 | 160.070–164.513 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.575 | 30.976–34.476 | 80.30 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 157.376 | 154.738–242.265 | 92.73 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 713.505 | 709.811–797.181 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.687 | 40.945–43.057 | 87.25 | equal | 16.71× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1141.307 | 1111.933–1225.010 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.549 | 49.601–51.520 | 89.13 | equal | 22.58× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 205.564 | 202.681–312.412 | 96.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.554 | 3.466–3.774 | 74.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.022 | 23.889–24.464 | 61.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.497 | 2.430–2.520 | 80.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.138 | 27.799–28.614 | 96.82 | reference | — | — | — |
| literal-type | 32 | candidate | 2.864 | 2.825–3.033 | 96.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.894 | 3.795–3.971 | 96.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.274 | 6.109–6.370 | 177.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.031 | 58.224–60.424 | 177.89 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.833 | 3.741–3.949 | 182.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.644 | 7.474–7.706 | 319.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.905 | 4.858–5.127 | 319.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 72.578 | 72.032–74.799 | 319.27 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.065 | 8.804–9.206 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.015 | 16.917–17.336 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.662 | 201.885–239.411 | 485.58 | reference | — | — | — |
| literal-type | 512 | python-reference | 262.259 | 259.411–301.183 | 971.33 | reference | — | — | — |
| literal-type | 512 | candidate | 12.931 | 12.602–13.283 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.250 | 22.949–23.771 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.878 | 31.222–32.434 | 1573.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 374.790 | 373.470–468.930 | 1573.12 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.370 | 15.102–16.246 | 1573.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.213 | 42.427–43.477 | 2470.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 509.309 | 496.280–513.307 | 2470.69 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.988 | 22.674–23.357 | 2470.69 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.50, rdflib-turbo 0.2.64

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
