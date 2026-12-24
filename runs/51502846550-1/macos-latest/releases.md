# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T04:13:44.715130+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `59175bf36549f838ee25b6d105bbff15f8146b0b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.810 | 6.408–18.794 | 60.08 | equal | 8.10× | — | — |
| pipeline_rdfs | 100 | python-reference | 79.438 | 69.178–86.795 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 27.223 | 18.000–43.932 | 61.23 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.497 | 9.110–16.480 | 60.53 | equal | 22.84× | — | — |
| pipeline_owlrl | 100 | python-reference | 262.582 | 199.199–345.780 | 59.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 45.002 | 38.499–62.823 | 62.50 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 211.627 | 194.824–323.486 | 77.25 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 827.876 | 774.076–859.765 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 45.069 | 40.944–56.754 | 65.75 | equal | 18.37× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1295.169 | 1162.948–1452.191 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 56.383 | 47.290–61.063 | 64.41 | equal | 22.97× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 236.981 | 219.231–319.528 | 78.80 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 5.951 | 4.382–11.038 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.962 | 22.328–27.464 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.631 | 3.016–4.919 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.747 | 28.301–37.073 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 3.514 | 3.393–5.301 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.007 | 4.174–7.720 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 9.672 | 7.731–27.149 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.226 | 61.630–96.492 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.597 | 3.893–4.950 | 57.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.899 | 8.092–14.268 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.707 | 4.320–5.426 | 57.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 78.437 | 74.195–83.163 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.166 | 8.019–10.854 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.085 | 16.026–23.013 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.499 | 186.234–267.124 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 259.906 | 239.835–306.485 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 13.415 | 11.866–14.754 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.084 | 20.592–26.206 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.422 | 30.564–42.223 | 62.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 460.396 | 427.256–529.290 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.749 | 12.785–23.182 | 62.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 57.229 | 50.258–82.180 | 63.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 513.591 | 470.158–608.128 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.771 | 22.348–32.994 | 63.20 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
