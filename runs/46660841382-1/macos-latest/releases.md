# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T14:18:56.119241+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `72c0052b6ce7a9f493250651b53b0bdae9bdcf60`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.541 | 8.974–15.743 | 58.50 | equal | 6.26× | — | — |
| pipeline_rdfs | 100 | python-reference | 65.996 | 64.855–75.646 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 24.904 | 22.615–40.973 | 54.84 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.751 | 17.702–24.995 | 58.94 | equal | 8.35× | — | — |
| pipeline_owlrl | 100 | python-reference | 173.347 | 153.874–216.580 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 37.311 | 31.313–41.595 | 57.06 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 270.411 | 217.893–345.164 | 111.22 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 769.995 | 654.366–804.405 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 59.551 | 47.015–64.704 | 64.03 | equal | 12.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1275.963 | 1081.061–1373.772 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 118.594 | 111.026–131.092 | 63.44 | equal | 10.76× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 308.377 | 261.975–369.245 | 120.84 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.158 | 22.817–25.434 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.215 | 4.617–6.002 | 56.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.017 | 26.909–34.267 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 5.739 | 5.314–6.468 | 56.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.987 | 53.090–76.444 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.803 | 6.644–7.709 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.281 | 8.027–12.321 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.177 | 64.086–89.571 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.962 | 18.324–29.459 | 59.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 250.212 | 197.132–279.153 | 49.17 | reference | — | — | — |
| literal-type | 512 | python-reference | 295.026 | 254.841–331.614 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 26.793 | 25.096–32.155 | 59.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.748 | 341.713–436.431 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.656 | 27.634–32.689 | 62.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 570.269 | 473.939–621.934 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 64.776 | 53.209–91.095 | 62.89 | different | — | logical_inplace_owlrl_different | — |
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
