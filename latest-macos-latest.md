# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-03T00:56:50.638244+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `9b3f51885443bc0d9d6d4274c704eec274833587`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.481 | 6.957–15.058 | 58.66 | equal | 10.50× | — | — |
| pipeline_rdfs | 100 | python-reference | 78.546 | 66.662–100.073 | 59.33 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 34.527 | 21.842–51.118 | 54.70 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 27.802 | 19.650–32.897 | 59.12 | equal | 7.06× | — | — |
| pipeline_owlrl | 100 | python-reference | 196.340 | 158.364–316.148 | 59.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.457 | 35.014–48.289 | 56.91 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 258.420 | 221.941–322.192 | 110.33 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 773.460 | 691.353–869.847 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 67.599 | 53.630–79.049 | 64.22 | equal | 11.44× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1274.796 | 1132.901–1378.140 | 65.86 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 114.509 | 96.394–147.493 | 63.41 | equal | 11.13× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 314.767 | 275.934–356.065 | 119.86 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.321 | 26.371–32.890 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.772 | 3.768–6.449 | 56.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.543 | 24.997–35.785 | 47.53 | reference | — | — | — |
| literal-type | 32 | candidate | 5.732 | 4.873–6.876 | 56.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.173 | 67.568–97.910 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.951 | 7.129–21.054 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 13.864 | 9.725–16.546 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.827 | 64.032–82.595 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.691 | 16.189–29.923 | 59.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 209.336 | 191.065–240.539 | 49.16 | reference | — | — | — |
| literal-type | 512 | python-reference | 294.812 | 232.606–331.264 | 49.45 | reference | — | — | — |
| literal-type | 512 | candidate | 24.387 | 22.019–29.734 | 59.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 407.327 | 363.825–450.735 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.469 | 31.718–54.386 | 62.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 573.686 | 488.387–666.356 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.855 | 41.058–60.214 | 62.92 | different | — | logical_inplace_owlrl_different | — |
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
