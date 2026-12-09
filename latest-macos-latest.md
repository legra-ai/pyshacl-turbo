# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T02:11:02.646092+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `d3067a65a781320c92c500c14a6e7a263e5c80a6`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.500 | 7.034–9.806 | 58.75 | equal | 8.28× | — | — |
| pipeline_rdfs | 100 | python-reference | 70.363 | 59.651–78.712 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 24.183 | 21.792–30.101 | 54.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.109 | 16.234–21.466 | 59.22 | equal | 11.08× | — | — |
| pipeline_owlrl | 100 | python-reference | 189.566 | 158.819–208.990 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 38.635 | 32.097–59.034 | 56.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 211.603 | 183.502–327.133 | 110.52 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 699.707 | 644.406–958.818 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.595 | 41.626–54.668 | 64.19 | equal | 14.11× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1049.429 | 1013.794–1206.296 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 95.019 | 87.311–121.528 | 63.77 | equal | 11.04× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 273.607 | 236.772–400.869 | 119.27 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.140 | 19.880–20.904 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.153 | 3.926–4.674 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.785 | 23.291–24.587 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 4.647 | 4.562–5.021 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.719 | 50.724–54.312 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.602 | 7.184–9.744 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.797 | 8.246–10.463 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.655 | 63.305–76.162 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.737 | 14.729–17.511 | 59.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 178.162 | 173.344–218.174 | 49.41 | reference | — | — | — |
| literal-type | 512 | python-reference | 221.885 | 207.334–247.762 | 49.67 | reference | — | — | — |
| literal-type | 512 | candidate | 19.996 | 19.338–27.454 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 367.229 | 317.408–420.716 | 51.36 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.054 | 25.608–32.486 | 62.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 432.656 | 409.001–461.807 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.788 | 39.968–49.906 | 63.06 | different | — | logical_inplace_owlrl_different | — |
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
