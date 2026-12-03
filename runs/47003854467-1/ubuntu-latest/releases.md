# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-03T00:44:18.905866+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `9b3f51885443bc0d9d6d4274c704eec274833587`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.498 | 6.347–6.736 | 79.99 | equal | 7.93× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.555 | 50.022–53.273 | 55.65 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 17.333 | 16.806–21.688 | 55.02 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.463 | 15.276–15.515 | 80.83 | equal | 7.82× | — | — |
| pipeline_owlrl | 100 | python-reference | 120.931 | 116.560–121.948 | 56.00 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 26.766 | 25.694–54.248 | 55.17 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 169.033 | 164.739–286.047 | 83.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 547.969 | 527.482–692.601 | 61.13 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.045 | 41.032–45.614 | 83.96 | equal | 12.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 856.234 | 826.941–983.072 | 62.22 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 91.466 | 90.452–92.116 | 84.56 | equal | 9.36× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 239.047 | 228.710–333.124 | 90.05 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.360 | 17.306–19.692 | 52.44 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.345 | 3.285–3.394 | 77.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 19.837 | 19.723–20.042 | 86.31 | reference | — | — | — |
| literal-type | 32 | candidate | 3.760 | 3.717–3.897 | 95.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.875 | 41.715–43.684 | 120.81 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.874 | 5.691–6.130 | 120.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.146 | 7.077–7.199 | 229.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 52.707 | 52.229–54.372 | 229.17 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.985 | 14.805–16.017 | 340.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 145.206 | 144.269–197.708 | 340.45 | reference | — | — | — |
| literal-type | 512 | python-reference | 205.404 | 193.580–257.971 | 656.60 | reference | — | — | — |
| literal-type | 512 | candidate | 20.628 | 20.238–21.370 | 656.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 282.394 | 276.889–392.424 | 1064.94 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.164 | 26.461–28.001 | 1064.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 369.534 | 362.140–375.058 | 1660.42 | reference | — | — | — |
| literal-type | 1000 | candidate | 37.583 | 37.278–59.260 | 1660.42 | different | — | logical_inplace_owlrl_different | — |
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
