# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T01:12:57.900035+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.095 | 5.918–8.810 | 79.59 | equal | 8.39× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.119 | 50.403–53.495 | 55.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 15.946 | 15.745–18.934 | 54.09 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.916 | 14.421–15.728 | 80.21 | equal | 8.30× | — | — |
| pipeline_owlrl | 100 | python-reference | 123.757 | 122.364–125.307 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 25.324 | 24.357–44.102 | 54.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 162.623 | 158.617–268.872 | 82.44 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 522.947 | 514.936–627.335 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.910 | 42.881–45.575 | 83.58 | equal | 11.91× | — | — |
| pipeline_owlrl | 1000 | python-reference | 832.343 | 807.890–933.696 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.017 | 93.327–98.302 | 84.06 | equal | 8.85× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 227.592 | 217.616–290.804 | 88.73 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.957 | 17.661–19.066 | 52.28 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.427 | 3.359–3.518 | 77.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.040 | 20.706–22.030 | 86.16 | reference | — | — | — |
| literal-type | 32 | candidate | 3.865 | 3.774–3.967 | 95.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.356 | 42.936–43.993 | 120.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.681 | 5.580–7.399 | 136.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.120 | 7.048–7.630 | 231.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 55.535 | 54.930–56.530 | 231.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.439 | 15.319–15.740 | 342.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 149.391 | 148.211–188.246 | 342.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 195.336 | 193.260–236.755 | 656.54 | reference | — | — | — |
| literal-type | 512 | candidate | 21.293 | 20.880–28.319 | 656.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 288.277 | 286.562–390.574 | 1064.83 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.102 | 27.730–28.428 | 1064.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 371.700 | 364.593–372.965 | 1661.21 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.271 | 38.691–39.783 | 1661.21 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
