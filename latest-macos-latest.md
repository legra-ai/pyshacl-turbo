# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T10:25:10.964929+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `f9970cc774152621b44ea000134c31ee3fb9b3ed`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.330 | 7.440–16.626 | 58.58 | equal | 6.92× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.528 | 58.511–78.358 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 29.692 | 22.668–34.343 | 54.81 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.075 | 17.011–25.393 | 59.11 | equal | 8.71× | — | — |
| pipeline_owlrl | 100 | python-reference | 157.492 | 146.894–193.619 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 49.230 | 38.515–70.309 | 56.86 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 250.388 | 205.787–385.017 | 109.78 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 765.812 | 689.216–939.921 | 65.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 62.722 | 53.011–77.263 | 64.39 | equal | 12.21× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1226.601 | 1127.104–1604.570 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 120.170 | 102.233–148.119 | 63.70 | equal | 10.21× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 281.082 | 254.409–364.859 | 118.95 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.755 | 22.244–31.369 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.935 | 4.480–5.605 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.535 | 29.175–57.737 | 47.50 | reference | — | — | — |
| literal-type | 32 | candidate | 6.034 | 4.775–10.716 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.505 | 53.953–64.081 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.388 | 6.930–13.322 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.518 | 8.618–12.968 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 80.753 | 75.610–84.405 | 47.55 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.257 | 15.800–22.353 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 193.384 | 187.886–225.644 | 49.17 | reference | — | — | — |
| literal-type | 512 | python-reference | 285.413 | 233.590–418.889 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 23.968 | 21.052–37.596 | 59.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 376.727 | 354.200–532.988 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.203 | 30.174–41.886 | 62.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 651.042 | 566.516–701.258 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 51.354 | 46.486–63.085 | 63.08 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.22, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
