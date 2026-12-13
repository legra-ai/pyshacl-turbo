# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T21:45:45.224407+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `22c290661e4296b342142d337708d11370211ac8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 15.199 | 10.107–17.379 | 58.62 | equal | 4.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 73.388 | 63.766–99.363 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.267 | 19.981–34.303 | 54.80 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 24.739 | 21.573–34.562 | 59.12 | equal | 9.30× | — | — |
| pipeline_owlrl | 100 | python-reference | 230.131 | 205.610–279.220 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 40.823 | 33.310–48.607 | 56.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 282.656 | 236.889–357.006 | 107.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 914.675 | 681.242–972.064 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 71.687 | 60.683–81.422 | 64.22 | equal | 12.76× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1534.445 | 1414.181–1695.141 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 132.026 | 112.034–169.976 | 63.77 | equal | 11.62× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 346.444 | 294.375–477.549 | 116.09 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 33.463 | 30.274–46.036 | 47.72 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 6.137 | 5.625–7.489 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 51.188 | 39.603–59.534 | 47.53 | reference | — | — | — |
| literal-type | 32 | candidate | 7.424 | 6.024–10.236 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 63.335 | 55.486–91.524 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.532 | 7.365–13.341 | 56.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.883 | 9.458–11.044 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 137.863 | 107.349–176.994 | 47.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 25.300 | 19.203–26.081 | 59.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 192.397 | 180.114–213.552 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 292.094 | 282.021–346.012 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 24.652 | 22.659–32.245 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 443.014 | 371.699–522.678 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 48.288 | 31.727–62.374 | 62.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 504.431 | 460.710–637.759 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.279 | 40.686–53.559 | 63.30 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.21, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
