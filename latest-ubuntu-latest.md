# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T10:40:07.722183+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `9b1115c086c195f709bbe6dd025fe2f2469dccaf`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.470 | 9.336–9.888 | 79.68 | equal | 9.84× | — | — |
| pipeline_rdfs | 100 | python-reference | 93.220 | 92.900–97.964 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.624 | 27.196–32.280 | 54.26 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.618 | 22.289–22.839 | 80.34 | equal | 9.47× | — | — |
| pipeline_owlrl | 100 | python-reference | 214.090 | 212.696–219.576 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.290 | 41.523–45.769 | 54.33 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 280.396 | 273.447–378.716 | 82.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 956.057 | 948.500–1048.601 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 67.711 | 66.591–69.706 | 83.66 | equal | 14.12× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1507.159 | 1498.707–1650.981 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 142.661 | 142.208–144.207 | 84.09 | equal | 10.56× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 369.353 | 362.697–450.212 | 88.87 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.901 | 30.889–32.361 | 52.31 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.353 | 5.288–5.517 | 77.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.340 | 36.854–37.951 | 86.31 | reference | — | — | — |
| literal-type | 32 | candidate | 6.079 | 6.009–6.144 | 95.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.844 | 77.640–80.616 | 120.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.081 | 8.904–9.139 | 136.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.084 | 10.919–11.275 | 231.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 98.155 | 97.268–99.814 | 231.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.991 | 22.720–23.570 | 342.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 264.746 | 260.237–300.229 | 342.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 338.126 | 335.573–396.126 | 656.56 | reference | — | — | — |
| literal-type | 512 | candidate | 31.533 | 31.371–31.676 | 656.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 510.219 | 501.302–579.776 | 1065.00 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 42.093 | 41.383–42.480 | 1065.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 654.347 | 647.978–660.724 | 1661.27 | reference | — | — | — |
| literal-type | 1000 | candidate | 59.009 | 58.637–60.538 | 1661.27 | different | — | logical_inplace_owlrl_different | — |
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
