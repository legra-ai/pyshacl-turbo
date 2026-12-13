# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T11:27:16.367319+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `9b1115c086c195f709bbe6dd025fe2f2469dccaf`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.146 | 7.063–7.280 | 79.78 | equal | 9.79× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.996 | 69.201–73.391 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.492 | 20.170–25.427 | 54.22 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.120 | 15.638–16.459 | 80.15 | equal | 9.76× | — | — |
| pipeline_owlrl | 100 | python-reference | 157.345 | 155.048–158.970 | 55.74 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.323 | 31.630–49.535 | 54.18 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 234.133 | 210.548–311.941 | 82.61 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 795.863 | 740.948–835.290 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.989 | 50.951–57.698 | 83.64 | equal | 15.31× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1122.262 | 1099.241–1226.931 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 105.227 | 103.301–106.200 | 84.34 | equal | 10.67× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 292.302 | 289.157–371.888 | 88.95 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.204 | 22.898–23.270 | 52.46 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.211 | 3.915–4.752 | 77.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 31.006 | 28.217–36.012 | 86.46 | reference | — | — | — |
| literal-type | 32 | candidate | 5.018 | 4.869–7.969 | 95.96 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.232 | 57.435–75.522 | 120.83 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.518 | 6.457–7.637 | 136.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.934 | 8.692–9.074 | 231.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.342 | 69.139–70.778 | 231.79 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.862 | 16.674–17.232 | 342.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.689 | 189.741–273.821 | 342.59 | reference | — | — | — |
| literal-type | 512 | python-reference | 248.993 | 242.992–281.099 | 656.75 | reference | — | — | — |
| literal-type | 512 | candidate | 22.528 | 22.233–23.166 | 656.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.269 | 367.271–448.047 | 1065.07 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.471 | 30.727–34.178 | 1065.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 486.335 | 473.613–525.355 | 1661.43 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.796 | 43.687–45.095 | 1661.43 | different | — | logical_inplace_owlrl_different | — |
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
