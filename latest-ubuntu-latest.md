# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T11:53:43.746272+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9fbacd245d58ceae9fc13adb3fe65131d1bdbd8d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.649 | 6.428–6.775 | 81.11 | equal | 10.41× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.207 | 68.349–72.046 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.678 | 19.432–31.591 | 77.35 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.537 | 9.417–12.195 | 82.49 | equal | 17.21× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.116 | 162.493–180.401 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.109 | 31.591–34.967 | 80.83 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 157.159 | 154.993–249.239 | 92.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 729.690 | 727.365–832.011 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.272 | 42.886–44.818 | 84.61 | equal | 16.48× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1124.916 | 1109.876–1227.059 | 62.01 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.110 | 51.492–53.958 | 86.31 | equal | 21.59× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 205.379 | 204.704–318.543 | 97.36 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2246.740 | 2152.458–2352.642 | 248.98 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19684.551 | 19333.678–20712.837 | 126.30 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 525.614 | 484.875–939.945 | 124.39 | equal | 37.45× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11786.749 | 11631.599–12014.324 | 134.64 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 632.095 | 591.067–1071.933 | 126.79 | equal | 18.65× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3120.456 | 3034.861–3300.735 | 259.09 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.545 | 3.462–3.687 | 178.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.183 | 23.995–24.669 | 178.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.589 | 2.549–2.698 | 178.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.940 | 3.893–4.140 | 227.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.771 | 2.710–2.821 | 227.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.705 | 27.672–28.248 | 227.82 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.953 | 3.837–4.136 | 285.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.303 | 6.253–6.490 | 285.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.366 | 59.847–60.884 | 285.77 | reference | — | — | — |
| literal-type | 128 | python-reference | 74.957 | 73.197–83.792 | 419.08 | reference | — | — | — |
| literal-type | 128 | candidate | 4.952 | 4.783–5.103 | 419.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.964 | 7.753–8.108 | 419.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.384 | 17.041–18.080 | 585.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.087 | 201.080–240.159 | 585.28 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.737 | 8.472–8.976 | 585.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.729 | 23.307–25.694 | 1053.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 264.500 | 258.287–302.122 | 1053.43 | reference | — | — | — |
| literal-type | 512 | candidate | 12.360 | 12.070–12.527 | 1053.43 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 14.835 | 14.376–16.295 | 1656.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 404.982 | 384.359–504.764 | 1656.25 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.351 | 31.671–32.979 | 1656.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.584 | 44.054–46.822 | 2549.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 21.804 | 21.514–22.720 | 2549.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 499.758 | 490.873–523.315 | 2549.56 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
