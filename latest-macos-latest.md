# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-05T13:52:21.352589+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `591fd9ef475a2c85ddd01bf0c686563dd428dda8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.331 | 9.672–13.692 | 58.78 | equal | 5.57× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.091 | 61.582–63.879 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 24.738 | 20.635–36.199 | 54.62 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.290 | 15.742–25.460 | 59.33 | equal | 7.61× | — | — |
| pipeline_owlrl | 100 | python-reference | 146.829 | 143.174–150.280 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.874 | 30.419–37.299 | 56.83 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 202.238 | 188.216–267.963 | 109.78 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 667.249 | 649.023–704.245 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.538 | 49.991–64.549 | 64.42 | equal | 13.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1129.959 | 1015.287–1468.252 | 66.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.828 | 90.861–154.828 | 63.86 | equal | 11.92× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 292.340 | 273.072–340.549 | 117.75 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3665.557 | 3193.675–4227.065 | 678.36 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 25863.145 | 24690.353–26649.532 | 140.62 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 564.714 | 518.333–675.503 | 128.91 | equal | 45.80× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11041.641 | 10830.961–11565.083 | 149.69 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1113.052 | 1020.424–1395.156 | 121.75 | equal | 9.92× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5514.042 | 4965.533–5654.110 | 768.02 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.117 | 21.451–28.865 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.349 | 4.223–6.033 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.827 | 4.744–10.325 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.464 | 24.516–28.416 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.252 | 6.770–11.699 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.225 | 52.786–73.691 | 47.64 | reference | — | — | — |
| literal-type | 128 | python-reference | 105.015 | 67.044–110.516 | 47.56 | reference | — | — | — |
| literal-type | 128 | candidate | 9.485 | 8.311–11.129 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 185.468 | 181.104–224.176 | 49.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.961 | 16.904–18.631 | 59.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 263.723 | 247.208–288.619 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 22.430 | 21.744–24.247 | 59.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 33.874 | 30.101–40.525 | 62.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 393.344 | 356.886–484.054 | 51.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.355 | 39.537–54.771 | 63.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 444.788 | 435.353–538.648 | 51.97 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
