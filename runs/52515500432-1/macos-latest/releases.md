# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T12:26:08.707989+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `9929baa5540024d6b4c1340d53e2200cba682f87`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.590 | 5.444–10.307 | 61.56 | equal | 10.63× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.432 | 56.969–60.134 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.602 | 17.387–21.118 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.174 | 7.824–8.276 | 62.00 | equal | 20.84× | — | — |
| pipeline_owlrl | 100 | python-reference | 170.296 | 141.705–182.751 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 29.694 | 27.102–31.056 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 137.696 | 129.423–194.275 | 77.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 656.868 | 612.823–799.402 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.722 | 33.409–47.098 | 67.14 | equal | 16.13× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1126.053 | 1033.126–1152.822 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.191 | 40.508–55.644 | 66.09 | equal | 24.38× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 181.697 | 172.759–244.051 | 78.73 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.380 | 3.336–3.483 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.099 | 20.516–22.646 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.911 | 2.552–3.673 | 58.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.894 | 28.309–31.767 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 2.676 | 2.585–3.115 | 58.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.350 | 4.203–5.616 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.195 | 6.705–8.267 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.638 | 50.449–56.272 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.629 | 3.861–10.298 | 58.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.948 | 7.570–8.889 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.566 | 4.807–7.881 | 58.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 77.228 | 74.368–96.353 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.038 | 7.289–10.450 | 61.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.897 | 15.284–17.297 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 181.705 | 171.601–277.497 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 244.686 | 222.354–270.108 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 10.992 | 10.262–17.390 | 61.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.776 | 19.548–21.351 | 59.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.897 | 31.465–40.648 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 364.622 | 345.187–443.668 | 51.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.713 | 13.292–16.162 | 64.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.392 | 35.527–43.113 | 63.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 533.647 | 435.037–562.352 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.282 | 20.595–29.658 | 64.70 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
