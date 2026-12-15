# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T02:14:25.604593+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.332 | 7.187–11.544 | 58.98 | equal | 5.97× | — | — |
| pipeline_rdfs | 100 | python-reference | 61.718 | 60.420–65.638 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.635 | 22.779–25.575 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.319 | 15.440–20.141 | 59.56 | equal | 10.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 171.649 | 149.412–224.051 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 44.903 | 31.842–52.499 | 57.00 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 215.289 | 200.311–273.239 | 107.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 674.473 | 610.527–904.840 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.427 | 47.107–52.312 | 64.67 | equal | 13.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1095.893 | 964.681–1142.511 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 90.601 | 87.219–97.030 | 63.89 | equal | 12.10× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 314.400 | 273.925–475.800 | 120.81 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.360 | 20.578–24.057 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.985 | 3.957–4.847 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.247 | 26.662–29.943 | 47.53 | reference | — | — | — |
| literal-type | 32 | candidate | 5.212 | 4.496–7.018 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.581 | 51.542–54.868 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.004 | 6.316–7.158 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.803 | 7.705–8.031 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.744 | 70.518–81.026 | 47.48 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.539 | 16.638–20.090 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 175.797 | 169.784–203.447 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 237.384 | 227.050–261.074 | 49.44 | reference | — | — | — |
| literal-type | 512 | candidate | 23.017 | 21.941–23.529 | 59.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 405.250 | 354.105–477.767 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.172 | 33.818–46.824 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 515.839 | 443.184–596.216 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.529 | 43.582–50.062 | 63.41 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
