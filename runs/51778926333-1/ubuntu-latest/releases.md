# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-25T11:52:10.965445+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `e30e35f9c4b553af1b830c3418a54283ff5a533a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.519 | 5.410–5.897 | 81.47 | equal | 9.29× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.280 | 50.931–54.092 | 55.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.819 | 14.524–17.354 | 78.14 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.664 | 7.550–7.811 | 82.99 | equal | 15.53× | — | — |
| pipeline_owlrl | 100 | python-reference | 118.995 | 116.757–122.960 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.993 | 26.294–29.463 | 81.29 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 124.868 | 123.283–228.225 | 93.45 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 533.091 | 529.689–650.066 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.145 | 34.332–36.837 | 84.91 | equal | 14.75× | — | — |
| pipeline_owlrl | 1000 | python-reference | 841.986 | 818.483–956.152 | 62.15 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 41.252 | 40.423–43.406 | 86.70 | equal | 20.41× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 169.196 | 163.999–297.793 | 97.54 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1951.931 | 1787.991–2054.308 | 249.61 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 13761.413 | 13555.796–13918.200 | 126.35 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 430.806 | 410.796–883.198 | 124.73 | equal | 31.94× | — | — |
| pipeline_owlrl | 10000 | python-reference | 9095.726 | 8972.466–9455.639 | 134.61 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 489.153 | 456.288–856.613 | 127.05 | equal | 18.59× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2585.088 | 2517.413–2794.167 | 259.37 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 2.977 | 2.922–3.048 | 178.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 17.862 | 17.389–18.647 | 178.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 1.865 | 1.834–1.933 | 178.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.192 | 3.104–3.314 | 227.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.108 | 2.037–2.216 | 227.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.076 | 20.034–20.279 | 227.84 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.965 | 2.854–3.561 | 285.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.169 | 5.086–5.272 | 285.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 44.036 | 42.587–45.517 | 285.80 | reference | — | — | — |
| literal-type | 128 | python-reference | 53.777 | 53.246–55.892 | 419.00 | reference | — | — | — |
| literal-type | 128 | candidate | 3.822 | 3.697–4.181 | 419.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.971 | 6.766–7.087 | 419.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.840 | 14.283–15.763 | 588.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 148.621 | 142.778–190.056 | 588.52 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.878 | 6.658–7.080 | 588.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.467 | 19.803–20.834 | 1056.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 189.505 | 184.127–224.101 | 1056.70 | reference | — | — | — |
| literal-type | 512 | candidate | 9.768 | 9.598–10.196 | 1056.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 11.788 | 11.205–12.180 | 1656.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 280.882 | 269.225–373.053 | 1656.11 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.514 | 27.048–28.060 | 1656.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.278 | 37.917–39.012 | 2549.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 17.168 | 16.516–17.546 | 2549.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 364.480 | 354.188–372.022 | 2549.59 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
