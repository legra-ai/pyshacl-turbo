# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T18:25:52.877654+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `33bf351739ddc34a3c92470d435a5424db83a742`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.885 | 7.424–16.996 | 59.42 | equal | 11.88× | — | — |
| pipeline_rdfs | 100 | python-reference | 117.393 | 88.722–134.055 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 35.182 | 26.436–44.940 | 60.89 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.565 | 16.538–27.986 | 59.95 | equal | 9.30× | — | — |
| pipeline_owlrl | 100 | python-reference | 182.047 | 175.450–199.803 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 37.786 | 34.039–43.060 | 62.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 188.256 | 162.976–303.557 | 77.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 688.385 | 663.517–747.854 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.651 | 37.892–44.108 | 65.03 | equal | 16.93× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1193.103 | 1004.650–1418.361 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 93.288 | 90.874–115.119 | 64.36 | equal | 12.79× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 202.682 | 186.951–280.707 | 78.27 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.034 | 4.570–5.582 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 41.151 | 38.084–55.951 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.167 | 3.971–9.947 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 34.361 | 26.629–52.478 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 4.895 | 4.108–8.569 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.882 | 4.767–5.202 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 7.025 | 6.904–8.694 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.559 | 55.264–80.788 | 47.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.446 | 6.284–6.781 | 56.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.522 | 8.426–8.641 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.850 | 7.298–9.589 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.875 | 64.686–71.394 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.069 | 15.926–23.294 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.055 | 16.578–17.298 | 59.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 177.923 | 174.572–204.354 | 49.31 | reference | — | — | — |
| literal-type | 512 | python-reference | 223.751 | 215.418–256.907 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 23.007 | 21.874–29.965 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 22.981 | 22.292–23.872 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 31.371 | 29.401–32.329 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 340.695 | 335.567–405.290 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.660 | 29.191–39.713 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 44.588 | 37.337–55.579 | 63.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 515.683 | 501.790–534.687 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 39.028 | 37.010–42.999 | 63.34 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
