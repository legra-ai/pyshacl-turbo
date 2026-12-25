# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T07:50:04.716932+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 4.938 | 4.747–5.140 | 80.96 | equal | 9.89× | — | — |
| pipeline_rdfs | 100 | python-reference | 48.838 | 48.590–51.142 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.035 | 13.629–17.682 | 78.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.911 | 7.098–9.126 | 81.66 | equal | 15.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 122.039 | 121.043–145.185 | 55.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 25.609 | 23.821–26.937 | 81.45 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 119.563 | 112.522–200.737 | 93.48 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 532.059 | 527.601–640.385 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.789 | 33.275–35.852 | 84.32 | equal | 15.29× | — | — |
| pipeline_owlrl | 1000 | python-reference | 810.891 | 791.794–903.405 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.463 | 39.720–40.835 | 85.54 | equal | 20.04× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 161.792 | 159.260–250.673 | 98.00 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.931 | 2.891–3.001 | 75.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 18.249 | 17.920–19.145 | 61.60 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.919 | 1.836–1.990 | 77.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.179 | 19.969–20.385 | 110.85 | reference | — | — | — |
| literal-type | 32 | candidate | 2.063 | 2.015–3.256 | 110.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.237 | 3.159–3.400 | 110.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.453 | 5.274–5.671 | 171.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 42.046 | 41.575–42.804 | 171.65 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.908 | 2.760–3.064 | 182.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.641 | 6.351–6.940 | 319.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.599 | 3.552–3.909 | 319.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 53.205 | 52.958–54.172 | 319.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.935 | 6.624–7.033 | 485.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.694 | 14.193–15.210 | 485.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 151.449 | 144.975–198.255 | 485.62 | reference | — | — | — |
| literal-type | 512 | python-reference | 194.979 | 185.894–230.598 | 953.66 | reference | — | — | — |
| literal-type | 512 | candidate | 10.314 | 9.868–12.963 | 953.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.470 | 19.902–20.900 | 953.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.754 | 26.892–28.402 | 1558.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 281.607 | 277.309–395.543 | 1558.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.617 | 11.043–12.197 | 1558.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 37.293 | 37.018–38.167 | 2470.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 360.195 | 350.101–367.628 | 2470.42 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.057 | 16.568–19.243 | 2470.42 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
