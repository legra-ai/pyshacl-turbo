# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T02:01:17.147579+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `d3067a65a781320c92c500c14a6e7a263e5c80a6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.675 | 5.486–12.556 | 79.85 | equal | 8.55× | — | — |
| pipeline_rdfs | 100 | python-reference | 48.538 | 47.956–50.859 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 14.835 | 14.700–17.633 | 54.01 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.062 | 13.857–18.599 | 80.50 | equal | 8.26× | — | — |
| pipeline_owlrl | 100 | python-reference | 116.221 | 115.548–169.557 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 23.797 | 22.831–25.143 | 54.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 153.108 | 148.374–237.892 | 82.54 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 509.978 | 490.576–595.322 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.605 | 41.089–41.987 | 83.80 | equal | 12.26× | — | — |
| pipeline_owlrl | 1000 | python-reference | 803.683 | 786.130–875.846 | 62.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 91.112 | 90.486–91.524 | 84.45 | equal | 8.82× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 204.720 | 201.071–269.588 | 88.87 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.191 | 17.138–17.567 | 52.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.264 | 3.253–3.465 | 77.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.587 | 20.046–21.195 | 86.29 | reference | — | — | — |
| literal-type | 32 | candidate | 3.690 | 3.622–3.706 | 95.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.315 | 42.920–44.071 | 120.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.815 | 5.729–6.323 | 136.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.316 | 7.188–7.693 | 231.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 54.389 | 53.692–54.740 | 231.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.468 | 14.948–16.670 | 342.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 142.489 | 139.144–182.083 | 342.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 184.325 | 179.208–222.940 | 656.44 | reference | — | — | — |
| literal-type | 512 | candidate | 21.535 | 20.760–22.190 | 656.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 266.663 | 261.851–346.099 | 1064.90 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.602 | 27.065–29.008 | 1064.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 352.282 | 345.080–359.144 | 1656.27 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.896 | 43.145–45.424 | 1656.27 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.18, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
