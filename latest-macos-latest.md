# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T03:41:20.252655+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `bdaf93700d52842d5db68f0867ec566c7b923876`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.886 | 8.519–16.023 | 61.22 | equal | 5.19× | — | — |
| pipeline_rdfs | 100 | python-reference | 56.507 | 55.751–64.015 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.626 | 15.249–24.921 | 61.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.336 | 7.805–10.228 | 61.67 | equal | 17.60× | — | — |
| pipeline_owlrl | 100 | python-reference | 146.747 | 142.789–156.129 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.796 | 32.315–48.706 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 135.999 | 124.723–176.306 | 77.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 611.583 | 594.854–699.466 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 32.684 | 31.816–35.707 | 66.92 | equal | 18.71× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1073.167 | 975.650–1213.989 | 66.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.142 | 46.562–57.708 | 65.91 | equal | 22.29× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 187.701 | 167.482–254.781 | 78.81 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.324 | 3.236–3.724 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.133 | 19.968–20.547 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.461 | 2.401–2.604 | 58.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.770 | 26.091–28.580 | 47.62 | reference | — | — | — |
| literal-type | 32 | candidate | 2.615 | 2.480–2.875 | 58.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.830 | 3.716–3.997 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.725 | 5.510–6.173 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.033 | 48.500–51.719 | 47.59 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.626 | 3.244–3.839 | 58.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.819 | 7.677–8.374 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.757 | 4.503–11.142 | 58.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 62.042 | 61.223–63.705 | 47.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.483 | 7.106–9.461 | 61.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.699 | 14.494–14.893 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 182.619 | 164.518–240.612 | 49.16 | reference | — | — | — |
| literal-type | 512 | python-reference | 218.207 | 213.529–256.024 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 10.299 | 10.086–10.528 | 61.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 19.856 | 19.459–22.087 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.989 | 26.336–28.460 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 375.462 | 319.387–402.056 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.974 | 13.134–24.060 | 63.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 36.457 | 36.056–38.183 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 419.038 | 411.489–492.325 | 52.06 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.732 | 17.542–18.602 | 64.42 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
