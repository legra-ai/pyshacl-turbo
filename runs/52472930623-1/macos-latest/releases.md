# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T07:49:36.565766+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `74a1943a512d059b1ff18f50d46dd4621f482602`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.952 | 5.363–6.988 | 61.53 | equal | 9.01× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.622 | 53.063–61.840 | 59.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.946 | 14.491–21.054 | 61.48 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.192 | 6.883–7.691 | 62.00 | equal | 18.24× | — | — |
| pipeline_owlrl | 100 | python-reference | 131.191 | 129.771–132.952 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 26.390 | 24.898–27.104 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 126.992 | 117.670–168.356 | 77.70 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 631.357 | 557.972–748.029 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.104 | 38.712–53.608 | 67.12 | equal | 15.00× | — | — |
| pipeline_owlrl | 1000 | python-reference | 912.448 | 892.496–966.505 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 37.423 | 37.148–38.511 | 66.12 | equal | 24.38× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 155.817 | 154.310–208.894 | 78.94 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.970 | 2.919–3.073 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.103 | 18.982–19.356 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.113 | 2.050–2.214 | 58.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.262 | 22.068–22.585 | 47.72 | reference | — | — | — |
| literal-type | 32 | candidate | 2.263 | 2.246–2.538 | 58.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.325 | 3.297–3.381 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.187 | 5.158–5.280 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.646 | 49.356–51.132 | 47.81 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.406 | 3.362–3.532 | 58.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.970 | 6.863–7.071 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.616 | 4.457–5.541 | 58.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 58.246 | 57.710–58.836 | 47.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.948 | 6.903–7.040 | 61.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.133 | 14.037–14.994 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 159.773 | 155.519–192.349 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 205.633 | 203.802–227.403 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 9.844 | 9.741–11.485 | 61.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 18.605 | 18.549–19.470 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 24.737 | 24.676–25.062 | 62.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 319.214 | 298.825–370.506 | 51.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.522 | 12.701–14.547 | 64.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 35.278 | 33.897–39.445 | 63.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 398.477 | 390.361–460.801 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.513 | 17.150–20.463 | 64.66 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
