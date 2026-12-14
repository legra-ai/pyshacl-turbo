# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T12:00:19.976487+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `cf799e20c0b2856b05943d2f84b26f949d0f0883`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.614 | 9.363–9.910 | 79.66 | equal | 10.01× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.225 | 94.916–104.829 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.441 | 27.967–33.599 | 54.11 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.067 | 20.563–21.142 | 80.32 | equal | 10.54× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.961 | 219.399–224.923 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.114 | 42.712–46.659 | 54.10 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 284.657 | 276.769–390.060 | 82.31 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1033.579 | 1016.254–1130.337 | 61.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 67.786 | 66.276–69.761 | 83.54 | equal | 15.25× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1564.233 | 1547.244–1684.317 | 62.15 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 129.536 | 127.009–133.519 | 84.20 | equal | 12.08× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 378.608 | 369.510–454.339 | 88.75 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.866 | 32.600–34.438 | 52.23 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.039 | 4.986–5.141 | 77.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.758 | 37.647–37.984 | 86.23 | reference | — | — | — |
| literal-type | 32 | candidate | 5.636 | 5.544–5.699 | 95.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.360 | 80.025–81.848 | 120.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.341 | 8.096–8.482 | 136.10 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.231 | 10.068–10.371 | 231.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.640 | 98.676–100.642 | 231.60 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.005 | 21.421–25.643 | 342.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 273.321 | 269.683–310.360 | 342.39 | reference | — | — | — |
| literal-type | 512 | python-reference | 356.219 | 352.156–404.094 | 656.52 | reference | — | — | — |
| literal-type | 512 | candidate | 29.584 | 29.215–29.987 | 656.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 517.577 | 513.719–609.930 | 1064.84 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.711 | 38.621–40.715 | 1064.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 677.292 | 674.112–680.237 | 1661.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 54.529 | 53.759–55.597 | 1661.11 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a10, pyshacl-turbo 0.10.22, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
