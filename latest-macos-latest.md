# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T06:50:27.110220+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `c4c400d9427d81d36c5c5c81a93e7b296ea96566`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.735 | 7.162–11.082 | 58.91 | equal | 10.41× | — | — |
| pipeline_rdfs | 100 | python-reference | 80.489 | 70.985–82.059 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.537 | 19.451–25.018 | 54.62 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.079 | 15.903–16.796 | 59.42 | equal | 9.08× | — | — |
| pipeline_owlrl | 100 | python-reference | 146.066 | 144.298–151.924 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.451 | 29.498–34.524 | 56.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 240.401 | 187.293–313.724 | 106.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 667.409 | 656.217–700.203 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.230 | 48.297–54.894 | 64.55 | equal | 13.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1043.319 | 1011.920–1237.421 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.876 | 91.899–111.902 | 63.83 | equal | 9.58× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 271.710 | 254.892–351.020 | 116.50 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.185 | 21.143–24.311 | 47.38 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.192 | 4.136–4.483 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.958 | 26.931–41.747 | 47.23 | reference | — | — | — |
| literal-type | 32 | candidate | 4.769 | 4.628–5.061 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.563 | 52.648–56.641 | 47.31 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.977 | 6.617–8.120 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.439 | 8.181–10.154 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.135 | 65.055–67.682 | 47.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.907 | 16.756–25.384 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 183.707 | 180.133–215.399 | 48.98 | reference | — | — | — |
| literal-type | 512 | python-reference | 231.358 | 228.333–272.047 | 49.34 | reference | — | — | — |
| literal-type | 512 | candidate | 22.205 | 21.728–25.034 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 364.126 | 333.361–460.621 | 51.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.160 | 29.264–36.902 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 454.122 | 438.070–561.016 | 51.84 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.696 | 39.486–50.563 | 63.31 | different | — | logical_inplace_owlrl_different | — |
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
