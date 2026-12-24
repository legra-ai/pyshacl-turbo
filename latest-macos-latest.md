# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T23:18:21.640832+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `59419275eb228c2bd3ec1dc9720fbd6559a33056`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.960 | 5.596–6.286 | 60.11 | equal | 10.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.909 | 58.964–68.090 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.204 | 18.808–21.657 | 61.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.294 | 7.894–12.959 | 60.44 | equal | 18.81× | — | — |
| pipeline_owlrl | 100 | python-reference | 174.837 | 157.612–182.687 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.403 | 30.601–40.913 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 164.812 | 143.051–197.644 | 77.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 680.621 | 635.430–773.208 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.398 | 33.544–44.877 | 65.64 | equal | 16.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1075.449 | 995.479–1214.164 | 66.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 55.960 | 49.892–65.230 | 64.62 | equal | 19.22× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 258.033 | 215.158–346.574 | 78.61 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.224 | 3.955–8.026 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.991 | 23.176–30.738 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.393 | 2.839–6.933 | 57.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.406 | 26.741–38.167 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 4.109 | 3.327–6.075 | 57.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.665 | 4.210–4.988 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.885 | 6.116–14.301 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 84.219 | 70.849–105.646 | 47.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.048 | 4.056–7.093 | 57.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.217 | 7.963–8.900 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.175 | 4.840–6.289 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.435 | 65.099–74.134 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.618 | 7.333–9.320 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.986 | 14.727–18.491 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 193.447 | 192.144–220.802 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 266.877 | 225.055–285.450 | 49.41 | reference | — | — | — |
| literal-type | 512 | candidate | 11.491 | 10.775–20.159 | 60.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.883 | 20.236–30.078 | 59.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.181 | 32.448–37.517 | 62.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 405.992 | 374.561–529.402 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.869 | 12.876–14.308 | 62.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 46.196 | 38.972–58.615 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 496.310 | 467.337–575.754 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.635 | 18.745–20.645 | 63.36 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.40, rdflib-turbo 0.2.30

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
