# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T13:40:55.611362+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b7562f2f2fa61af02183a177084f8d1bb7bca002`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.286 | 8.165–8.626 | 82.45 | equal | 11.60× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.100 | 95.301–100.347 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.870 | 26.518–31.261 | 78.10 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.861 | 11.319–12.335 | 83.12 | equal | 18.83× | — | — |
| pipeline_owlrl | 100 | python-reference | 223.364 | 222.475–228.478 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 46.722 | 42.841–48.890 | 81.16 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 219.968 | 214.169–317.392 | 93.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1054.769 | 1039.193–1157.558 | 61.08 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.030 | 50.632–53.071 | 85.95 | equal | 20.27× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1571.029 | 1545.947–1669.736 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.016 | 63.134–66.052 | 86.91 | equal | 24.54× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 287.264 | 279.584–425.005 | 97.65 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 3100.259 | 2886.930–3130.920 | 253.20 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 28178.891 | 28117.869–29389.501 | 126.50 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 527.124 | 520.930–531.022 | 125.50 | equal | 53.46× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15177.079 | 15081.537–15355.819 | 134.63 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 600.928 | 587.002–972.874 | 127.23 | equal | 25.26× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3494.808 | 3226.961–3851.630 | 259.50 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.576 | 4.526–4.655 | 180.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.696 | 32.418–32.819 | 180.16 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.216 | 3.119–3.358 | 180.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.931 | 4.805–5.107 | 229.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.577 | 3.490–3.677 | 229.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.624 | 37.324–37.997 | 229.46 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.855 | 4.722–4.992 | 287.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.074 | 7.904–8.172 | 287.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.568 | 78.835–80.814 | 287.55 | reference | — | — | — |
| literal-type | 128 | python-reference | 100.555 | 99.818–101.481 | 420.55 | reference | — | — | — |
| literal-type | 128 | candidate | 6.134 | 6.080–6.270 | 420.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.963 | 9.860–10.063 | 420.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.641 | 21.492–21.803 | 586.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 269.106 | 267.033–326.121 | 586.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.881 | 10.473–11.585 | 586.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.302 | 28.630–29.959 | 1054.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 345.537 | 344.759–372.259 | 1054.82 | reference | — | — | — |
| literal-type | 512 | candidate | 15.469 | 14.988–15.828 | 1054.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 18.322 | 17.725–18.567 | 1656.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 505.220 | 502.067–578.935 | 1656.19 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.870 | 38.207–42.975 | 1656.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.842 | 53.070–55.940 | 2550.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 26.982 | 26.664–27.779 | 2550.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 653.946 | 645.474–687.353 | 2550.71 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
