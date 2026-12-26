# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T11:26:44.413887+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `d99eb29f35453dc0bcdb50cac6fff16c99e3224c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.864 | 6.634–7.219 | 80.91 | equal | 8.73× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.927 | 59.269–62.070 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.262 | 16.745–20.553 | 77.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.482 | 9.266–13.065 | 81.61 | equal | 14.93× | — | — |
| pipeline_owlrl | 100 | python-reference | 141.572 | 139.593–145.060 | 55.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.564 | 29.822–33.835 | 79.81 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 143.016 | 138.066–249.535 | 92.81 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 640.984 | 610.505–775.414 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.290 | 41.692–44.117 | 84.40 | equal | 14.81× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1018.754 | 1001.468–1138.773 | 62.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.622 | 49.382–52.914 | 85.42 | equal | 19.73× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 206.896 | 204.873–350.404 | 96.49 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2286.653 | 2068.019–2479.099 | 252.54 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 16440.438 | 16170.301–17056.669 | 126.41 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 560.494 | 523.261–1119.189 | 124.19 | equal | 29.33× | — | — |
| pipeline_owlrl | 10000 | python-reference | 10449.823 | 10277.721–10803.711 | 134.56 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 646.440 | 572.901–1271.986 | 125.92 | equal | 16.17× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3366.426 | 3292.608–3520.147 | 257.94 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.883 | 3.849–4.109 | 164.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.118 | 21.997–22.314 | 164.21 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.797 | 2.739–2.878 | 164.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.534 | 4.399–4.631 | 213.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.051 | 2.909–3.103 | 213.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.271 | 25.130–25.748 | 213.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.126 | 3.876–4.330 | 271.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.816 | 6.776–7.039 | 271.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.095 | 52.815–55.799 | 271.50 | reference | — | — | — |
| literal-type | 128 | python-reference | 66.406 | 65.808–67.073 | 404.50 | reference | — | — | — |
| literal-type | 128 | candidate | 5.127 | 4.861–5.284 | 404.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.578 | 8.242–8.618 | 404.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.416 | 18.845–20.037 | 570.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 181.289 | 180.216–253.626 | 570.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.762 | 8.404–9.075 | 570.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.304 | 24.876–26.221 | 1047.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 237.650 | 232.178–313.958 | 1047.59 | reference | — | — | — |
| literal-type | 512 | candidate | 12.307 | 11.908–12.768 | 1047.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.176 | 14.517–15.663 | 1656.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 347.977 | 342.763–487.907 | 1656.21 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.320 | 33.582–35.390 | 1656.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 48.933 | 47.217–50.876 | 2549.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 22.240 | 21.732–22.832 | 2549.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 453.618 | 445.973–459.896 | 2549.62 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
