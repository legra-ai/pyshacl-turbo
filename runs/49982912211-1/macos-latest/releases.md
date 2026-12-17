# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T06:27:12.013627+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `5794e835293ad03489a5cf6ac459e40869e25533`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.736 | 7.944–16.412 | 59.27 | equal | 6.34× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.076 | 60.685–69.669 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.004 | 19.841–24.605 | 54.73 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.017 | 15.832–19.182 | 59.66 | equal | 10.70× | — | — |
| pipeline_owlrl | 100 | python-reference | 182.154 | 160.423–240.466 | 59.91 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 46.285 | 43.974–50.883 | 56.97 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 208.440 | 187.221–309.989 | 110.25 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 700.200 | 641.863–915.168 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 58.864 | 50.126–62.174 | 64.78 | equal | 11.90× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1126.435 | 1062.142–1327.812 | 66.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 93.843 | 90.032–102.593 | 64.08 | equal | 12.00× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 297.275 | 262.828–350.235 | 119.97 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.396 | 21.149–23.440 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 7.599 | 4.309–8.952 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.855 | 27.532–31.769 | 47.73 | reference | — | — | — |
| literal-type | 32 | candidate | 6.371 | 4.839–12.271 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.009 | 51.407–67.198 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.948 | 6.799–7.654 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.453 | 8.322–10.251 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.089 | 65.182–96.365 | 47.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.031 | 16.634–31.809 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 180.338 | 172.984–206.198 | 49.41 | reference | — | — | — |
| literal-type | 512 | python-reference | 235.538 | 232.350–270.096 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 31.062 | 24.053–32.189 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 364.832 | 339.038–468.878 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 36.504 | 32.632–48.686 | 63.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 513.766 | 480.125–517.871 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.372 | 41.734–60.361 | 63.48 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.29, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
