# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T11:34:22.724009+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9b1115c086c195f709bbe6dd025fe2f2469dccaf`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.142 | 7.027–7.818 | 58.89 | equal | 7.70× | — | — |
| pipeline_rdfs | 100 | python-reference | 54.996 | 53.986–57.433 | 59.58 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 17.112 | 16.791–19.473 | 54.59 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.699 | 13.551–13.784 | 59.30 | equal | 9.55× | — | — |
| pipeline_owlrl | 100 | python-reference | 130.829 | 128.857–132.925 | 59.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.037 | 31.895–38.075 | 56.78 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 173.275 | 161.498–216.457 | 107.06 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 566.184 | 560.129–737.515 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.864 | 41.024–42.941 | 64.39 | equal | 13.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 947.496 | 898.301–1205.151 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 79.995 | 78.645–112.147 | 63.97 | equal | 11.84× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 224.553 | 218.851–265.018 | 116.06 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.479 | 19.447–21.616 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.601 | 3.578–3.757 | 56.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.138 | 21.830–22.773 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 3.989 | 3.943–4.034 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.293 | 59.979–79.143 | 47.80 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.829 | 5.714–7.248 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.206 | 7.055–7.626 | 56.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 58.715 | 57.872–61.342 | 47.78 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.588 | 14.391–18.572 | 59.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 158.217 | 156.128–180.407 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 230.474 | 206.220–250.333 | 49.69 | reference | — | — | — |
| literal-type | 512 | candidate | 19.357 | 19.107–20.221 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 303.007 | 293.607–350.789 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 25.333 | 25.136–25.714 | 62.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 431.249 | 392.595–461.364 | 52.19 | reference | — | — | — |
| literal-type | 1000 | candidate | 34.039 | 33.889–34.195 | 63.14 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.20, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
