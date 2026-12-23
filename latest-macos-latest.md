# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T07:31:02.639968+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9fbacd245d58ceae9fc13adb3fe65131d1bdbd8d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.671 | 7.153–32.619 | 60.02 | equal | 6.75× | — | — |
| pipeline_rdfs | 100 | python-reference | 78.827 | 64.508–107.829 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 21.130 | 17.825–25.997 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.993 | 7.678–11.507 | 60.61 | equal | 16.59× | — | — |
| pipeline_owlrl | 100 | python-reference | 132.565 | 131.397–140.946 | 59.55 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.535 | 27.275–31.033 | 62.48 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 181.383 | 123.558–260.863 | 77.78 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 661.929 | 600.663–745.290 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.569 | 39.048–67.330 | 65.39 | equal | 12.84× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1377.782 | 1290.025–1668.294 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 60.422 | 53.111–67.566 | 64.61 | equal | 22.80× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 212.529 | 192.512–298.883 | 78.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.140 | 3.741–13.072 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 34.035 | 28.049–37.485 | 47.42 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.811 | 2.670–4.400 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.573 | 25.731–28.812 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 2.442 | 2.250–3.352 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.640 | 3.420–3.958 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.315 | 5.446–7.307 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.813 | 55.487–57.922 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.822 | 3.404–4.243 | 57.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.274 | 7.071–9.106 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.215 | 4.033–5.538 | 57.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 63.791 | 60.082–69.940 | 47.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.838 | 6.837–9.476 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.164 | 16.347–18.816 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 253.112 | 198.849–326.102 | 49.08 | reference | — | — | — |
| literal-type | 512 | python-reference | 235.367 | 230.614–313.665 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 13.157 | 12.138–19.472 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.141 | 22.738–30.938 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.375 | 30.207–43.861 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 436.290 | 388.313–575.724 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.382 | 13.114–16.135 | 62.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 48.215 | 45.612–63.566 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 429.157 | 421.709–457.351 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.166 | 17.787–19.861 | 63.06 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
