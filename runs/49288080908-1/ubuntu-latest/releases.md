# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T14:14:23.267082+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `7999ec1f78914e7eefecd5e36ef0821c74f37efe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.534 | 9.023–9.757 | 79.71 | equal | 10.08× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.117 | 95.442–99.591 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.293 | 27.740–33.402 | 54.16 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.586 | 20.498–20.871 | 80.37 | equal | 10.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.885 | 221.211–225.313 | 55.71 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 44.155 | 43.588–47.599 | 54.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 280.473 | 273.533–370.191 | 82.42 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1026.177 | 1015.521–1104.788 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.847 | 64.763–67.184 | 83.62 | equal | 15.58× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1526.353 | 1524.888–1634.406 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 126.553 | 125.626–128.717 | 84.26 | equal | 12.06× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 373.094 | 367.403–457.525 | 88.77 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.782 | 32.564–34.314 | 52.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.908 | 4.843–5.085 | 77.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.008 | 37.355–38.292 | 86.24 | reference | — | — | — |
| literal-type | 32 | candidate | 5.484 | 5.362–5.611 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.391 | 79.425–81.386 | 120.74 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.247 | 8.063–8.310 | 136.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.176 | 10.001–10.350 | 231.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.524 | 98.801–101.778 | 231.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.438 | 20.983–22.135 | 342.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 273.066 | 269.903–303.709 | 342.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 348.156 | 346.684–406.982 | 656.68 | reference | — | — | — |
| literal-type | 512 | candidate | 28.784 | 28.525–29.285 | 656.68 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 513.521 | 509.143–597.101 | 1065.00 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.472 | 37.944–39.602 | 1065.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 659.020 | 657.217–669.676 | 1661.34 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.737 | 51.995–54.493 | 1661.34 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a10, pyshacl-turbo 0.10.23, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
