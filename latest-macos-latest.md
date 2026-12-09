# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T18:30:46.329852+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.053 | 10.238–20.679 | 58.78 | equal | 5.50× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.283 | 61.831–69.005 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 25.468 | 23.489–30.594 | 54.84 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.786 | 18.137–27.435 | 59.33 | equal | 7.76× | — | — |
| pipeline_owlrl | 100 | python-reference | 153.631 | 146.458–191.212 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.547 | 31.234–50.657 | 56.91 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 222.507 | 201.569–318.882 | 110.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 856.852 | 673.271–1028.717 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 61.813 | 48.887–78.753 | 64.50 | equal | 13.86× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1125.494 | 1069.303–1404.246 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.812 | 90.426–102.209 | 63.62 | equal | 11.87× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 307.104 | 259.516–469.613 | 119.36 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 4314.834 | 3426.035–5072.875 | 679.38 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 23444.247 | 22047.323–25010.463 | 140.64 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 553.560 | 508.875–848.770 | 129.05 | equal | 42.35× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11891.088 | 11455.825–12493.987 | 149.56 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1043.147 | 959.867–1305.185 | 122.22 | equal | 11.40× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4595.167 | 4292.725–5098.462 | 778.55 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.792 | 22.108–27.293 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.631 | 4.447–4.983 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.846 | 4.782–4.974 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.176 | 26.273–32.177 | 47.59 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.643 | 6.878–9.752 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.350 | 51.276–56.678 | 47.62 | reference | — | — | — |
| literal-type | 128 | python-reference | 65.799 | 64.302–82.682 | 47.61 | reference | — | — | — |
| literal-type | 128 | candidate | 8.777 | 8.451–11.445 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.195 | 181.689–272.243 | 49.33 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.598 | 17.040–18.506 | 59.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 299.045 | 234.993–381.252 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 22.508 | 21.772–23.124 | 59.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 29.920 | 27.779–31.741 | 62.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 362.036 | 354.583–419.170 | 51.45 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.114 | 43.950–48.162 | 63.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 441.496 | 416.383–503.229 | 52.05 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a3, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
