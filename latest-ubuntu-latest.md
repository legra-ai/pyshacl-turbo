# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T07:32:51.927402+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `0d767ccf2744a888e2f0f9913b039c754426b722`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.466 | 6.433–6.729 | 79.40 | equal | 8.04× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.975 | 50.562–56.705 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 17.805 | 17.141–23.531 | 54.09 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.333 | 14.144–17.288 | 80.16 | equal | 7.67× | — | — |
| pipeline_owlrl | 100 | python-reference | 117.561 | 114.952–122.324 | 55.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 26.574 | 25.753–29.510 | 54.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 182.699 | 167.312–310.084 | 82.54 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 544.584 | 542.279–698.045 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.076 | 44.787–78.182 | 83.62 | equal | 11.33× | — | — |
| pipeline_owlrl | 1000 | python-reference | 879.545 | 866.139–1076.976 | 62.10 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.013 | 92.686–98.169 | 83.96 | equal | 9.36× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 227.247 | 218.931–299.402 | 88.79 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.812 | 17.551–17.923 | 52.38 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.468 | 3.396–3.885 | 76.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.085 | 20.748–21.694 | 86.38 | reference | — | — | — |
| literal-type | 32 | candidate | 3.878 | 3.741–3.943 | 95.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.093 | 42.423–43.828 | 120.88 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.838 | 5.730–6.048 | 136.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.333 | 7.090–7.592 | 231.87 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 54.467 | 53.710–54.696 | 231.87 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.472 | 15.095–15.809 | 342.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 146.488 | 144.720–195.988 | 342.61 | reference | — | — | — |
| literal-type | 512 | python-reference | 188.989 | 185.435–231.342 | 657.02 | reference | — | — | — |
| literal-type | 512 | candidate | 21.365 | 21.051–22.469 | 657.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 278.293 | 271.978–373.970 | 1065.37 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.926 | 26.745–28.220 | 1065.37 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 366.445 | 354.472–405.347 | 1656.58 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.344 | 38.441–58.668 | 1656.58 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.30, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
