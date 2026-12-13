# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T20:20:07.271997+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `22c290661e4296b342142d337708d11370211ac8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.893 | 7.510–8.061 | 79.81 | equal | 9.09× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.718 | 71.136–75.564 | 55.70 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.451 | 21.043–25.509 | 54.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.909 | 17.810–18.287 | 80.50 | equal | 9.22× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.034 | 163.797–168.992 | 55.98 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.074 | 32.478–36.650 | 54.41 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 222.392 | 216.638–311.544 | 82.60 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 743.499 | 733.625–818.057 | 61.15 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.473 | 52.384–53.981 | 83.80 | equal | 13.90× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1188.899 | 1172.357–1281.416 | 62.29 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.107 | 107.900–111.045 | 84.51 | equal | 10.90× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 296.799 | 290.964–366.000 | 89.07 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.667 | 24.374–25.151 | 52.40 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.026 | 3.986–4.073 | 77.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.801 | 28.226–29.280 | 86.52 | reference | — | — | — |
| literal-type | 32 | candidate | 4.701 | 4.531–5.147 | 96.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.309 | 59.340–61.282 | 120.90 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.284 | 7.060–7.801 | 136.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.764 | 8.421–8.877 | 231.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.083 | 73.726–76.069 | 231.80 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.933 | 17.499–18.246 | 342.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.736 | 204.836–247.569 | 342.64 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.340 | 257.932–301.164 | 656.68 | reference | — | — | — |
| literal-type | 512 | candidate | 24.045 | 23.657–24.210 | 656.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 402.116 | 396.623–477.392 | 1065.11 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.589 | 32.270–33.067 | 1065.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 503.672 | 498.746–518.176 | 1661.45 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.398 | 44.905–45.955 | 1661.45 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.21, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
