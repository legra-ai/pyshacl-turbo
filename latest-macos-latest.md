# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T03:57:24.132545+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.552 | 7.281–10.505 | 59.03 | equal | 6.90× | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.910 | 20.770–25.664 | 54.70 | different | — | — | — |
| pipeline_rdfs | 100 | python-reference | 59.043 | 58.178–61.399 | 59.59 | reference | — | — | — |
| pipeline_rdfs | 100 | latest-published | 6.533 | 6.249–9.294 | 58.91 | equal | 9.04× | — | — |
| pipeline_owlrl | 100 | candidate | 17.368 | 16.447–17.818 | 59.45 | equal | 8.62× | — | — |
| pipeline_owlrl | 100 | python-reference | 149.672 | 146.877–160.429 | 59.94 | reference | — | — | — |
| pipeline_owlrl | 100 | latest-published | 17.046 | 17.001–17.732 | 59.44 | equal | 8.78× | — | — |
| pipeline_owlrl | 100 | turbo-historical | 28.293 | 27.163–29.760 | 56.73 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 614.980 | 576.318–675.000 | 65.12 | reference | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 182.724 | 173.967–238.186 | 110.50 | different | — | — | — |
| pipeline_rdfs | 1000 | latest-published | 48.716 | 46.846–51.032 | 64.66 | equal | 12.62× | — | — |
| pipeline_rdfs | 1000 | candidate | 46.513 | 45.018–57.473 | 64.77 | equal | 13.22× | — | — |
| pipeline_owlrl | 1000 | python-reference | 986.934 | 936.383–1053.929 | 66.28 | reference | — | — | — |
| pipeline_owlrl | 1000 | latest-published | 85.897 | 82.272–89.177 | 64.00 | equal | 11.49× | — | — |
| pipeline_owlrl | 1000 | candidate | 90.117 | 82.471–112.880 | 63.98 | equal | 10.95× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 254.030 | 240.101–302.113 | 119.02 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2684.353 | 2572.383–3282.994 | 678.41 | different | — | — | — |
| pipeline_rdfs | 10000 | latest-published | 488.519 | 454.084–685.728 | 129.12 | equal | 34.66× | — | — |
| pipeline_rdfs | 10000 | candidate | 544.007 | 479.788–723.762 | 128.83 | equal | 31.13× | — | — |
| pipeline_rdfs | 10000 | python-reference | 16934.256 | 16818.463–17555.933 | 140.61 | reference | — | — | — |
| pipeline_owlrl | 10000 | python-reference | 9993.673 | 9812.527–11630.147 | 149.77 | reference | — | — | — |
| pipeline_owlrl | 10000 | latest-published | 976.769 | 875.326–1427.355 | 122.66 | equal | 10.23× | — | — |
| pipeline_owlrl | 10000 | candidate | 915.090 | 845.703–1110.394 | 122.20 | equal | 10.92× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4001.081 | 3868.477–4149.089 | 770.16 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.403 | 20.076–21.029 | 47.52 | reference | — | — | — |
| literal-reflexivity | 32 | latest-published | 3.778 | 3.710–3.816 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | candidate | 4.008 | 3.911–4.234 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | latest-published | 5.045 | 4.830–5.133 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.155 | 4.036–4.713 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.915 | 22.684–23.284 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.390 | 6.970–8.385 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | latest-published | 6.127 | 6.076–6.202 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.397 | 48.681–54.353 | 47.53 | reference | — | — | — |
| literal-type | 128 | python-reference | 74.784 | 64.215–82.742 | 47.55 | reference | — | — | — |
| literal-type | 128 | candidate | 8.560 | 8.356–8.990 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | latest-published | 8.733 | 8.347–10.638 | 56.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 168.259 | 163.222–199.517 | 49.23 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.480 | 15.230–18.015 | 59.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | latest-published | 18.270 | 17.542–21.232 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | latest-published | 21.678 | 20.959–24.285 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | candidate | 20.055 | 19.704–20.665 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 231.123 | 212.850–280.311 | 49.52 | reference | — | — | — |
| literal-reflexivity | 1000 | python-reference | 334.366 | 311.183–385.000 | 51.33 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.088 | 26.427–28.580 | 62.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | latest-published | 28.218 | 27.745–28.976 | 62.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 430.674 | 409.035–501.066 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.324 | 37.828–46.151 | 63.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | latest-published | 37.846 | 36.581–38.553 | 63.27 | different | — | logical_inplace_owlrl_different | — |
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
- latest-published: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
