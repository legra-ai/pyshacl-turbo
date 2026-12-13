# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T07:30:30.040039+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `84efa3ce459a4cbfc2ea46c97c4bb3d7a9f91b32`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.482 | 5.411–5.907 | 58.88 | equal | 8.74× | — | — |
| pipeline_rdfs | 100 | python-reference | 47.943 | 46.911–49.459 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 15.323 | 15.040–17.301 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.908 | 11.851–12.134 | 59.33 | equal | 9.68× | — | — |
| pipeline_owlrl | 100 | python-reference | 115.228 | 114.219–119.653 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 24.265 | 23.399–25.393 | 56.78 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 149.649 | 145.104–189.841 | 107.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 495.826 | 491.583–542.837 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.987 | 36.653–37.745 | 64.41 | equal | 13.41× | — | — |
| pipeline_owlrl | 1000 | python-reference | 799.783 | 791.203–859.615 | 66.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 68.369 | 68.004–68.630 | 63.69 | equal | 11.70× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 195.446 | 193.230–229.252 | 118.94 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 16.876 | 16.712–17.059 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.424 | 3.198–3.808 | 56.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 19.477 | 19.362–19.928 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 3.540 | 3.476–3.559 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 41.186 | 41.079–41.724 | 47.58 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.031 | 5.005–5.252 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.189 | 6.111–6.328 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 51.162 | 51.002–51.429 | 47.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 12.650 | 12.546–14.382 | 59.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 141.100 | 139.645–159.926 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 180.053 | 179.328–198.348 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 16.642 | 16.619–16.796 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 268.827 | 262.377–311.497 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 22.171 | 22.057–22.250 | 62.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 343.838 | 342.436–348.145 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 30.326 | 30.166–30.416 | 63.05 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
