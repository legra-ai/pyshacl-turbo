# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T20:08:40.352541+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `0338c27c0a5436489fdf15775bbb17332268e328`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.052 | 5.431–9.147 | 61.28 | equal | 11.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.611 | 59.941–92.588 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.556 | 19.309–28.032 | 61.25 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.437 | 8.880–10.860 | 61.72 | equal | 13.96× | — | — |
| pipeline_owlrl | 100 | python-reference | 145.678 | 143.749–152.901 | 59.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.000 | 28.523–32.287 | 62.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 192.686 | 144.420–237.796 | 77.83 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 928.763 | 821.063–1071.517 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.239 | 42.984–75.910 | 66.97 | equal | 16.51× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1579.635 | 1417.779–1937.581 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.911 | 43.010–76.996 | 65.72 | equal | 30.43× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 213.591 | 192.956–314.938 | 78.64 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.130 | 3.514–5.091 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.909 | 22.084–24.676 | 47.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.898 | 2.994–6.512 | 58.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.759 | 24.808–42.337 | 47.53 | reference | — | — | — |
| literal-type | 32 | candidate | 2.830 | 2.670–3.146 | 58.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.555 | 4.479–5.008 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.823 | 6.341–9.550 | 56.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.779 | 53.848–65.488 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.946 | 3.775–6.545 | 58.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.640 | 7.535–16.642 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.925 | 4.719–11.642 | 58.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 72.848 | 69.911–81.451 | 47.58 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.175 | 7.967–11.524 | 60.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.654 | 17.761–23.215 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 206.784 | 195.132–220.183 | 49.19 | reference | — | — | — |
| literal-type | 512 | python-reference | 393.671 | 337.236–440.108 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 16.459 | 12.899–22.510 | 61.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 34.213 | 27.228–46.745 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 43.037 | 33.871–55.707 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 513.984 | 468.405–585.861 | 51.19 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 20.253 | 19.065–21.053 | 63.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 64.572 | 48.586–70.934 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 720.896 | 656.287–746.487 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.197 | 21.382–34.832 | 64.56 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.45, rdflib-turbo 0.2.53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
