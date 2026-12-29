# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T09:39:11.087065+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `c4f79e085773a1219fae5995245372c1edf6a8d0`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.736 | 5.416–7.207 | 61.34 | equal | 10.27× | — | — |
| pipeline_rdfs | 100 | python-reference | 58.883 | 57.891–62.448 | 59.30 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.114 | 15.149–22.329 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.998 | 7.866–8.237 | 61.86 | equal | 17.71× | — | — |
| pipeline_owlrl | 100 | python-reference | 141.624 | 140.318–143.414 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.700 | 27.561–30.695 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 151.914 | 146.601–223.175 | 77.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 648.724 | 609.782–757.029 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.767 | 32.878–34.292 | 66.95 | equal | 19.21× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1017.683 | 979.357–1096.768 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 41.703 | 40.976–48.287 | 66.00 | equal | 24.40× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 191.093 | 175.687–261.845 | 78.86 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.644 | 3.498–3.780 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.921 | 21.338–22.714 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.806 | 2.705–3.021 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.466 | 27.378–30.100 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 2.693 | 2.651–2.910 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.164 | 3.964–4.260 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.585 | 5.948–6.926 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.876 | 52.077–59.094 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.356 | 4.130–8.469 | 58.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.814 | 7.601–8.061 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.970 | 4.457–8.854 | 58.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.877 | 65.777–70.515 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.982 | 7.819–8.832 | 61.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.252 | 16.025–17.657 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.410 | 176.071–230.461 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 244.224 | 225.863–269.898 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 11.683 | 10.662–11.865 | 61.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.109 | 22.082–29.711 | 60.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.533 | 29.055–30.521 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 348.615 | 334.928–419.314 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.230 | 13.047–14.161 | 64.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.306 | 37.747–42.718 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 445.052 | 438.468–472.152 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.910 | 19.500–25.895 | 64.58 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
