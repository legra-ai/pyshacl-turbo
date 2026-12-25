# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T12:09:51.750488+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.247 | 6.237–11.733 | 60.47 | equal | 9.12× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.064 | 58.060–74.318 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.184 | 15.511–18.590 | 61.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.229 | 8.234–11.237 | 60.84 | equal | 19.57× | — | — |
| pipeline_owlrl | 100 | python-reference | 180.625 | 150.499–265.655 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 40.654 | 36.177–48.059 | 62.66 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 170.783 | 157.829–257.167 | 78.08 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 744.497 | 710.616–987.033 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.287 | 37.242–42.813 | 65.92 | equal | 19.45× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1184.960 | 1089.018–1322.115 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.717 | 44.837–57.189 | 64.77 | equal | 22.91× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 430.468 | 243.290–477.473 | 78.83 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2725.081 | 2389.551–3345.735 | 266.64 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 37947.963 | 32925.413–48530.964 | 140.69 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 571.963 | 491.452–890.835 | 130.09 | equal | 66.35× | — | — |
| pipeline_owlrl | 10000 | python-reference | 13724.396 | 12487.462–14596.109 | 149.73 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 574.611 | 506.604–934.501 | 114.89 | equal | 23.88× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2844.387 | 2702.173–4137.337 | 267.62 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 6.209 | 4.415–7.668 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 25.536 | 24.898–27.994 | 47.75 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.325 | 2.958–4.718 | 57.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.064 | 4.521–6.301 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.746 | 3.415–7.057 | 57.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.204 | 27.367–34.559 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.882 | 3.506–5.439 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.631 | 6.453–10.358 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.074 | 56.354–65.949 | 47.75 | reference | — | — | — |
| literal-type | 128 | python-reference | 83.976 | 76.332–122.528 | 47.75 | reference | — | — | — |
| literal-type | 128 | candidate | 5.863 | 5.363–6.432 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.003 | 8.682–9.556 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.021 | 17.908–21.628 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 237.592 | 222.162–393.230 | 49.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.774 | 9.287–10.938 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 26.977 | 25.207–28.824 | 60.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 353.985 | 321.459–413.701 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 14.142 | 12.799–15.990 | 60.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.482 | 15.058–19.589 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 472.068 | 347.348–529.269 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.420 | 28.794–31.398 | 63.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 60.376 | 53.213–67.341 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 28.907 | 24.833–50.479 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 684.366 | 613.450–747.005 | 52.16 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
