# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T13:44:49.311355+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b7562f2f2fa61af02183a177084f8d1bb7bca002`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.244 | 5.772–8.922 | 60.77 | equal | 17.03× | — | — |
| pipeline_rdfs | 100 | python-reference | 106.307 | 88.633–197.296 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.176 | 19.167–24.152 | 61.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.394 | 8.674–12.625 | 61.19 | equal | 16.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 172.821 | 149.927–187.258 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.502 | 27.539–41.811 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 158.827 | 149.769–293.605 | 77.77 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 778.200 | 684.046–1105.393 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.655 | 32.678–39.961 | 66.45 | equal | 20.67× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1067.901 | 1007.344–1307.990 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.138 | 42.886–49.072 | 65.20 | equal | 23.15× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 184.239 | 178.456–251.403 | 78.94 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2041.066 | 1894.428–2580.133 | 263.00 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19893.001 | 18610.619–22355.728 | 140.72 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 471.354 | 394.959–593.384 | 130.92 | equal | 42.20× | — | — |
| pipeline_owlrl | 10000 | python-reference | 10677.227 | 10395.669–13321.555 | 149.73 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 521.096 | 463.622–846.488 | 114.47 | equal | 20.49× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2570.028 | 2458.972–2947.198 | 267.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.655 | 3.487–3.920 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.497 | 20.641–22.801 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.847 | 2.563–7.234 | 57.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.258 | 3.847–4.356 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.989 | 2.835–7.024 | 57.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.051 | 25.469–26.357 | 47.53 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.754 | 3.629–4.775 | 58.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.588 | 6.365–6.954 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.067 | 53.093–56.966 | 47.58 | reference | — | — | — |
| literal-type | 128 | python-reference | 68.183 | 65.815–72.606 | 47.62 | reference | — | — | — |
| literal-type | 128 | candidate | 4.575 | 4.478–10.769 | 58.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.768 | 7.488–8.219 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.933 | 16.059–18.141 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 185.967 | 181.882–213.078 | 49.20 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.242 | 7.978–8.622 | 60.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.340 | 21.634–33.964 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 240.128 | 228.316–274.091 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 11.525 | 11.278–15.886 | 60.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 13.783 | 13.276–16.268 | 63.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 389.554 | 345.393–475.089 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.094 | 28.696–32.450 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.561 | 40.419–43.053 | 63.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 20.540 | 19.728–25.593 | 64.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 491.379 | 464.062–529.125 | 52.02 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
