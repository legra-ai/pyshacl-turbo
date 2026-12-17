# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T05:49:00.862345+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `5794e835293ad03489a5cf6ac459e40869e25533`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.611 | 8.953–13.136 | 59.16 | equal | 7.27× | — | — |
| pipeline_rdfs | 100 | python-reference | 77.119 | 70.039–85.203 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.216 | 19.537–23.337 | 54.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.689 | 16.290–18.988 | 59.64 | equal | 8.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 144.011 | 141.905–152.838 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.232 | 30.070–48.323 | 56.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 269.354 | 192.995–319.297 | 106.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 681.018 | 651.740–903.306 | 64.86 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.770 | 48.375–51.731 | 64.92 | equal | 13.68× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1138.133 | 1026.712–1503.765 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 97.024 | 93.418–130.645 | 64.27 | equal | 11.73× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 273.313 | 262.312–355.756 | 116.69 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.962 | 21.801–35.988 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.452 | 4.199–6.908 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.611 | 24.624–40.368 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 4.926 | 4.809–5.142 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.841 | 51.168–53.465 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.894 | 6.778–7.029 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.896 | 8.492–13.360 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 88.301 | 77.457–93.820 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.634 | 17.170–19.357 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 179.767 | 175.219–206.988 | 49.16 | reference | — | — | — |
| literal-type | 512 | python-reference | 279.968 | 248.102–325.232 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 22.656 | 22.012–23.614 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 416.814 | 341.028–488.719 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.976 | 29.003–33.012 | 62.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 520.446 | 494.598–618.452 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.033 | 41.019–51.953 | 63.36 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.29, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
