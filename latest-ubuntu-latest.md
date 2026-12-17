# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T03:18:11.676795+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `d3e39396154902b967c99e1c60d4ccafcdff0be4`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.086 | 5.812–8.509 | 79.27 | equal | 8.46× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.470 | 50.624–53.366 | 55.49 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 15.235 | 14.938–18.052 | 54.12 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.698 | 14.498–14.810 | 80.14 | equal | 8.37× | — | — |
| pipeline_owlrl | 100 | python-reference | 123.012 | 121.085–128.897 | 55.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 25.233 | 24.345–27.790 | 54.10 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 165.355 | 155.561–266.427 | 82.54 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 534.631 | 516.663–627.601 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.774 | 42.209–44.939 | 83.59 | equal | 12.21× | — | — |
| pipeline_owlrl | 1000 | python-reference | 864.811 | 846.310–987.822 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 96.603 | 95.933–102.925 | 84.15 | equal | 8.95× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 234.301 | 228.921–316.718 | 88.86 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.524 | 17.413–17.855 | 52.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.342 | 3.299–3.546 | 77.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.003 | 20.891–21.630 | 86.47 | reference | — | — | — |
| literal-type | 32 | candidate | 3.981 | 3.892–4.060 | 95.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 45.189 | 44.560–46.279 | 120.84 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.926 | 5.729–6.132 | 136.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.445 | 7.399–7.507 | 231.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 53.610 | 52.811–54.372 | 231.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.219 | 14.949–15.491 | 342.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 146.039 | 144.430–192.234 | 342.60 | reference | — | — | — |
| literal-type | 512 | python-reference | 193.595 | 191.191–247.852 | 656.71 | reference | — | — | — |
| literal-type | 512 | candidate | 21.824 | 21.086–22.594 | 656.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 286.442 | 283.586–390.017 | 1064.96 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 28.513 | 27.811–29.163 | 1064.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 378.228 | 366.006–383.299 | 1661.33 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.350 | 40.822–42.191 | 1661.33 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.28, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
