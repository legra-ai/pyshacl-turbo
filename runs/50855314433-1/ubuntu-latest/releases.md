# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T18:16:08.960090+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `33bf351739ddc34a3c92470d435a5424db83a742`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.456 | 9.050–9.560 | 79.87 | equal | 9.78× | — | — |
| pipeline_rdfs | 100 | python-reference | 92.445 | 91.058–97.091 | 55.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 27.152 | 26.723–30.809 | 77.61 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.130 | 21.600–26.744 | 80.82 | equal | 10.00× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.262 | 220.398–221.624 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 48.810 | 45.338–50.286 | 80.20 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 226.934 | 225.140–322.025 | 93.68 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 981.082 | 951.618–1100.890 | 60.93 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 61.837 | 60.566–62.663 | 83.46 | equal | 15.87× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1488.223 | 1476.995–1605.598 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 144.852 | 143.677–145.836 | 84.88 | equal | 10.27× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 300.456 | 297.581–426.729 | 96.48 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.551 | 5.498–5.699 | 75.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 31.890 | 31.629–32.981 | 61.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.702 | 4.640–4.784 | 77.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.072 | 34.825–36.735 | 110.68 | reference | — | — | — |
| literal-type | 32 | candidate | 5.101 | 5.082–5.238 | 110.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 6.164 | 6.066–6.320 | 110.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 9.205 | 9.111–9.526 | 171.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.707 | 76.489–78.306 | 171.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.431 | 8.259–8.585 | 182.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 11.272 | 10.928–11.619 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.316 | 10.087–10.487 | 319.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 94.018 | 93.415–97.094 | 319.32 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.586 | 21.949–23.266 | 485.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 23.803 | 23.303–24.031 | 485.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 264.849 | 258.430–312.968 | 485.45 | reference | — | — | — |
| literal-type | 512 | python-reference | 335.958 | 330.073–378.643 | 953.43 | reference | — | — | — |
| literal-type | 512 | candidate | 30.752 | 30.542–31.349 | 953.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 32.279 | 31.562–32.361 | 953.43 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 43.221 | 42.527–43.676 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 499.330 | 494.776–605.370 | 1558.32 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.692 | 41.130–42.791 | 1558.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 58.848 | 58.180–60.332 | 2470.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 650.603 | 639.507–653.963 | 2470.17 | reference | — | — | — |
| literal-type | 1000 | candidate | 59.170 | 58.741–59.925 | 2470.17 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
