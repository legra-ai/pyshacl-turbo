# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-30T14:52:17.407306+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `684e1b6c6e4c1fc15d2e6ba1eedeea0648d077c5`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.552 | 7.352–7.801 | 80.11 | equal | 9.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.962 | 67.909–71.046 | 55.68 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.973 | 21.632–26.095 | 54.07 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.771 | 16.453–17.119 | 80.88 | equal | 9.67× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.250 | 161.553–165.873 | 55.95 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.721 | 33.411–37.046 | 54.16 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 222.250 | 214.657–325.243 | 82.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 720.677 | 711.532–814.931 | 61.17 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 55.086 | 53.715–55.421 | 83.99 | equal | 13.08× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1141.621 | 1129.121–1267.487 | 62.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 103.925 | 102.594–104.821 | 84.80 | equal | 10.99× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 301.862 | 297.077–382.810 | 88.89 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.572 | 24.333–25.821 | 52.46 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.144 | 4.025–4.215 | 77.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.400 | 27.675–29.187 | 86.34 | reference | — | — | — |
| literal-type | 32 | candidate | 4.534 | 4.484–4.637 | 95.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.243 | 58.616–61.030 | 120.71 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.786 | 6.683–6.873 | 120.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.345 | 8.245–8.543 | 229.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.531 | 72.845–74.795 | 229.11 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.824 | 17.460–18.075 | 340.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.200 | 201.908–240.251 | 340.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 276.589 | 270.227–316.328 | 656.39 | reference | — | — | — |
| literal-type | 512 | candidate | 24.095 | 23.647–24.301 | 656.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.727 | 380.546–492.791 | 1064.74 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.108 | 31.624–32.538 | 1064.74 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 497.262 | 492.708–513.548 | 1660.24 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.117 | 43.694–44.395 | 1660.24 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
