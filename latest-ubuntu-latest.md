# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T15:59:58.242104+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.803 | 10.687–13.776 | 79.80 | equal | 8.19× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.645 | 96.548–100.737 | 55.46 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 29.334 | 28.684–34.594 | 53.95 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.211 | 21.754–24.835 | 80.47 | equal | 10.29× | — | — |
| pipeline_owlrl | 100 | python-reference | 228.577 | 225.965–234.127 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 44.907 | 44.237–50.215 | 54.15 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 294.422 | 283.610–406.336 | 82.32 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1038.708 | 1035.006–1207.642 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 72.925 | 70.296–75.230 | 83.84 | equal | 14.24× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1585.406 | 1569.480–1735.428 | 62.04 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 132.679 | 129.488–167.013 | 84.41 | equal | 11.95× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 400.497 | 384.861–549.878 | 88.77 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 4366.705 | 4205.737–4662.269 | 400.55 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 31092.419 | 28747.395–32791.335 | 128.93 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 949.641 | 915.950–1008.832 | 126.98 | equal | 32.74× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15894.893 | 15735.382–16850.777 | 135.21 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1716.479 | 1633.698–2283.505 | 127.95 | equal | 9.26× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 6588.906 | 6377.068–6991.928 | 459.62 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 33.706 | 33.481–34.366 | 169.37 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.392 | 5.316–5.531 | 169.37 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 6.141 | 5.928–7.870 | 202.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.054 | 37.614–39.629 | 202.31 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.273 | 9.080–9.642 | 240.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.960 | 80.073–83.606 | 240.91 | reference | — | — | — |
| literal-type | 128 | python-reference | 101.915 | 101.116–103.225 | 329.57 | reference | — | — | — |
| literal-type | 128 | candidate | 11.026 | 10.907–11.245 | 329.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 290.321 | 275.783–328.919 | 440.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.135 | 22.630–24.541 | 440.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 354.819 | 351.823–407.235 | 753.66 | reference | — | — | — |
| literal-type | 512 | candidate | 31.026 | 30.158–34.485 | 753.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 42.339 | 39.903–45.401 | 1159.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 528.142 | 519.552–633.277 | 1159.58 | reference | — | — | — |
| literal-type | 1000 | candidate | 61.021 | 58.205–65.347 | 1753.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 682.220 | 677.759–690.367 | 1753.91 | reference | — | — | — |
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
