# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T21:54:14.475594+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b577f2ab82f931695a0b2c43c589f894ea166c54`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.078 | 7.925–8.544 | 82.02 | equal | 11.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.472 | 94.638–98.992 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.066 | 24.335–28.078 | 77.51 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.376 | 11.236–13.831 | 82.64 | equal | 19.48× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.616 | 221.331–226.529 | 55.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 42.670 | 40.160–43.671 | 80.31 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 206.223 | 202.372–283.474 | 92.84 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1004.442 | 994.702–1073.493 | 60.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.456 | 52.431–54.486 | 85.46 | equal | 18.79× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1537.270 | 1504.822–1612.541 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.485 | 62.548–64.555 | 86.36 | equal | 24.21× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 262.852 | 258.276–353.563 | 96.64 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.473 | 4.367–4.719 | 74.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.677 | 32.493–33.052 | 61.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.031 | 2.947–3.165 | 78.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.609 | 37.413–38.420 | 110.83 | reference | — | — | — |
| literal-type | 32 | candidate | 3.320 | 3.225–3.371 | 110.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.742 | 4.680–4.817 | 110.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.571 | 7.482–7.761 | 171.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.507 | 79.836–82.019 | 171.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.505 | 4.367–4.529 | 182.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.439 | 9.183–9.537 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.732 | 5.643–5.918 | 319.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 98.826 | 97.959–99.402 | 319.39 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.472 | 10.210–10.596 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.098 | 20.738–21.306 | 485.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.617 | 267.366–304.081 | 485.55 | reference | — | — | — |
| literal-type | 512 | python-reference | 346.332 | 344.102–372.827 | 953.63 | reference | — | — | — |
| literal-type | 512 | candidate | 15.034 | 14.727–15.479 | 953.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.561 | 28.235–28.817 | 953.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.534 | 38.158–38.928 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 506.425 | 504.518–575.761 | 1558.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 17.849 | 17.391–18.222 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.201 | 52.788–54.279 | 2470.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 677.145 | 673.154–693.136 | 2470.33 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.849 | 26.205–27.415 | 2470.33 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.39, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
