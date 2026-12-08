# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-08T15:59:20.532261+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.372 | 9.039–9.720 | 79.84 | equal | 9.52× | — | — |
| pipeline_rdfs | 100 | python-reference | 89.230 | 88.280–93.597 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 26.620 | 26.208–32.060 | 54.05 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.906 | 21.802–22.113 | 80.43 | equal | 9.56× | — | — |
| pipeline_owlrl | 100 | python-reference | 209.374 | 207.460–211.421 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.313 | 39.787–43.765 | 54.01 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 268.655 | 260.114–354.860 | 82.30 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 917.547 | 907.322–1000.272 | 61.07 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.339 | 64.928–67.689 | 83.84 | equal | 14.04× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1453.582 | 1433.450–1580.701 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 140.351 | 138.784–142.968 | 84.51 | equal | 10.36× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 370.186 | 362.593–444.823 | 88.67 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3900.264 | 3695.161–4000.665 | 401.11 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 26655.856 | 26505.331–26794.763 | 126.92 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 765.241 | 725.130–1103.148 | 127.04 | equal | 34.83× | — | — |
| pipeline_owlrl | 10000 | python-reference | 14830.557 | 14302.245–15023.565 | 135.19 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1622.791 | 1546.458–2101.359 | 128.00 | equal | 9.14× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5749.325 | 5603.790–5876.847 | 460.01 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.487 | 30.865–32.108 | 169.24 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.343 | 5.274–5.399 | 169.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.959 | 5.775–6.158 | 202.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.584 | 34.905–36.145 | 202.08 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.860 | 8.762–8.929 | 240.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.800 | 77.279–80.285 | 240.72 | reference | — | — | — |
| literal-type | 128 | python-reference | 95.504 | 94.781–98.072 | 329.40 | reference | — | — | — |
| literal-type | 128 | candidate | 11.011 | 10.881–11.293 | 329.40 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 257.720 | 255.672–301.945 | 440.23 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.158 | 22.767–23.904 | 440.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 341.846 | 337.492–382.356 | 753.47 | reference | — | — | — |
| literal-type | 512 | candidate | 31.313 | 31.119–31.502 | 753.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 42.006 | 41.524–42.857 | 1159.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 503.123 | 489.094–584.996 | 1159.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 58.545 | 57.618–59.358 | 1753.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 656.326 | 648.803–666.643 | 1753.83 | reference | — | — | — |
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
