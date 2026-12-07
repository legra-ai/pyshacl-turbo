# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T10:52:14.291853+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.621 | 8.717–15.608 | 58.62 | equal | 6.90× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.402 | 63.940–70.229 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.590 | 19.935–23.545 | 54.83 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.259 | 16.710–24.058 | 58.98 | equal | 9.24× | — | — |
| pipeline_owlrl | 100 | python-reference | 159.444 | 145.399–175.238 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 49.012 | 36.801–54.930 | 57.08 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 208.017 | 183.388–274.070 | 110.61 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 652.907 | 626.299–962.427 | 64.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 47.645 | 44.610–50.718 | 64.41 | equal | 13.70× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1280.109 | 1063.412–1433.327 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 83.258 | 79.313–83.705 | 63.64 | equal | 15.38× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 285.049 | 243.659–307.794 | 119.53 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.754 | 21.750–38.014 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.440 | 4.069–4.940 | 56.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.654 | 25.871–30.150 | 47.48 | reference | — | — | — |
| literal-type | 32 | candidate | 5.074 | 4.783–7.155 | 56.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 76.790 | 61.419–89.417 | 47.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.350 | 7.369–13.552 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 14.891 | 10.928–23.288 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 108.592 | 85.440–163.649 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.348 | 19.296–38.324 | 59.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 349.840 | 293.016–384.685 | 49.11 | reference | — | — | — |
| literal-type | 512 | python-reference | 283.772 | 276.197–348.218 | 49.39 | reference | — | — | — |
| literal-type | 512 | candidate | 27.443 | 23.328–36.021 | 59.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 455.648 | 352.884–524.919 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.260 | 25.532–45.222 | 62.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 495.591 | 458.886–592.740 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.329 | 36.266–50.567 | 63.05 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.18, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
