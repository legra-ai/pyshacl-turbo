# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-29T20:17:05.546085+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `2a59abb6713dafd7de7f4d6fbaa2c855bf54245e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.561 | 6.246–10.478 | 58.33 | equal | 7.87× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.465 | 56.372–65.610 | 59.17 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.901 | 18.723–23.752 | 54.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.173 | 16.154–18.943 | 58.84 | equal | 8.87× | — | — |
| pipeline_owlrl | 100 | python-reference | 152.287 | 147.652–158.751 | 59.55 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.906 | 30.550–35.464 | 56.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 204.369 | 191.747–291.574 | 107.00 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 658.478 | 655.713–732.628 | 64.67 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.298 | 48.709–63.444 | 63.84 | equal | 13.36× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1094.298 | 1040.004–1357.755 | 65.81 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.994 | 92.474–121.456 | 63.25 | equal | 11.52× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 286.190 | 267.535–335.265 | 118.94 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.752 | 21.120–22.504 | 47.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.711 | 4.550–10.328 | 55.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.362 | 25.749–27.391 | 47.44 | reference | — | — | — |
| literal-type | 32 | candidate | 4.803 | 4.670–6.799 | 56.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.112 | 53.224–54.933 | 47.47 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.091 | 6.868–7.905 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.633 | 8.279–11.754 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.754 | 65.755–73.773 | 47.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.336 | 16.767–19.055 | 58.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 185.445 | 178.338–223.081 | 49.12 | reference | — | — | — |
| literal-type | 512 | python-reference | 269.593 | 231.133–339.536 | 49.45 | reference | — | — | — |
| literal-type | 512 | candidate | 22.767 | 22.252–25.320 | 59.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 392.575 | 343.963–465.099 | 51.31 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.291 | 28.816–32.804 | 62.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 449.831 | 447.328–598.264 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.354 | 39.775–60.794 | 62.78 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
