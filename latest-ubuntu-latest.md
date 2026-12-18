# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T06:26:12.106149+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b7596a6ae6f1304fd4cec4e8c26b5b1c76d9e784`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.283 | 9.883–10.438 | 79.34 | equal | 9.39× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.598 | 96.028–100.855 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.006 | 27.872–33.047 | 54.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.578 | 21.297–25.761 | 80.26 | equal | 10.40× | — | — |
| pipeline_owlrl | 100 | python-reference | 224.427 | 222.783–227.342 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.641 | 43.320–47.607 | 54.34 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 289.426 | 282.516–403.991 | 82.58 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1026.253 | 1013.499–1123.063 | 60.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 72.642 | 69.674–73.334 | 83.70 | equal | 14.13× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1587.648 | 1574.563–1716.808 | 62.01 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 136.689 | 132.732–152.179 | 84.21 | equal | 11.62× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 381.926 | 373.280–495.498 | 88.85 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.320 | 32.232–32.567 | 52.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.057 | 4.970–5.087 | 76.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.811 | 37.504–38.675 | 86.50 | reference | — | — | — |
| literal-type | 32 | candidate | 5.890 | 5.815–7.705 | 96.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 81.235 | 80.349–82.064 | 121.00 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.688 | 8.453–8.932 | 136.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.689 | 10.388–11.095 | 231.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 101.165 | 99.956–102.659 | 231.98 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.072 | 21.786–22.322 | 342.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 272.935 | 271.419–317.926 | 342.80 | reference | — | — | — |
| literal-type | 512 | python-reference | 364.631 | 352.247–416.168 | 656.92 | reference | — | — | — |
| literal-type | 512 | candidate | 30.387 | 29.943–31.165 | 656.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 519.728 | 516.735–618.231 | 1065.27 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 40.443 | 40.217–41.245 | 1065.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 675.226 | 666.561–685.767 | 1656.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 56.373 | 55.188–58.305 | 1656.57 | different | — | logical_inplace_owlrl_different | — |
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
