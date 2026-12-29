# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T03:03:16.842786+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `bdaf93700d52842d5db68f0867ec566c7b923876`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.793 | 6.424–17.336 | 61.22 | equal | 8.19× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.970 | 60.591–79.849 | 59.36 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.009 | 14.391–24.768 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.459 | 8.768–14.551 | 61.70 | equal | 15.15× | — | — |
| pipeline_owlrl | 100 | python-reference | 158.500 | 147.408–177.142 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.385 | 26.511–47.948 | 62.48 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 142.233 | 125.542–232.522 | 77.69 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 640.446 | 622.678–782.294 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.301 | 36.298–67.009 | 67.05 | equal | 14.79× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1075.158 | 1025.976–1366.078 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 40.287 | 38.068–50.554 | 65.94 | equal | 26.69× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 185.422 | 167.845–272.647 | 78.97 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.412 | 3.060–4.032 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.307 | 23.088–25.899 | 47.42 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.857 | 2.567–3.292 | 58.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 31.546 | 27.656–34.005 | 47.45 | reference | — | — | — |
| literal-type | 32 | candidate | 2.922 | 2.814–2.997 | 58.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.387 | 4.147–9.926 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.690 | 6.215–8.792 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 70.126 | 62.896–79.049 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.033 | 4.572–6.565 | 58.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 11.942 | 8.030–14.733 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.132 | 4.905–6.790 | 58.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 102.826 | 81.474–119.371 | 47.45 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.411 | 9.504–12.477 | 60.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.654 | 16.533–30.312 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 213.829 | 196.455–239.232 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.546 | 229.794–276.993 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 10.256 | 9.918–11.662 | 61.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.674 | 19.835–25.277 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.527 | 25.699–31.963 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 341.434 | 325.561–426.810 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.810 | 13.065–15.636 | 63.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.184 | 39.118–54.432 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 458.160 | 436.537–495.497 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.965 | 17.098–20.079 | 64.47 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
