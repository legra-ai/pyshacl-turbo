# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T09:37:33.338082+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `7ec4ddb91d031987656992f430eddbaac6d95f86`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.234 | 5.058–5.363 | 79.13 | equal | 9.21× | — | — |
| pipeline_rdfs | 100 | python-reference | 48.177 | 47.858–49.887 | 55.58 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 13.900 | 13.699–16.185 | 77.60 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.202 | 13.023–15.053 | 80.94 | equal | 8.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 113.992 | 113.241–116.707 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 26.199 | 24.321–26.829 | 79.79 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 117.655 | 115.626–274.055 | 93.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 493.299 | 490.835–574.311 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.862 | 36.973–38.487 | 82.77 | equal | 13.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 787.382 | 774.608–878.426 | 62.04 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 87.354 | 87.070–110.541 | 85.03 | equal | 9.01× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 162.911 | 160.005–262.577 | 96.18 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 3.263 | 3.185–3.340 | 75.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.239 | 17.074–17.327 | 61.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.790 | 2.745–2.832 | 77.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 19.840 | 19.678–20.667 | 110.36 | reference | — | — | — |
| literal-type | 32 | candidate | 3.167 | 3.097–3.264 | 110.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 3.669 | 3.595–3.696 | 110.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 5.602 | 5.549–5.651 | 171.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.535 | 41.252–42.103 | 171.32 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.017 | 4.891–5.068 | 182.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 6.982 | 6.889–7.206 | 319.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.318 | 6.243–6.469 | 319.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 52.324 | 51.980–52.798 | 319.00 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 13.929 | 13.817–14.526 | 485.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 14.843 | 14.734–15.223 | 485.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 139.617 | 138.848–167.315 | 485.21 | reference | — | — | — |
| literal-type | 512 | python-reference | 181.465 | 179.621–210.154 | 953.20 | reference | — | — | — |
| literal-type | 512 | candidate | 19.240 | 19.109–19.565 | 953.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 20.625 | 20.355–20.810 | 953.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 26.790 | 26.659–27.366 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 266.283 | 264.732–335.556 | 1558.32 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 25.651 | 25.215–26.163 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 37.854 | 37.412–38.333 | 2470.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 345.157 | 342.682–359.758 | 2470.19 | reference | — | — | — |
| literal-type | 1000 | candidate | 35.823 | 35.631–36.247 | 2470.19 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
