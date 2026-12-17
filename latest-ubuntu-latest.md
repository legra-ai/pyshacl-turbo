# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T11:18:46.713135+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `83fe1c049705078ae51462d157d900ef68df6489`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.665 | 7.183–7.936 | 79.50 | equal | 9.27× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.056 | 70.647–74.370 | 55.66 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.117 | 20.562–24.802 | 54.54 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.888 | 16.755–17.091 | 80.31 | equal | 9.82× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.846 | 165.094–167.020 | 55.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.694 | 31.333–34.768 | 54.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 208.561 | 202.345–276.139 | 82.64 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 722.733 | 717.124–794.426 | 61.10 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.388 | 51.917–53.127 | 83.87 | equal | 13.80× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1131.330 | 1119.840–1222.117 | 62.24 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.654 | 107.967–111.187 | 84.31 | equal | 10.32× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 283.167 | 280.181–342.203 | 89.12 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2805.865 | 2735.632–2969.720 | 401.08 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 21096.241 | 20890.964–21162.264 | 126.48 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 570.920 | 548.135–842.218 | 126.59 | equal | 36.95× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11414.197 | 11304.626–11543.890 | 134.72 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1122.192 | 1075.941–1364.893 | 118.54 | equal | 10.17× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4116.202 | 4000.683–4153.644 | 458.98 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.443 | 24.011–24.754 | 169.86 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.077 | 4.011–4.171 | 169.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.530 | 4.455–4.609 | 202.68 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.012 | 27.531–28.106 | 202.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.818 | 6.689–7.062 | 241.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.053 | 58.974–61.465 | 241.21 | reference | — | — | — |
| literal-type | 128 | python-reference | 74.137 | 73.575–76.391 | 329.95 | reference | — | — | — |
| literal-type | 128 | candidate | 8.463 | 8.258–10.752 | 329.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.117 | 197.686–232.254 | 440.88 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.566 | 17.415–18.074 | 440.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 261.702 | 260.076–289.324 | 754.18 | reference | — | — | — |
| literal-type | 512 | candidate | 23.854 | 23.726–24.090 | 754.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 33.183 | 32.572–33.541 | 1160.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.987 | 374.652–450.505 | 1160.08 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.315 | 45.125–46.035 | 1754.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 499.392 | 496.602–504.490 | 1754.33 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.29, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
