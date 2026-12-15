# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T02:07:37.599075+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.605 | 9.323–13.733 | 79.54 | equal | 9.84× | — | — |
| pipeline_rdfs | 100 | python-reference | 94.478 | 94.152–96.676 | 55.59 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.578 | 27.004–32.220 | 54.21 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.888 | 20.585–21.259 | 80.20 | equal | 10.64× | — | — |
| pipeline_owlrl | 100 | python-reference | 222.270 | 220.054–240.888 | 55.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.225 | 41.734–46.753 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 274.371 | 269.445–367.746 | 82.58 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1008.353 | 1001.534–1108.051 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 69.794 | 68.310–70.629 | 83.59 | equal | 14.45× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1522.183 | 1510.489–1641.204 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 129.739 | 128.647–133.669 | 83.99 | equal | 11.73× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 371.997 | 358.713–442.175 | 88.86 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.281 | 32.071–32.568 | 52.44 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.896 | 4.878–4.978 | 77.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.319 | 36.960–38.082 | 86.44 | reference | — | — | — |
| literal-type | 32 | candidate | 5.558 | 5.410–5.799 | 95.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.154 | 78.768–81.360 | 120.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.536 | 8.232–10.652 | 136.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.376 | 10.177–10.538 | 231.74 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 97.807 | 97.561–99.808 | 231.74 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.055 | 21.883–23.220 | 342.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.047 | 265.250–303.501 | 342.56 | reference | — | — | — |
| literal-type | 512 | python-reference | 346.161 | 339.766–374.215 | 656.59 | reference | — | — | — |
| literal-type | 512 | candidate | 29.955 | 29.412–30.105 | 656.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 513.234 | 511.121–595.505 | 1064.91 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.916 | 39.322–44.487 | 1064.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 663.991 | 656.980–667.688 | 1661.30 | reference | — | — | — |
| literal-type | 1000 | candidate | 55.603 | 54.420–57.238 | 1661.30 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
