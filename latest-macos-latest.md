# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-08T16:05:55.297485+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.116 | 8.209–12.823 | 58.56 | equal | 9.68× | — | — |
| pipeline_rdfs | 100 | python-reference | 88.268 | 72.650–112.046 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 31.091 | 22.724–45.134 | 54.52 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.656 | 19.918–26.443 | 58.97 | equal | 10.62× | — | — |
| pipeline_owlrl | 100 | python-reference | 230.094 | 222.442–249.471 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 57.000 | 53.860–87.860 | 56.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 297.535 | 281.398–407.026 | 109.86 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1087.143 | 955.495–1799.926 | 64.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.539 | 46.171–62.724 | 64.27 | equal | 19.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1270.829 | 1126.846–1357.045 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 98.751 | 84.004–141.332 | 63.47 | equal | 12.87× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 265.523 | 254.382–365.384 | 118.33 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3535.627 | 3133.969–4071.008 | 680.05 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 31416.076 | 22513.518–35092.776 | 140.53 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 502.586 | 464.914–704.781 | 128.86 | equal | 62.51× | — | — |
| pipeline_owlrl | 10000 | python-reference | 10525.890 | 10088.518–10704.216 | 149.64 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 980.261 | 890.433–1161.200 | 121.89 | equal | 10.74× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4733.992 | 4555.497–5442.957 | 768.17 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.365 | 21.859–24.454 | 47.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.579 | 4.529–5.889 | 56.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.840 | 4.559–5.058 | 56.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.420 | 24.645–26.731 | 47.41 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.664 | 6.488–7.510 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.581 | 53.020–57.359 | 47.45 | reference | — | — | — |
| literal-type | 128 | python-reference | 73.286 | 68.267–89.291 | 47.52 | reference | — | — | — |
| literal-type | 128 | candidate | 8.487 | 8.358–9.861 | 56.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 183.889 | 179.471–210.540 | 49.12 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.065 | 16.499–17.296 | 58.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 274.265 | 232.213–338.188 | 49.38 | reference | — | — | — |
| literal-type | 512 | candidate | 21.726 | 21.042–22.487 | 59.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 31.199 | 27.468–53.692 | 62.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 343.686 | 332.519–388.185 | 51.36 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.127 | 38.616–44.001 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 455.157 | 445.389–468.479 | 51.94 | reference | — | — | — |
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
