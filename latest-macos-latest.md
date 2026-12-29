# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T13:24:18.680244+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `26499a8bb446ba95056f24b5130d984dca7a5057`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.034 | 5.747–14.058 | 61.45 | equal | 10.14× | — | — |
| pipeline_rdfs | 100 | python-reference | 61.186 | 58.764–79.667 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 35.175 | 17.244–42.382 | 61.33 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.866 | 8.615–11.396 | 61.84 | equal | 21.76× | — | — |
| pipeline_owlrl | 100 | python-reference | 192.949 | 155.131–244.465 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.819 | 34.539–65.845 | 62.42 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 181.430 | 147.984–274.930 | 78.02 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 713.529 | 633.630–840.896 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.729 | 36.150–46.359 | 66.88 | equal | 17.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1226.810 | 1145.467–1467.608 | 65.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 54.289 | 46.193–66.540 | 66.11 | equal | 22.60× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 218.972 | 201.818–326.455 | 78.78 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2403.820 | 1992.611–3092.042 | 263.88 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19369.710 | 18027.753–21179.886 | 140.52 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 385.480 | 330.289–496.577 | 132.28 | equal | 50.25× | — | — |
| pipeline_owlrl | 10000 | python-reference | 12836.878 | 11481.266–13422.325 | 149.67 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 474.325 | 411.945–926.208 | 115.66 | equal | 27.06× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2304.176 | 2125.927–2617.190 | 267.73 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.249 | 3.099–3.451 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.950 | 19.900–28.817 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.235 | 2.146–2.299 | 58.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.657 | 3.594–4.131 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.501 | 2.471–2.558 | 58.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.095 | 22.773–23.948 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.331 | 3.303–3.421 | 58.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.645 | 5.577–7.214 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.522 | 53.676–64.265 | 47.56 | reference | — | — | — |
| literal-type | 128 | python-reference | 61.589 | 60.832–66.038 | 47.64 | reference | — | — | — |
| literal-type | 128 | candidate | 4.108 | 4.052–4.639 | 58.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.891 | 6.794–7.065 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.950 | 14.700–15.355 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 164.907 | 162.982–221.083 | 49.23 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.374 | 7.248–7.910 | 61.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.287 | 19.655–21.739 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 216.793 | 212.883–240.526 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 10.488 | 10.406–10.979 | 61.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 13.734 | 12.233–16.613 | 63.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 320.844 | 315.381–373.339 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.456 | 26.192–30.322 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.457 | 36.004–38.584 | 63.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 19.963 | 18.539–22.956 | 64.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 425.302 | 413.327–471.700 | 51.97 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.49, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
