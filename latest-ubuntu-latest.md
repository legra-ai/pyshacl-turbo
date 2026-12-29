# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T07:50:54.636865+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `74a1943a512d059b1ff18f50d46dd4621f482602`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.440 | 8.201–8.633 | 83.62 | equal | 11.47× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.840 | 96.291–100.238 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.523 | 26.271–29.254 | 79.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.379 | 12.123–12.570 | 84.15 | equal | 18.19× | — | — |
| pipeline_owlrl | 100 | python-reference | 225.133 | 223.619–227.601 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 45.461 | 42.039–46.960 | 82.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 220.370 | 215.179–332.844 | 94.59 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1037.006 | 1025.565–1139.841 | 61.07 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.882 | 51.645–55.629 | 87.13 | equal | 19.25× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1562.683 | 1537.111–1692.727 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.743 | 62.784–65.928 | 88.07 | equal | 24.14× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 285.166 | 280.398–409.935 | 99.19 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.541 | 4.500–4.817 | 77.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.729 | 32.211–33.029 | 61.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.473 | 3.272–3.624 | 80.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.481 | 37.490–39.947 | 96.93 | reference | — | — | — |
| literal-type | 32 | candidate | 3.771 | 3.705–4.266 | 96.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.164 | 5.050–6.127 | 96.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.966 | 7.836–8.230 | 177.99 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.313 | 79.770–82.766 | 177.99 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.039 | 4.910–5.304 | 183.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.696 | 9.570–9.865 | 319.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.277 | 6.172–6.439 | 319.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 100.895 | 100.308–102.928 | 319.51 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.528 | 10.974–13.118 | 485.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.857 | 21.561–22.162 | 485.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 275.442 | 272.031–323.625 | 485.70 | reference | — | — | — |
| literal-type | 512 | python-reference | 355.893 | 352.103–398.746 | 971.24 | reference | — | — | — |
| literal-type | 512 | candidate | 16.807 | 16.181–18.089 | 971.24 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 30.127 | 29.571–31.767 | 971.24 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 40.937 | 39.456–46.345 | 1573.15 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 517.988 | 514.605–624.090 | 1573.15 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.362 | 18.918–20.305 | 1573.15 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 54.515 | 54.310–56.721 | 2470.74 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 677.183 | 674.998–683.322 | 2470.74 | reference | — | — | — |
| literal-type | 1000 | candidate | 30.122 | 29.304–30.746 | 2470.74 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
