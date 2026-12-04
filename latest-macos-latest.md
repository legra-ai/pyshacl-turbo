# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T05:18:41.442050+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `32fe86ac5d83350e9a394d49cf1ee4ed3fe545d9`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.463 | 6.291–8.389 | 58.78 | equal | 8.69× | — | — |
| pipeline_rdfs | 100 | python-reference | 56.174 | 55.737–61.308 | 59.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.043 | 18.765–21.847 | 54.53 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.544 | 14.323–15.033 | 59.22 | equal | 12.53× | — | — |
| pipeline_owlrl | 100 | python-reference | 182.211 | 150.353–196.545 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 28.706 | 27.466–35.075 | 56.66 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 186.655 | 168.136–242.627 | 106.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 634.848 | 594.565–751.694 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 46.542 | 43.437–48.115 | 64.44 | equal | 13.64× | — | — |
| pipeline_owlrl | 1000 | python-reference | 966.887 | 937.863–1149.493 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 82.384 | 81.146–87.344 | 63.53 | equal | 11.74× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 247.147 | 229.544–299.407 | 116.83 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.181 | 19.978–21.091 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.449 | 4.258–6.264 | 56.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.540 | 23.087–24.068 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 4.260 | 4.140–4.879 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.797 | 49.005–50.906 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.161 | 6.056–6.504 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.550 | 7.412–9.249 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 61.607 | 60.396–71.145 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.350 | 16.153–24.686 | 59.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 167.906 | 163.110–190.685 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 226.672 | 212.312–244.924 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 20.334 | 20.094–21.075 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 352.565 | 328.406–400.866 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 26.412 | 26.152–26.904 | 62.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 421.466 | 414.755–494.836 | 52.08 | reference | — | — | — |
| literal-type | 1000 | candidate | 38.209 | 36.476–41.174 | 63.14 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.15, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
