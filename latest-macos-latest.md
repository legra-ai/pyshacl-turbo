# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T10:44:31.649078+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `c4f79e085773a1219fae5995245372c1edf6a8d0`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.701 | 5.337–6.058 | 61.52 | equal | 12.45× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.975 | 65.984–104.472 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.312 | 16.732–22.234 | 61.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.883 | 7.385–10.293 | 61.94 | equal | 15.64× | — | — |
| pipeline_owlrl | 100 | python-reference | 138.934 | 131.131–155.065 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.458 | 25.114–32.934 | 62.42 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 165.552 | 128.462–216.052 | 77.69 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 652.258 | 585.692–682.403 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.410 | 35.603–43.826 | 67.17 | equal | 16.98× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1057.754 | 1022.656–1141.988 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.159 | 38.886–79.471 | 66.05 | equal | 24.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 185.102 | 176.742–253.365 | 78.89 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.143 | 3.494–4.287 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.724 | 22.318–24.737 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.564 | 2.347–2.782 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.067 | 23.407–30.616 | 47.72 | reference | — | — | — |
| literal-type | 32 | candidate | 2.712 | 2.557–2.860 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.850 | 3.480–4.127 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.922 | 5.367–6.362 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 50.038 | 49.098–51.219 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.178 | 3.972–4.964 | 58.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.632 | 6.546–8.283 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.925 | 4.759–5.449 | 58.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 78.303 | 68.085–126.619 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.237 | 8.038–8.843 | 61.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.629 | 16.402–16.983 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 217.082 | 177.658–366.056 | 49.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 231.412 | 227.076–265.138 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 11.496 | 11.338–15.938 | 61.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.979 | 21.159–32.517 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.688 | 29.512–35.926 | 63.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 337.089 | 334.488–413.902 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.884 | 13.206–17.112 | 64.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 39.191 | 38.580–39.510 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 631.505 | 558.654–650.270 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 29.651 | 25.889–32.694 | 64.69 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
