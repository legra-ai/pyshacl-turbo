# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T10:35:45.824193+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.419 | 7.141–7.496 | 79.88 | equal | 9.18× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.074 | 67.513–70.316 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.144 | 20.926–25.209 | 54.32 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.521 | 16.198–16.778 | 80.43 | equal | 9.77× | — | — |
| pipeline_owlrl | 100 | python-reference | 161.437 | 159.261–164.833 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.769 | 32.353–35.909 | 54.46 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 214.529 | 209.198–298.393 | 82.37 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 704.566 | 701.196–784.562 | 61.07 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.893 | 52.802–54.528 | 83.87 | equal | 13.07× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1113.694 | 1105.814–1220.254 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 103.254 | 102.728–104.734 | 84.47 | equal | 10.79× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 288.119 | 282.611–354.860 | 89.24 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.485 | 23.981–24.735 | 52.30 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.987 | 3.914–4.039 | 77.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.289 | 27.816–29.634 | 86.30 | reference | — | — | — |
| literal-type | 32 | candidate | 4.490 | 4.383–4.507 | 95.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.894 | 58.387–59.796 | 120.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.710 | 6.582–6.813 | 136.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.238 | 8.144–8.300 | 231.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.896 | 73.531–74.751 | 231.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.538 | 17.353–17.745 | 342.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.502 | 196.465–231.026 | 342.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.496 | 255.817–287.131 | 656.42 | reference | — | — | — |
| literal-type | 512 | candidate | 24.717 | 23.456–26.919 | 656.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.906 | 374.284–457.097 | 1064.71 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.664 | 31.440–32.018 | 1064.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 495.321 | 494.386–496.779 | 1656.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.760 | 43.353–44.597 | 1656.12 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.18, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
