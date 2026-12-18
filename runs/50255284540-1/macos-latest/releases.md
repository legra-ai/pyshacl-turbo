# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T08:56:07.852749+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `381ec74a7e622c5144400e95e801f477873af40c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.792 | 6.897–13.894 | 59.23 | equal | 8.32× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.789 | 62.120–70.250 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.913 | 21.175–28.768 | 54.52 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.673 | 14.836–16.966 | 59.67 | equal | 8.77× | — | — |
| pipeline_owlrl | 100 | python-reference | 137.428 | 133.001–152.836 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 29.872 | 28.000–32.656 | 56.73 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 197.284 | 178.540–236.735 | 106.89 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 595.051 | 565.473–754.207 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.925 | 43.958–58.359 | 64.84 | equal | 11.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1102.920 | 1011.311–1365.815 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 112.110 | 103.630–153.992 | 64.25 | equal | 9.84× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 316.648 | 301.679–423.047 | 116.42 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.776 | 21.956–27.268 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.472 | 4.000–4.628 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 43.552 | 31.506–49.450 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 5.092 | 4.412–6.243 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.611 | 52.603–63.081 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.747 | 6.227–12.275 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.158 | 7.695–9.380 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.055 | 63.290–80.737 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.350 | 18.037–28.672 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 180.502 | 178.517–201.739 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.751 | 242.434–287.022 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 23.902 | 20.492–32.232 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 361.051 | 332.150–423.400 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.102 | 28.472–31.376 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 442.139 | 427.827–486.508 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.936 | 37.579–44.098 | 63.33 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.31, rdflib-turbo 0.2.8

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
