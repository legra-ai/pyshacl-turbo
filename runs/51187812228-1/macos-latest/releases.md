# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T00:03:43.524806+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `4847a8fb95c7f5e798893e407c7d764bb53dc069`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.966 | 6.518–12.248 | 60.16 | equal | 7.08× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.482 | 60.926–90.462 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.963 | 17.274–21.960 | 61.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.535 | 8.913–11.387 | 60.64 | equal | 15.81× | — | — |
| pipeline_owlrl | 100 | python-reference | 150.771 | 143.559–198.251 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 45.709 | 36.596–66.122 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 142.575 | 137.600–203.937 | 77.98 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 748.393 | 652.366–890.525 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.291 | 36.360–42.098 | 65.58 | equal | 18.57× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1074.116 | 1014.777–1397.571 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.491 | 43.435–51.072 | 64.53 | equal | 23.61× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 192.695 | 179.094–259.440 | 78.88 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.921 | 3.686–7.893 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.071 | 20.738–24.630 | 47.75 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.532 | 2.452–2.836 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.429 | 24.198–24.615 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 2.877 | 2.763–5.643 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.202 | 3.885–4.951 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.139 | 5.808–6.807 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 50.606 | 50.187–54.825 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.874 | 3.745–4.870 | 57.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.812 | 7.044–9.300 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.822 | 4.309–4.972 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 61.140 | 59.052–64.265 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.171 | 7.011–10.081 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.037 | 18.169–24.859 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 197.250 | 184.025–205.162 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 243.573 | 224.963–277.143 | 49.73 | reference | — | — | — |
| literal-type | 512 | candidate | 11.940 | 10.838–13.339 | 60.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.831 | 22.069–25.855 | 59.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.069 | 32.562–41.139 | 63.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 431.680 | 403.997–571.419 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 17.302 | 14.524–21.146 | 62.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 49.766 | 46.775–50.847 | 63.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 478.819 | 424.841–513.040 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.656 | 19.084–22.141 | 63.23 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
