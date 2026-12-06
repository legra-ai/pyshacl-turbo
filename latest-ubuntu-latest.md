# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T13:27:44.508889+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `48c1218b8bdb96bde9c20c0d91c505f6a605f061`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.241 | 7.897–8.756 | 79.82 | equal | 10.24× | — | — |
| pipeline_rdfs | 100 | python-reference | 84.400 | 80.316–90.382 | 55.46 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 24.843 | 23.384–28.367 | 54.21 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.928 | 19.190–20.692 | 80.43 | equal | 9.90× | — | — |
| pipeline_owlrl | 100 | python-reference | 197.338 | 194.615–212.900 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.040 | 35.960–41.239 | 54.34 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 250.448 | 241.860–327.983 | 82.58 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 863.959 | 842.958–941.093 | 61.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.847 | 60.383–66.062 | 83.81 | equal | 14.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1386.591 | 1375.527–1481.620 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 131.913 | 131.113–142.282 | 84.32 | equal | 10.51× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 338.011 | 322.203–398.548 | 88.91 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 28.944 | 28.674–29.695 | 52.57 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.103 | 5.015–5.260 | 77.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.677 | 33.906–36.989 | 86.44 | reference | — | — | — |
| literal-type | 32 | candidate | 5.634 | 5.256–5.996 | 95.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 73.734 | 72.455–77.248 | 120.82 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.175 | 7.997–8.780 | 136.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.855 | 9.445–10.493 | 231.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 89.845 | 87.844–91.281 | 231.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.303 | 19.935–21.991 | 342.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 247.423 | 242.332–284.730 | 342.48 | reference | — | — | — |
| literal-type | 512 | python-reference | 327.832 | 319.111–358.902 | 656.72 | reference | — | — | — |
| literal-type | 512 | candidate | 29.259 | 28.240–29.591 | 656.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 463.478 | 451.276–508.562 | 1064.97 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 37.846 | 36.806–38.659 | 1064.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 597.511 | 589.814–617.489 | 1656.41 | reference | — | — | — |
| literal-type | 1000 | candidate | 57.268 | 51.932–58.514 | 1656.41 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
