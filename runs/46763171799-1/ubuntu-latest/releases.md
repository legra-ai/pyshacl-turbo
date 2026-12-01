# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T23:06:25.540604+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `72c0052b6ce7a9f493250651b53b0bdae9bdcf60`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.517 | 9.158–9.855 | 80.12 | equal | 9.44× | — | — |
| pipeline_rdfs | 100 | python-reference | 89.798 | 88.656–97.752 | 55.64 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.396 | 26.934–32.243 | 54.11 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.181 | 22.011–22.712 | 80.88 | equal | 9.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 213.505 | 210.156–218.498 | 55.96 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.060 | 40.981–45.565 | 54.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 282.107 | 277.234–377.920 | 82.47 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 950.784 | 946.111–1057.305 | 61.12 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 66.697 | 65.691–67.951 | 83.99 | equal | 14.26× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1459.688 | 1447.735–1570.399 | 62.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 144.424 | 142.608–147.979 | 84.68 | equal | 10.11× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 379.859 | 371.955–471.543 | 88.93 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 4203.629 | 4096.311–4477.379 | 400.54 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 27059.737 | 26895.787–27182.134 | 126.32 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 841.113 | 804.500–1308.762 | 127.32 | equal | 32.17× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15077.112 | 14746.646–15098.547 | 134.49 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1695.525 | 1651.793–2126.129 | 128.31 | equal | 8.89× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5993.849 | 5846.490–6030.976 | 458.69 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.683 | 31.546–32.367 | 169.38 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.494 | 5.394–5.622 | 169.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 6.169 | 6.126–6.260 | 202.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.104 | 35.758–36.278 | 202.30 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.155 | 8.911–9.293 | 240.99 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.467 | 77.636–79.951 | 240.99 | reference | — | — | — |
| literal-type | 128 | python-reference | 94.657 | 93.659–96.496 | 329.65 | reference | — | — | — |
| literal-type | 128 | candidate | 11.461 | 11.083–11.721 | 329.65 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 260.835 | 258.441–303.411 | 440.38 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.247 | 22.975–24.841 | 440.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 339.669 | 335.179–385.858 | 753.67 | reference | — | — | — |
| literal-type | 512 | candidate | 31.686 | 31.306–32.584 | 753.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 42.469 | 41.863–43.555 | 1159.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 500.732 | 493.578–582.851 | 1159.54 | reference | — | — | — |
| literal-type | 1000 | candidate | 59.010 | 58.469–59.999 | 1753.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 650.842 | 646.012–655.279 | 1753.82 | reference | — | — | — |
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
