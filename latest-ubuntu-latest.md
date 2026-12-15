# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T07:50:29.998679+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `11f5c6bc8c53c048e14ff3101ff109749c48cfd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.951 | 7.582–12.506 | 79.48 | equal | 9.10× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.346 | 72.014–75.586 | 55.73 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.289 | 20.852–25.656 | 54.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.327 | 17.157–18.201 | 81.55 | equal | 9.58× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.998 | 165.398–172.834 | 55.89 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.572 | 32.306–35.652 | 54.41 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 217.293 | 212.833–298.730 | 82.59 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 741.640 | 733.096–818.992 | 61.08 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.297 | 53.710–56.720 | 83.52 | equal | 13.66× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1157.863 | 1135.577–1244.270 | 62.23 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.438 | 108.263–109.911 | 85.49 | equal | 10.58× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 289.221 | 285.344–358.825 | 88.97 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.396 | 24.172–24.832 | 52.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.044 | 3.995–4.130 | 78.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.740 | 28.628–29.035 | 86.53 | reference | — | — | — |
| literal-type | 32 | candidate | 4.626 | 4.460–4.831 | 96.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.531 | 59.860–61.473 | 120.90 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.889 | 6.696–7.077 | 136.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.505 | 8.398–11.224 | 231.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.213 | 74.828–76.106 | 231.86 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.762 | 17.302–18.235 | 342.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.799 | 204.943–238.909 | 342.63 | reference | — | — | — |
| literal-type | 512 | python-reference | 267.335 | 260.935–296.532 | 656.86 | reference | — | — | — |
| literal-type | 512 | candidate | 23.926 | 23.607–24.425 | 656.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.904 | 387.078–453.371 | 1065.30 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.263 | 32.583–33.582 | 1065.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 500.360 | 499.848–505.973 | 1661.48 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.203 | 45.479–46.737 | 1661.48 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.26, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
