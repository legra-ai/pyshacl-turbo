# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T03:06:30.168363+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `4fa9a94c4aedce529b9bce12047c02fe13261576`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.886 | 6.588–7.479 | 58.55 | equal | 9.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.725 | 64.583–72.490 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.912 | 17.850–24.009 | 54.62 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.652 | 17.106–25.087 | 59.12 | equal | 6.32× | — | — |
| pipeline_owlrl | 100 | python-reference | 143.069 | 131.948–155.080 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 28.563 | 26.263–31.441 | 56.94 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 197.884 | 165.969–287.070 | 109.80 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 607.988 | 573.615–746.991 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.708 | 55.166–61.166 | 64.33 | equal | 10.54× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1466.818 | 1312.955–1727.605 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 115.462 | 94.975–182.249 | 63.62 | equal | 12.70× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 302.602 | 274.257–429.297 | 119.92 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.910 | 21.705–28.215 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.034 | 4.760–6.322 | 56.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.466 | 22.585–29.844 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 4.991 | 4.946–5.233 | 56.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 73.833 | 66.416–86.749 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.660 | 7.271–11.840 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.787 | 7.483–14.356 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.847 | 60.515–93.608 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.956 | 14.902–22.325 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.690 | 171.387–220.968 | 49.38 | reference | — | — | — |
| literal-type | 512 | python-reference | 264.911 | 233.908–303.741 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 24.185 | 19.880–33.011 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 335.951 | 310.235–379.612 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.010 | 26.430–34.038 | 62.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 604.873 | 503.362–665.615 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 62.111 | 47.811–75.543 | 63.00 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.14, rdflib-turbo 0.2.0a54

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
