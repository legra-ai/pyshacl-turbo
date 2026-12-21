# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T21:16:29.539807+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `94321c60c69716fd875840f7490a705f6265b95c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.029 | 6.379–8.003 | 59.48 | equal | 9.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.316 | 64.132–81.931 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 21.712 | 17.424–24.608 | 60.78 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.887 | 15.160–21.295 | 59.97 | equal | 10.41× | — | — |
| pipeline_owlrl | 100 | python-reference | 175.832 | 166.415–194.324 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 37.843 | 34.030–40.277 | 61.67 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 237.141 | 185.362–360.874 | 77.47 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 875.745 | 773.843–964.418 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.414 | 48.563–105.796 | 64.92 | equal | 15.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1272.399 | 1186.795–1697.534 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 105.147 | 96.918–117.114 | 64.53 | equal | 12.10× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 224.398 | 206.836–296.743 | 78.28 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.023 | 4.550–8.121 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.588 | 23.373–26.684 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.975 | 3.760–4.660 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.967 | 26.428–29.437 | 47.50 | reference | — | — | — |
| literal-type | 32 | candidate | 5.095 | 4.605–6.019 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 6.024 | 5.199–7.809 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 8.867 | 8.350–14.162 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.961 | 57.248–62.414 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.375 | 6.884–12.158 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 9.145 | 8.594–11.217 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.236 | 7.951–9.654 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 86.180 | 74.620–106.011 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.881 | 17.039–18.882 | 59.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 19.019 | 18.590–22.065 | 59.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 267.110 | 209.813–323.720 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 267.748 | 261.712–319.165 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 25.427 | 22.005–33.045 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 25.663 | 24.694–29.549 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 35.097 | 31.363–46.838 | 62.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 443.279 | 380.428–540.693 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.782 | 31.912–40.022 | 62.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 48.184 | 44.997–65.305 | 63.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 505.384 | 489.635–629.443 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 60.630 | 50.432–69.389 | 63.23 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
