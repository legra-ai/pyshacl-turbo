# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T08:38:31.057809+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `11f5c6bc8c53c048e14ff3101ff109749c48cfd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.969 | 5.751–6.236 | 79.54 | equal | 8.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 48.508 | 48.056–50.618 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 15.572 | 15.447–18.595 | 53.57 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.033 | 13.833–14.937 | 80.26 | equal | 8.54× | — | — |
| pipeline_owlrl | 100 | python-reference | 119.817 | 118.139–122.244 | 55.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 24.553 | 23.190–25.838 | 53.61 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 159.912 | 150.383–247.599 | 81.96 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 505.502 | 491.196–582.172 | 61.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.750 | 43.581–46.224 | 83.63 | equal | 11.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 814.282 | 787.715–934.586 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 90.425 | 89.722–91.555 | 84.01 | equal | 9.01× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 223.448 | 206.678–278.621 | 88.29 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.933 | 17.791–17.993 | 52.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.397 | 3.315–3.915 | 77.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.737 | 20.390–21.030 | 86.36 | reference | — | — | — |
| literal-type | 32 | candidate | 3.707 | 3.650–3.844 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 42.527 | 41.648–44.040 | 120.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.719 | 5.616–5.894 | 136.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.183 | 7.018–8.570 | 231.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 51.704 | 51.331–52.004 | 231.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.653 | 14.479–15.116 | 342.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 141.371 | 138.563–170.585 | 342.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 181.570 | 178.720–217.587 | 656.46 | reference | — | — | — |
| literal-type | 512 | candidate | 20.285 | 20.076–20.320 | 656.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 279.106 | 277.147–363.228 | 1064.78 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 26.788 | 26.338–27.230 | 1064.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 347.173 | 345.427–357.941 | 1661.16 | reference | — | — | — |
| literal-type | 1000 | candidate | 37.873 | 37.489–38.728 | 1661.16 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.26, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
