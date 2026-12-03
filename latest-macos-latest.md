# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-03T01:35:25.895115+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `9b3f51885443bc0d9d6d4274c704eec274833587`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.456 | 8.558–15.041 | 58.58 | equal | 6.04× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.175 | 60.058–75.498 | 59.22 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.399 | 19.599–32.187 | 54.80 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.622 | 18.890–26.887 | 59.02 | equal | 9.32× | — | — |
| pipeline_owlrl | 100 | python-reference | 210.809 | 168.612–250.254 | 59.47 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 29.915 | 29.056–35.759 | 56.86 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 229.953 | 194.504–320.860 | 110.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 802.044 | 672.823–1037.694 | 64.72 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.787 | 52.675–95.263 | 64.27 | equal | 13.19× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1200.560 | 1052.371–1704.170 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 91.618 | 89.401–109.304 | 63.66 | equal | 13.10× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 300.182 | 295.729–395.973 | 119.81 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.358 | 21.230–25.168 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.527 | 4.151–5.169 | 56.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.472 | 24.173–26.029 | 47.48 | reference | — | — | — |
| literal-type | 32 | candidate | 5.812 | 5.444–7.718 | 55.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 62.675 | 57.646–74.863 | 47.42 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.651 | 6.976–8.629 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.281 | 8.000–9.144 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.668 | 64.603–80.090 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.320 | 18.473–24.359 | 58.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 226.139 | 211.692–861.376 | 49.11 | reference | — | — | — |
| literal-type | 512 | python-reference | 278.835 | 266.538–452.541 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 22.550 | 21.767–28.766 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 460.893 | 398.458–587.863 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.386 | 28.877–49.368 | 62.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 511.381 | 455.924–576.802 | 51.89 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.312 | 38.913–43.713 | 62.75 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.14, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
