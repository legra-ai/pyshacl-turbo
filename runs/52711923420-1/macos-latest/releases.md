# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T08:57:01.089545+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `fbed3b17a543aee15f6dd48f30193a8d495353df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.936 | 5.459–7.053 | 61.95 | equal | 10.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.244 | 59.472–71.972 | 59.41 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.777 | 15.671–19.367 | 61.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.703 | 8.458–8.976 | 62.34 | equal | 17.89× | — | — |
| pipeline_owlrl | 100 | python-reference | 155.696 | 143.790–187.978 | 59.61 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.861 | 27.550–32.260 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 148.065 | 136.304–207.193 | 77.44 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 721.645 | 643.813–787.250 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.505 | 33.607–38.855 | 67.33 | equal | 19.77× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1031.623 | 999.786–1160.446 | 65.91 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 44.054 | 42.666–47.952 | 66.45 | equal | 23.42× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 210.229 | 187.536–272.009 | 78.67 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.624 | 3.502–4.319 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.331 | 20.868–22.611 | 47.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.601 | 2.540–2.884 | 58.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.098 | 26.913–55.250 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 3.221 | 2.805–3.683 | 58.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.528 | 3.385–4.032 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.875 | 5.970–9.367 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.170 | 47.248–50.498 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.314 | 3.180–5.888 | 58.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.534 | 7.979–9.080 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.662 | 4.269–5.082 | 58.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 63.516 | 62.158–73.182 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.960 | 6.923–12.733 | 61.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.489 | 14.113–14.651 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 164.992 | 159.597–207.927 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 232.736 | 208.133–308.929 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 10.451 | 9.760–11.738 | 61.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 19.939 | 19.086–20.231 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.197 | 25.299–35.626 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 326.412 | 325.118–383.677 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.702 | 12.395–15.233 | 64.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 34.900 | 33.760–46.069 | 63.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 434.702 | 431.955–450.502 | 51.95 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.395 | 18.442–23.318 | 64.72 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
