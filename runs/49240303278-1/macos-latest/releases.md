# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T08:36:27.299319+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `d813d18d8aaef83987161cb355eea3432c6e6052`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.550 | 8.291–19.066 | 58.64 | equal | 10.65× | — | — |
| pipeline_rdfs | 100 | python-reference | 122.992 | 99.870–168.710 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 32.030 | 26.160–36.603 | 54.48 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 28.684 | 27.637–31.124 | 59.27 | equal | 6.74× | — | — |
| pipeline_owlrl | 100 | python-reference | 193.369 | 186.538–233.678 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 40.184 | 36.435–44.648 | 56.48 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 331.716 | 281.576–430.248 | 106.80 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 815.190 | 695.425–1086.079 | 64.77 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.816 | 61.023–78.747 | 64.42 | equal | 12.39× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1319.919 | 1287.852–1724.125 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 114.554 | 100.952–129.471 | 63.70 | equal | 11.52× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 352.496 | 344.902–474.256 | 116.66 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 28.276 | 24.271–43.504 | 47.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.598 | 4.377–5.238 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 44.986 | 36.492–53.169 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 5.700 | 4.920–13.542 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 69.251 | 61.315–77.990 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.222 | 7.400–10.834 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.769 | 8.367–11.117 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 106.159 | 72.335–131.725 | 47.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 24.731 | 21.548–25.806 | 59.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 218.110 | 186.494–267.174 | 49.12 | reference | — | — | — |
| literal-type | 512 | python-reference | 344.746 | 293.956–378.569 | 49.42 | reference | — | — | — |
| literal-type | 512 | candidate | 24.149 | 23.543–31.029 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 542.103 | 453.239–643.654 | 51.34 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 40.461 | 34.585–47.713 | 62.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 629.676 | 582.006–784.135 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 58.945 | 46.148–65.100 | 63.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-historical: owlrl-turbo 0.1.0a2, pyshacl-turbo 0.2.4, rdflib-turbo 0.1.0a2
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.21, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
