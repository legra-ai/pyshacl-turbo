# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T22:58:01.290658+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `67cb22057d18130e551192add19258c3afa6b15e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.520 | 6.374–8.158 | 61.84 | equal | 9.77× | — | — |
| pipeline_rdfs | 100 | python-reference | 73.456 | 68.050–83.175 | 59.33 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 23.412 | 21.327–25.462 | 61.33 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.090 | 8.897–13.158 | 62.25 | equal | 16.22× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.659 | 154.804–165.220 | 59.62 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.347 | 33.898–55.585 | 62.36 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 220.266 | 156.948–266.631 | 77.64 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 736.250 | 710.032–1019.798 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.951 | 40.303–55.798 | 67.16 | equal | 17.14× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1211.130 | 1156.616–1346.281 | 65.94 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.219 | 49.084–58.157 | 66.23 | equal | 23.19× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 267.162 | 216.020–342.784 | 78.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.305 | 4.203–4.490 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.441 | 22.549–25.571 | 47.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.799 | 2.595–4.504 | 58.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.231 | 24.961–28.874 | 47.52 | reference | — | — | — |
| literal-type | 32 | candidate | 3.952 | 2.865–6.206 | 58.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.056 | 4.812–5.897 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.172 | 6.119–7.922 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 62.367 | 52.221–66.248 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.469 | 3.914–5.327 | 58.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.861 | 8.619–12.437 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.205 | 5.020–8.156 | 58.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 78.730 | 72.986–81.456 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.292 | 8.989–11.135 | 61.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 24.132 | 18.642–31.345 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 224.004 | 207.583–242.479 | 49.11 | reference | — | — | — |
| literal-type | 512 | python-reference | 295.404 | 260.615–430.953 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 12.596 | 11.228–13.698 | 61.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.569 | 21.357–26.397 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 37.953 | 31.951–43.239 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 425.828 | 367.829–491.246 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.414 | 14.236–15.848 | 63.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 46.816 | 42.363–51.958 | 63.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 669.255 | 491.539–829.188 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.066 | 22.516–31.255 | 64.62 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.53, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
