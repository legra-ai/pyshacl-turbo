# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T16:28:32.148532+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `6cee0499f551e67947335d1efb0f947f066f821f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.748 | 6.690–11.856 | 59.45 | equal | 6.20× | — | — |
| pipeline_rdfs | 100 | python-reference | 60.465 | 60.045–64.582 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 27.508 | 18.632–31.952 | 60.64 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 19.328 | 15.992–32.442 | 59.83 | equal | 8.42× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.812 | 145.702–334.290 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 37.843 | 31.217–55.554 | 61.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 187.756 | 173.030–284.546 | 77.17 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 811.506 | 762.366–1035.699 | 65.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.764 | 45.403–75.646 | 65.03 | equal | 14.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1112.217 | 1046.966–1357.095 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 99.323 | 87.805–129.965 | 64.36 | equal | 11.20× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 212.213 | 198.608–287.993 | 78.11 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.843 | 4.215–10.457 | 56.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 25.321 | 21.975–33.190 | 47.38 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.775 | 3.647–6.223 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.351 | 30.193–41.008 | 47.38 | reference | — | — | — |
| literal-type | 32 | candidate | 4.106 | 4.064–5.243 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 7.897 | 4.944–12.062 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 9.739 | 6.988–15.641 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 76.931 | 62.422–120.316 | 47.47 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.855 | 6.157–13.510 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.288 | 8.121–11.609 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.998 | 7.415–8.960 | 56.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.090 | 65.370–80.203 | 47.44 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.682 | 16.544–21.412 | 59.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 23.367 | 16.410–28.713 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.462 | 176.456–229.976 | 49.11 | reference | — | — | — |
| literal-type | 512 | python-reference | 283.230 | 239.597–347.212 | 49.30 | reference | — | — | — |
| literal-type | 512 | candidate | 23.043 | 20.914–25.940 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 22.342 | 21.951–23.461 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 29.702 | 28.691–47.296 | 62.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 379.151 | 344.127–478.006 | 51.25 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.327 | 28.692–37.019 | 62.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 59.335 | 48.400–66.352 | 63.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 482.395 | 451.199–587.047 | 51.83 | reference | — | — | — |
| literal-type | 1000 | candidate | 42.093 | 40.794–44.598 | 63.08 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.32, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
