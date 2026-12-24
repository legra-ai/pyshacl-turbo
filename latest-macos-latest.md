# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T20:12:15.047546+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `0d45082a5131469962254f7e19e0e302dc50b514`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.754 | 7.180–13.149 | 60.06 | equal | 7.58× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.333 | 63.073–74.204 | 59.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.485 | 17.312–25.098 | 61.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.618 | 9.141–12.704 | 60.56 | equal | 19.28× | — | — |
| pipeline_owlrl | 100 | python-reference | 185.422 | 148.518–205.955 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.480 | 30.294–33.024 | 62.58 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 165.832 | 149.578–224.134 | 77.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 742.168 | 684.309–1062.489 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.334 | 38.560–42.376 | 65.61 | equal | 18.40× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1128.757 | 1079.547–1290.691 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.002 | 46.928–62.429 | 64.33 | equal | 21.71× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 228.639 | 189.661–308.432 | 78.98 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.561 | 3.291–3.904 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.981 | 20.096–23.638 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.626 | 2.366–2.790 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.074 | 25.375–41.068 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 2.841 | 2.562–3.341 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.147 | 3.651–4.379 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.826 | 6.176–8.314 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 49.922 | 49.023–51.863 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.878 | 3.320–6.034 | 57.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.118 | 7.551–9.371 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.040 | 4.969–5.301 | 57.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.640 | 65.754–72.666 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.928 | 7.625–10.224 | 59.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.484 | 15.053–17.782 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 186.217 | 184.286–194.574 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 246.571 | 236.873–279.898 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 12.878 | 10.752–14.050 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.978 | 20.350–26.130 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.133 | 28.512–45.054 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 367.514 | 324.648–434.151 | 51.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.304 | 12.087–15.509 | 62.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.141 | 37.443–43.517 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 475.846 | 452.134–508.465 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.016 | 20.353–29.724 | 63.31 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
