# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T21:11:55.715056+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b577f2ab82f931695a0b2c43c589f894ea166c54`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.635 | 6.382–16.093 | 60.17 | equal | 5.63× | — | — |
| pipeline_rdfs | 100 | python-reference | 65.467 | 61.777–73.500 | 59.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.485 | 17.939–25.007 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.400 | 10.775–18.918 | 60.56 | equal | 13.97× | — | — |
| pipeline_owlrl | 100 | python-reference | 173.174 | 164.847–180.054 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.380 | 31.920–38.663 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 200.573 | 168.730–272.162 | 77.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 745.347 | 714.706–809.584 | 65.08 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.203 | 54.043–69.715 | 65.67 | equal | 12.38× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1214.655 | 1121.641–1343.548 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 54.610 | 52.369–56.499 | 64.62 | equal | 22.24× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 211.465 | 203.711–288.281 | 78.72 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.119 | 3.951–4.448 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.139 | 20.961–25.271 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.844 | 2.788–4.274 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.192 | 26.107–31.168 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 3.331 | 2.878–3.463 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.610 | 3.978–5.941 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.117 | 6.622–9.136 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.684 | 51.597–55.197 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.726 | 3.681–3.998 | 57.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.720 | 7.406–9.416 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.457 | 4.368–4.789 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.050 | 66.576–76.687 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.019 | 7.972–10.764 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.600 | 15.773–17.994 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 186.355 | 178.654–211.975 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 282.058 | 238.563–312.722 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 12.655 | 11.069–15.872 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.001 | 24.197–43.370 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.832 | 31.780–41.923 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 404.123 | 365.785–496.368 | 51.62 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.895 | 14.069–16.966 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 46.677 | 42.646–54.080 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 541.041 | 512.226–620.616 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.777 | 18.882–22.016 | 63.31 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.39, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
