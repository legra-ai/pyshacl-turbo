# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-30T15:06:28.367800+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `684e1b6c6e4c1fc15d2e6ba1eedeea0648d077c5`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.208 | 7.113–7.626 | 58.52 | equal | 8.55× | — | — |
| pipeline_rdfs | 100 | python-reference | 61.645 | 57.690–67.327 | 59.30 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 19.722 | 19.112–23.722 | 54.80 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.010 | 15.777–17.323 | 58.94 | equal | 8.89× | — | — |
| pipeline_owlrl | 100 | python-reference | 142.326 | 139.558–146.577 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 30.447 | 29.597–33.404 | 56.97 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 231.127 | 187.511–887.643 | 109.94 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 669.557 | 642.486–754.205 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.708 | 51.988–61.729 | 64.17 | equal | 11.60× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1136.939 | 952.493–1499.765 | 65.92 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.965 | 81.905–140.268 | 63.41 | equal | 10.34× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 265.629 | 243.680–322.972 | 119.91 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.683 | 22.334–24.978 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.391 | 4.165–4.528 | 56.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 33.890 | 25.274–41.872 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 7.815 | 5.391–9.490 | 56.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 75.736 | 59.051–76.343 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 11.066 | 7.230–13.699 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.058 | 9.935–15.948 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 88.288 | 80.260–94.867 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.532 | 17.879–29.350 | 59.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 242.643 | 222.705–292.971 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 310.091 | 261.716–348.153 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 25.634 | 23.748–26.459 | 59.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.683 | 339.576–601.369 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 34.323 | 29.043–44.810 | 62.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 476.811 | 444.971–512.515 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.351 | 38.248–44.002 | 62.84 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
