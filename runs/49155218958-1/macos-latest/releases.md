# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T20:29:26.981736+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `22c290661e4296b342142d337708d11370211ac8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.509 | 7.519–14.061 | 58.72 | equal | 8.09× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.870 | 63.388–96.692 | 59.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.911 | 19.430–23.348 | 54.81 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.096 | 16.511–18.649 | 59.28 | equal | 9.55× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.349 | 148.738–199.780 | 59.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.059 | 28.236–37.933 | 56.97 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 181.316 | 170.944–260.293 | 110.27 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 767.136 | 596.593–913.598 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.947 | 49.664–61.340 | 64.19 | equal | 13.47× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1132.637 | 1030.353–1245.287 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 87.235 | 85.097–111.273 | 63.73 | equal | 12.98× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 270.974 | 241.098–293.499 | 119.58 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.706 | 19.994–24.927 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.912 | 3.646–6.007 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.230 | 23.559–26.851 | 47.72 | reference | — | — | — |
| literal-type | 32 | candidate | 4.328 | 3.991–5.340 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.065 | 48.218–53.767 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.931 | 5.865–7.874 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.887 | 7.901–16.855 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 81.272 | 76.738–105.107 | 47.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.169 | 14.948–18.677 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 183.703 | 172.436–214.281 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 229.975 | 226.013–265.032 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 21.544 | 21.018–28.336 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 434.082 | 359.738–510.572 | 51.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.178 | 27.288–29.550 | 62.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 478.977 | 440.747–540.362 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.652 | 34.653–43.408 | 63.19 | different | — | logical_inplace_owlrl_different | — |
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
