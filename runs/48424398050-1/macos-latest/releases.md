# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T23:25:48.682534+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `225acd113f94466f063d1bb02227067d16347e1f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.859 | 7.855–17.631 | 58.81 | equal | 7.44× | — | — |
| pipeline_rdfs | 100 | python-reference | 73.370 | 61.274–123.985 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 19.830 | 18.744–23.772 | 54.88 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.855 | 15.295–17.326 | 59.30 | equal | 9.03× | — | — |
| pipeline_owlrl | 100 | python-reference | 143.144 | 141.472–146.641 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.570 | 28.890–34.769 | 56.92 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 208.493 | 180.395–252.032 | 110.56 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 675.181 | 623.679–819.780 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 48.236 | 45.664–51.706 | 64.33 | equal | 14.00× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1083.062 | 1009.674–1313.051 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 90.204 | 82.832–98.249 | 63.83 | equal | 12.01× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 257.496 | 233.288–296.035 | 120.02 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.289 | 20.038–20.800 | 47.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.895 | 3.825–4.007 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.357 | 23.271–25.499 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 4.345 | 4.282–5.073 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 61.842 | 60.895–65.464 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.847 | 6.538–8.593 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 13.795 | 9.463–22.485 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 61.906 | 60.497–66.768 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.334 | 15.176–15.584 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 169.443 | 164.121–198.890 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 221.740 | 215.614–246.519 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 21.149 | 20.317–25.854 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 334.031 | 319.282–433.372 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 26.587 | 26.282–27.242 | 62.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 418.119 | 415.437–447.802 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 36.506 | 36.114–43.132 | 63.06 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
