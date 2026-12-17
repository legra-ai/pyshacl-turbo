# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T04:27:48.001997+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `3b3d5636cdc452cef9d3663489600a6d6a76afde`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.950 | 6.986–14.239 | 59.25 | equal | 6.08× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.600 | 59.427–83.418 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.622 | 19.095–22.785 | 54.81 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.198 | 16.136–18.908 | 59.61 | equal | 9.34× | — | — |
| pipeline_owlrl | 100 | python-reference | 151.346 | 146.314–201.431 | 59.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 30.378 | 29.350–34.019 | 56.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 207.517 | 182.487–261.280 | 108.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 855.203 | 671.620–1146.525 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.103 | 48.510–54.140 | 64.75 | equal | 16.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1084.583 | 985.026–1226.854 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.937 | 88.535–140.367 | 64.00 | equal | 9.87× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 320.826 | 275.829–417.736 | 120.20 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.255 | 21.083–21.703 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.694 | 4.344–5.107 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 39.331 | 25.854–49.193 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 5.865 | 4.871–9.277 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 62.789 | 51.906–122.278 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.925 | 6.811–13.165 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.204 | 8.064–8.422 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 69.598 | 67.260–87.672 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.257 | 16.002–16.669 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 252.012 | 203.884–276.770 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 244.565 | 232.504–264.094 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 21.992 | 21.785–22.406 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 440.370 | 411.686–477.754 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.764 | 29.891–33.422 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 559.974 | 540.470–647.116 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 63.174 | 48.752–72.087 | 63.47 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.28, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
