# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T18:34:19.048092+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `0338c27c0a5436489fdf15775bbb17332268e328`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.151 | 4.684–5.419 | 83.03 | equal | 9.90× | — | — |
| pipeline_rdfs | 100 | python-reference | 50.999 | 50.649–53.131 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.550 | 15.189–18.119 | 76.74 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.929 | 7.642–8.079 | 83.81 | equal | 15.83× | — | — |
| pipeline_owlrl | 100 | python-reference | 125.473 | 123.254–128.115 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.200 | 26.825–30.357 | 80.11 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 124.800 | 122.092–230.326 | 91.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 529.300 | 525.037–628.552 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 33.311 | 32.316–33.996 | 86.54 | equal | 15.89× | — | — |
| pipeline_owlrl | 1000 | python-reference | 862.572 | 846.289–973.094 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 41.247 | 40.338–41.627 | 87.68 | equal | 20.91× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 177.459 | 174.290–319.857 | 96.54 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.047 | 2.948–3.191 | 74.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.576 | 18.186–18.727 | 61.46 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.966 | 1.919–2.005 | 80.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.069 | 20.836–21.328 | 96.84 | reference | — | — | — |
| literal-type | 32 | candidate | 2.207 | 2.149–2.229 | 96.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.394 | 3.377–3.508 | 96.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.432 | 5.377–5.506 | 177.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 44.982 | 43.973–46.141 | 177.98 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.139 | 3.008–3.222 | 182.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.064 | 6.880–7.250 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.060 | 3.971–4.204 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 55.507 | 54.834–56.007 | 319.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.054 | 6.827–7.677 | 485.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.336 | 15.013–15.868 | 485.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 148.619 | 147.718–188.443 | 485.56 | reference | — | — | — |
| literal-type | 512 | python-reference | 194.241 | 192.495–227.926 | 971.25 | reference | — | — | — |
| literal-type | 512 | candidate | 9.960 | 9.769–10.111 | 971.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.230 | 21.012–21.777 | 971.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.985 | 27.611–28.453 | 1572.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 282.144 | 278.950–362.213 | 1572.94 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.656 | 11.317–12.034 | 1572.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.991 | 38.659–39.504 | 2470.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 370.950 | 364.902–372.975 | 2470.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.297 | 16.853–17.655 | 2470.52 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.45, rdflib-turbo 0.2.53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
