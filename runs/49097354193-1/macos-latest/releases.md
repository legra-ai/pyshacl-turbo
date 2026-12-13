# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T10:44:11.001867+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9b1115c086c195f709bbe6dd025fe2f2469dccaf`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.775 | 9.604–15.430 | 58.88 | equal | 6.21× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.962 | 62.076–101.579 | 59.36 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.994 | 19.995–23.210 | 54.81 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.866 | 15.387–16.728 | 59.31 | equal | 11.51× | — | — |
| pipeline_owlrl | 100 | python-reference | 182.690 | 155.358–245.646 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.546 | 31.064–52.370 | 56.94 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 215.136 | 193.719–300.127 | 108.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 680.209 | 640.926–1065.926 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.774 | 48.306–58.425 | 64.45 | equal | 13.14× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1199.093 | 1036.103–1282.975 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 100.332 | 92.679–121.016 | 63.81 | equal | 11.95× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 268.915 | 255.779–317.562 | 119.83 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.987 | 20.641–21.565 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.104 | 4.016–4.281 | 56.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.469 | 25.991–42.628 | 47.66 | reference | — | — | — |
| literal-type | 32 | candidate | 5.293 | 4.992–5.494 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.143 | 52.873–55.244 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.331 | 7.792–16.376 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.911 | 8.789–14.802 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 83.172 | 75.068–89.662 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.435 | 17.114–30.931 | 59.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 290.253 | 249.557–367.690 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 363.891 | 318.732–389.677 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 40.645 | 31.207–46.838 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 485.898 | 389.726–699.871 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.472 | 30.252–43.326 | 62.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 552.751 | 531.411–598.955 | 52.08 | reference | — | — | — |
| literal-type | 1000 | candidate | 48.170 | 40.218–66.167 | 63.03 | different | — | logical_inplace_owlrl_different | — |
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
