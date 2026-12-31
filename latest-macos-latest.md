# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T15:41:28.636771+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.760 | 5.494–6.997 | 63.22 | equal | 9.46× | — | — |
| pipeline_rdfs | 100 | python-reference | 54.470 | 52.844–61.581 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.584 | 14.030–16.920 | 61.47 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.581 | 7.407–7.918 | 63.70 | equal | 21.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.430 | 150.736–246.808 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.418 | 25.754–32.358 | 62.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 139.265 | 125.477–196.859 | 77.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 593.459 | 571.985–745.678 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 31.945 | 30.662–41.928 | 68.69 | equal | 18.58× | — | — |
| pipeline_owlrl | 1000 | python-reference | 917.645 | 904.871–993.628 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 39.301 | 37.721–45.320 | 67.72 | equal | 23.35× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 212.164 | 170.468–270.394 | 78.92 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.043 | 3.016–4.794 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.444 | 19.085–19.839 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.209 | 2.130–4.083 | 59.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.099 | 21.689–22.464 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 2.369 | 2.300–2.415 | 59.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.377 | 3.305–3.415 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.367 | 5.210–5.636 | 57.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 47.032 | 46.719–47.509 | 47.72 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.209 | 3.109–3.311 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.548 | 6.525–6.930 | 57.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.990 | 3.929–4.070 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 58.819 | 58.096–59.652 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.888 | 6.982–10.625 | 62.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.194 | 14.080–14.508 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 160.665 | 156.218–181.662 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 215.373 | 204.399–271.946 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 11.084 | 9.840–13.877 | 62.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.425 | 22.308–29.048 | 60.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 26.750 | 24.736–32.137 | 63.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 299.680 | 297.868–346.023 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.727 | 11.554–12.429 | 64.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 34.307 | 33.881–37.941 | 63.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 392.071 | 388.237–427.672 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.392 | 17.243–20.246 | 65.39 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
