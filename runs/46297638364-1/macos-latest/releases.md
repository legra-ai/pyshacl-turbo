# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-29T19:17:19.892469+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `cff9ede205bf15ddbdd585ec63f2de04df6a3f9a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.494 | 6.349–8.610 | 58.48 | equal | 8.93× | — | — |
| pipeline_rdfs | 100 | python-reference | 57.999 | 56.458–60.067 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.332 | 20.498–24.569 | 54.52 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.596 | 14.566–19.712 | 58.98 | equal | 9.46× | — | — |
| pipeline_owlrl | 100 | python-reference | 156.919 | 147.746–175.232 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.038 | 29.924–34.705 | 56.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 179.917 | 166.972–223.897 | 109.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 646.503 | 599.294–686.673 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.138 | 43.043–60.925 | 64.25 | equal | 12.89× | — | — |
| pipeline_owlrl | 1000 | python-reference | 973.906 | 930.795–1033.748 | 65.97 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 85.774 | 84.662–88.282 | 63.34 | equal | 11.35× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.394 | 240.358–340.053 | 120.39 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.753 | 20.634–26.846 | 47.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.031 | 3.926–4.169 | 56.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.828 | 23.368–26.284 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 4.442 | 4.280–4.560 | 56.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.410 | 50.263–55.017 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.342 | 6.189–6.643 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.611 | 8.335–13.845 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.703 | 62.702–72.098 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.807 | 15.384–17.652 | 59.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 173.962 | 170.945–192.398 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 217.169 | 215.920–263.683 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 20.523 | 20.100–22.242 | 59.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 366.754 | 324.516–389.966 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 26.227 | 25.836–26.650 | 62.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 417.482 | 414.603–423.289 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 36.045 | 35.647–38.321 | 62.86 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
