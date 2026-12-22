# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T03:20:07.253481+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `dfdd5f0ef03abc92643763b866ce84c37bf4cee1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.629 | 7.997–12.987 | 59.78 | equal | 10.68× | — | — |
| pipeline_rdfs | 100 | python-reference | 92.188 | 73.174–99.714 | 59.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 29.472 | 23.069–40.427 | 60.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.575 | 17.979–22.387 | 60.33 | equal | 8.39× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.319 | 160.816–202.474 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 29.173 | 26.643–32.442 | 61.92 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 181.304 | 148.841–244.693 | 77.48 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 746.106 | 679.470–911.897 | 65.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 47.501 | 43.239–72.476 | 65.22 | equal | 15.71× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1199.734 | 1026.615–1697.882 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 90.491 | 85.237–101.896 | 64.88 | equal | 13.26× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 205.845 | 183.171–272.940 | 78.16 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.639 | 4.498–6.676 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.900 | 22.321–32.652 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.559 | 3.068–4.056 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.075 | 23.745–27.318 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 4.780 | 4.298–4.951 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 5.758 | 5.680–7.230 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 10.685 | 9.133–14.076 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.427 | 55.931–73.504 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.050 | 7.431–8.795 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 10.454 | 10.046–10.963 | 56.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.922 | 9.188–12.995 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.334 | 66.128–109.728 | 47.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.539 | 16.052–17.580 | 59.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.205 | 15.613–23.137 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 184.381 | 176.449–216.100 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 240.057 | 228.043–281.756 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 24.671 | 24.048–26.213 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 24.013 | 22.441–30.329 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 30.444 | 26.120–37.051 | 62.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 346.611 | 331.945–435.729 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.309 | 31.044–35.209 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 52.541 | 49.058–67.304 | 63.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 749.952 | 532.267–798.766 | 52.08 | reference | — | — | — |
| literal-type | 1000 | candidate | 55.353 | 46.959–73.683 | 63.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
