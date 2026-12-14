# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T09:25:17.287496+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `f9970cc774152621b44ea000134c31ee3fb9b3ed`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.806 | 7.442–8.103 | 79.74 | equal | 9.11× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.075 | 70.387–75.698 | 55.67 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.396 | 21.366–25.700 | 54.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.588 | 17.268–17.848 | 80.57 | equal | 9.44× | — | — |
| pipeline_owlrl | 100 | python-reference | 166.085 | 165.447–171.025 | 55.93 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.464 | 32.265–35.517 | 54.46 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 220.535 | 217.002–304.030 | 82.51 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 740.189 | 735.666–821.585 | 61.26 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.081 | 52.438–55.587 | 83.77 | equal | 13.69× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1142.277 | 1122.862–1254.330 | 62.25 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 110.090 | 108.626–111.019 | 84.45 | equal | 10.38× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 291.203 | 289.299–362.564 | 89.17 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 25.165 | 24.601–25.811 | 52.46 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.078 | 4.037–4.174 | 77.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.426 | 27.896–28.835 | 86.46 | reference | — | — | — |
| literal-type | 32 | candidate | 4.629 | 4.480–4.667 | 96.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.100 | 59.329–61.058 | 120.96 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.843 | 6.702–7.199 | 136.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.612 | 8.334–8.785 | 231.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 76.955 | 76.470–78.224 | 231.83 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.791 | 17.563–18.197 | 342.76 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.865 | 206.579–245.300 | 342.76 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.615 | 261.271–302.428 | 656.89 | reference | — | — | — |
| literal-type | 512 | candidate | 23.871 | 23.718–24.441 | 656.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 387.407 | 371.846–458.732 | 1065.21 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.677 | 32.406–33.050 | 1065.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 511.493 | 505.818–518.054 | 1661.54 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.583 | 45.323–46.508 | 1661.54 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.22, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
