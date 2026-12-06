# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T19:56:36.114033+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `8587824d63a8b2b7650983f0115b4b66f5d9189b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.382 | 8.155–8.449 | 79.83 | equal | 8.50× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.244 | 70.519–75.185 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.291 | 22.625–29.796 | 54.24 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.192 | 16.957–17.489 | 80.47 | equal | 9.84× | — | — |
| pipeline_owlrl | 100 | python-reference | 169.224 | 167.361–172.548 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.135 | 34.209–39.143 | 54.20 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 236.112 | 226.590–368.383 | 82.55 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 753.357 | 738.183–882.673 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.736 | 56.856–59.075 | 83.80 | equal | 13.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1172.680 | 1156.975–1320.390 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 111.328 | 108.622–116.363 | 84.36 | equal | 10.53× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 331.646 | 317.317–445.354 | 88.79 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.901 | 24.606–25.324 | 52.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.269 | 4.203–4.314 | 77.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.387 | 28.092–28.975 | 86.36 | reference | — | — | — |
| literal-type | 32 | candidate | 4.686 | 4.644–4.829 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.997 | 61.690–64.116 | 120.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.996 | 6.938–7.080 | 136.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.790 | 8.497–8.932 | 231.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.802 | 74.637–98.481 | 231.63 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.262 | 17.954–18.592 | 342.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.971 | 199.233–267.577 | 342.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 264.725 | 261.818–313.694 | 656.57 | reference | — | — | — |
| literal-type | 512 | candidate | 24.647 | 24.016–29.894 | 656.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 387.016 | 382.545–500.660 | 1064.78 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.819 | 32.060–34.212 | 1064.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 506.332 | 496.207–514.595 | 1656.21 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.550 | 45.147–46.225 | 1656.21 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.17, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
