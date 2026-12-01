# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T23:08:37.590401+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `72c0052b6ce7a9f493250651b53b0bdae9bdcf60`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.554 | 6.719–11.066 | 58.48 | equal | 6.96× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.534 | 56.462–80.850 | 59.30 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.278 | 20.630–25.824 | 54.80 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.793 | 14.364–16.103 | 58.97 | equal | 9.83× | — | — |
| pipeline_owlrl | 100 | python-reference | 145.401 | 135.317–181.017 | 59.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 27.797 | 27.377–32.085 | 56.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 174.450 | 168.381–226.482 | 109.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 664.136 | 628.486–764.409 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.210 | 46.874–58.878 | 63.86 | equal | 12.72× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1065.408 | 1010.628–1338.527 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 106.093 | 92.467–116.618 | 63.50 | equal | 10.04× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 299.541 | 267.213–373.231 | 119.03 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3877.843 | 3137.650–4045.431 | 678.08 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 24024.953 | 20835.545–27239.010 | 140.47 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 556.711 | 513.330–937.074 | 128.03 | equal | 43.16× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11640.739 | 10918.868–12248.806 | 149.47 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1238.756 | 937.655–1661.035 | 121.73 | equal | 9.40× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4925.532 | 4418.131–6557.404 | 784.53 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.324 | 22.739–26.061 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.710 | 4.487–4.990 | 56.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.410 | 5.277–5.600 | 56.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.936 | 26.426–30.317 | 47.45 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 11.555 | 7.722–12.690 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.402 | 52.107–61.114 | 47.72 | reference | — | — | — |
| literal-type | 128 | python-reference | 72.774 | 69.141–86.940 | 47.67 | reference | — | — | — |
| literal-type | 128 | candidate | 8.695 | 8.409–9.136 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.474 | 188.552–279.968 | 49.20 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.891 | 17.645–18.335 | 59.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 249.900 | 244.268–288.961 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 24.710 | 22.808–28.506 | 59.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 29.908 | 28.821–32.082 | 62.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 371.882 | 342.835–431.676 | 51.47 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.885 | 39.103–88.432 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 479.089 | 437.519–531.619 | 51.98 | reference | — | — | — |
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
