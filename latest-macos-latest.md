# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-11T21:30:03.294692+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.085 | 9.264–16.532 | 58.84 | equal | 8.33× | — | — |
| pipeline_rdfs | 100 | python-reference | 83.998 | 73.693–98.211 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.362 | 19.137–44.648 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 23.986 | 18.217–26.710 | 59.33 | equal | 7.12× | — | — |
| pipeline_owlrl | 100 | python-reference | 170.880 | 158.110–209.143 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.693 | 30.828–38.009 | 56.80 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 203.828 | 168.112–237.662 | 109.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 710.766 | 657.538–796.657 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 61.736 | 50.494–81.072 | 64.53 | equal | 11.51× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1247.091 | 1124.449–1540.950 | 65.97 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 105.599 | 96.545–126.844 | 63.88 | equal | 11.81× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 328.599 | 307.160–457.739 | 118.69 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3069.674 | 2729.936–4507.426 | 679.17 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 22416.412 | 20087.052–32275.836 | 140.50 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 560.210 | 479.388–1165.304 | 128.50 | equal | 40.01× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11143.787 | 10935.631–11422.939 | 149.44 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1212.421 | 1015.038–1366.519 | 122.38 | equal | 9.19× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4840.643 | 4130.410–5332.086 | 771.03 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.119 | 21.790–22.780 | 47.44 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.175 | 3.988–4.391 | 56.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.650 | 4.380–5.483 | 56.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.521 | 23.485–27.254 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.402 | 6.563–9.107 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.880 | 52.545–58.482 | 47.56 | reference | — | — | — |
| literal-type | 128 | python-reference | 81.699 | 72.138–98.227 | 47.38 | reference | — | — | — |
| literal-type | 128 | candidate | 8.009 | 7.617–8.362 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 180.289 | 175.377–191.552 | 49.19 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.266 | 18.008–18.670 | 59.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 259.712 | 242.604–323.226 | 49.44 | reference | — | — | — |
| literal-type | 512 | candidate | 27.325 | 23.011–33.269 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 28.350 | 28.010–31.187 | 62.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 355.888 | 343.126–410.720 | 51.55 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.010 | 35.583–53.887 | 63.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 453.299 | 421.313–515.623 | 51.83 | reference | — | — | — |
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
