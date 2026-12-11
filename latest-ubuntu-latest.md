# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-11T21:20:16.623773+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.938 | 7.719–8.188 | 79.77 | equal | 9.62× | — | — |
| pipeline_rdfs | 100 | python-reference | 76.341 | 75.931–80.429 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.665 | 22.460–26.589 | 54.25 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.669 | 18.520–19.157 | 80.12 | equal | 9.75× | — | — |
| pipeline_owlrl | 100 | python-reference | 182.049 | 180.581–186.566 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 34.256 | 34.059–37.382 | 54.17 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 234.026 | 228.756–315.222 | 82.44 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 801.620 | 786.009–920.164 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.415 | 56.307–59.308 | 83.58 | equal | 13.96× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1272.772 | 1256.008–1394.080 | 62.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 120.334 | 119.679–121.843 | 84.25 | equal | 10.58× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 306.846 | 299.306–387.297 | 88.80 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3175.646 | 3081.674–3247.511 | 400.68 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 23288.987 | 23151.532–23411.540 | 128.96 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 640.138 | 618.862–922.741 | 126.97 | equal | 36.38× | — | — |
| pipeline_owlrl | 10000 | python-reference | 12822.256 | 12491.981–12900.147 | 135.19 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1299.854 | 1261.999–1564.568 | 127.60 | equal | 9.86× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4582.261 | 4412.196–4794.605 | 459.58 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 26.837 | 26.318–29.792 | 169.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.526 | 4.465–4.612 | 169.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.084 | 5.045–5.154 | 202.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.843 | 30.344–31.132 | 202.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.458 | 7.409–7.505 | 241.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.923 | 64.427–67.430 | 241.16 | reference | — | — | — |
| literal-type | 128 | python-reference | 80.457 | 78.418–84.278 | 329.82 | reference | — | — | — |
| literal-type | 128 | candidate | 9.322 | 9.297–9.338 | 329.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 222.821 | 215.311–255.660 | 442.03 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.317 | 19.163–20.307 | 442.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 296.741 | 292.311–325.807 | 754.18 | reference | — | — | — |
| literal-type | 512 | candidate | 26.605 | 26.519–29.754 | 754.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 36.186 | 35.389–38.523 | 1159.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 421.007 | 409.842–484.300 | 1159.93 | reference | — | — | — |
| literal-type | 1000 | candidate | 49.924 | 49.260–52.997 | 1754.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 557.502 | 550.687–581.535 | 1754.21 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
