# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T00:47:40.980024+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `234c4cd944acd4f59e04217dfc715bf1fbd5d82c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.543 | 5.461–5.784 | 62.67 | equal | 11.61× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.358 | 57.798–73.098 | 59.27 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.882 | 16.357–19.165 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.512 | 8.340–9.236 | 63.23 | equal | 16.54× | — | — |
| pipeline_owlrl | 100 | python-reference | 140.828 | 138.935–160.642 | 59.56 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.199 | 28.152–30.983 | 62.47 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 151.911 | 134.519–196.630 | 77.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 647.771 | 611.920–752.423 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.329 | 33.978–36.050 | 68.64 | equal | 18.87× | — | — |
| pipeline_owlrl | 1000 | python-reference | 987.931 | 979.969–1059.866 | 65.75 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.335 | 42.002–47.661 | 67.47 | equal | 22.80× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 176.576 | 172.707–242.912 | 78.75 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.426 | 3.356–3.486 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.820 | 20.709–20.993 | 47.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.590 | 2.454–2.696 | 58.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.698 | 25.439–26.635 | 47.28 | reference | — | — | — |
| literal-type | 32 | candidate | 2.725 | 2.681–2.776 | 58.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.860 | 3.806–4.867 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.938 | 5.836–7.155 | 57.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.722 | 50.728–53.717 | 47.38 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.631 | 3.543–3.721 | 59.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.267 | 7.113–7.446 | 57.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.015 | 4.903–5.290 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.098 | 63.444–64.892 | 47.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.872 | 7.656–7.991 | 61.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.954 | 15.618–17.418 | 59.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 173.441 | 170.948–220.263 | 49.02 | reference | — | — | — |
| literal-type | 512 | python-reference | 225.651 | 221.439–301.865 | 49.41 | reference | — | — | — |
| literal-type | 512 | candidate | 11.195 | 10.848–11.453 | 62.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.860 | 20.706–21.000 | 60.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.816 | 27.488–28.926 | 63.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 324.464 | 322.582–384.041 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.021 | 12.909–13.447 | 64.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 37.727 | 36.905–40.785 | 63.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 435.905 | 423.818–486.767 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.022 | 18.182–19.130 | 65.19 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.56, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
