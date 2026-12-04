# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T07:57:06.079737+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `610ec521cbc37f82db51b91794954a04b42cf253`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 14.068 | 9.949–19.084 | 58.64 | equal | 5.20× | — | — |
| pipeline_rdfs | 100 | python-reference | 73.180 | 70.468–75.482 | 59.41 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 26.801 | 23.712–29.861 | 54.66 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.690 | 20.072–30.628 | 59.11 | equal | 9.35× | — | — |
| pipeline_owlrl | 100 | python-reference | 202.757 | 183.256–246.305 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.475 | 39.577–48.093 | 56.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 268.575 | 243.927–399.728 | 109.45 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 808.104 | 768.503–898.765 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.161 | 55.949–67.200 | 64.48 | equal | 14.14× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1282.367 | 1113.696–1672.444 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 140.005 | 105.077–170.151 | 63.66 | equal | 9.16× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 346.144 | 321.645–488.613 | 116.52 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.909 | 22.776–31.744 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 6.523 | 4.579–8.745 | 56.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.837 | 28.231–48.131 | 47.75 | reference | — | — | — |
| literal-type | 32 | candidate | 5.271 | 4.718–7.043 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.230 | 76.057–111.541 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.580 | 7.919–12.344 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.353 | 10.313–20.317 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 81.740 | 80.589–91.861 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.888 | 21.736–31.517 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 220.855 | 211.512–276.014 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 278.161 | 245.349–371.062 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 25.365 | 24.583–32.823 | 59.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 427.959 | 368.365–509.492 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.332 | 28.536–36.054 | 62.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 521.853 | 484.233–598.535 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.542 | 41.303–46.103 | 63.14 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.15, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
