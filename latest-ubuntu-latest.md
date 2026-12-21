# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T12:52:55.093493+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a1181073f87c04b5abda6ef854de84b3f3de5bd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.968 | 6.818–7.290 | 79.77 | equal | 9.88× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.874 | 68.356–71.041 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 19.568 | 19.426–22.009 | 76.78 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.843 | 15.763–18.550 | 80.74 | equal | 10.45× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.494 | 164.593–167.174 | 55.74 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 35.243 | 32.174–35.927 | 79.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 163.323 | 160.250–242.714 | 92.54 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 700.912 | 697.107–831.942 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.891 | 48.665–50.821 | 83.28 | equal | 14.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1126.139 | 1115.043–1233.812 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 101.191 | 99.941–102.325 | 84.69 | equal | 11.13× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 209.990 | 206.781–313.799 | 95.73 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.069 | 3.971–4.243 | 74.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.031 | 23.753–24.441 | 61.32 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.553 | 3.409–3.676 | 77.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.965 | 27.289–28.291 | 110.45 | reference | — | — | — |
| literal-type | 32 | candidate | 3.874 | 3.792–3.958 | 110.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.537 | 4.474–4.566 | 110.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.821 | 6.696–6.955 | 171.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.898 | 58.580–60.432 | 171.34 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.197 | 6.010–8.306 | 182.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.328 | 8.150–8.535 | 318.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.638 | 7.546–9.381 | 318.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.634 | 72.657–75.110 | 318.95 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.970 | 16.747–17.083 | 485.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.875 | 17.596–18.137 | 485.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 197.493 | 196.280–230.824 | 485.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.946 | 255.727–293.004 | 953.24 | reference | — | — | — |
| literal-type | 512 | candidate | 23.155 | 22.826–23.219 | 953.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 23.912 | 23.625–24.317 | 953.24 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 32.063 | 31.644–32.516 | 1558.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 377.969 | 371.249–452.896 | 1558.20 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.241 | 30.689–31.872 | 1558.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 44.190 | 43.665–45.177 | 2470.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 503.372 | 499.939–520.264 | 2470.13 | reference | — | — | — |
| literal-type | 1000 | candidate | 42.807 | 42.483–43.483 | 2470.13 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.32, rdflib-turbo 0.2.13

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
