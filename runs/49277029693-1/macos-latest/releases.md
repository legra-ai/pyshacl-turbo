# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T12:08:04.449825+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `cf799e20c0b2856b05943d2f84b26f949d0f0883`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.473 | 6.759–9.422 | 58.73 | equal | 7.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 58.467 | 57.225–61.885 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.515 | 18.918–23.033 | 54.48 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.956 | 17.597–20.334 | 59.28 | equal | 9.12× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.844 | 146.189–169.091 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.622 | 32.245–46.267 | 56.72 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 228.021 | 200.003–292.629 | 110.02 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1142.071 | 869.229–1338.492 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 74.273 | 51.078–100.370 | 64.34 | equal | 15.38× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1157.030 | 1119.263–1777.051 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 94.397 | 86.278–98.822 | 63.53 | equal | 12.26× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 314.219 | 264.348–322.003 | 118.92 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.907 | 26.529–44.619 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.351 | 4.239–4.773 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.575 | 25.843–31.781 | 47.75 | reference | — | — | — |
| literal-type | 32 | candidate | 5.246 | 4.740–6.271 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.389 | 52.348–74.774 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.817 | 6.536–7.226 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.086 | 9.524–11.644 | 56.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.814 | 64.236–69.848 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.996 | 18.186–26.631 | 59.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 214.618 | 193.454–246.016 | 49.38 | reference | — | — | — |
| literal-type | 512 | python-reference | 338.962 | 294.152–389.954 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 28.823 | 25.303–44.348 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 420.781 | 396.005–517.393 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.819 | 32.808–41.818 | 62.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 568.885 | 519.564–618.376 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 51.206 | 45.386–53.958 | 63.20 | different | — | logical_inplace_owlrl_different | — |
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
