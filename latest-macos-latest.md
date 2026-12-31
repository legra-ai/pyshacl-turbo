# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T07:12:49.956738+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.486 | 6.080–7.135 | 63.09 | equal | 11.08× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.851 | 64.559–89.492 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.504 | 18.366–26.217 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.577 | 8.991–11.500 | 63.55 | equal | 19.82× | — | — |
| pipeline_owlrl | 100 | python-reference | 189.860 | 169.108–255.358 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.859 | 33.897–38.605 | 62.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 197.846 | 183.501–233.196 | 77.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 923.302 | 764.836–1249.301 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 68.234 | 47.673–94.426 | 68.70 | equal | 13.53× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1158.865 | 1054.687–1290.360 | 65.97 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.302 | 43.045–71.743 | 67.77 | equal | 23.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 238.968 | 204.100–342.381 | 78.89 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.969 | 3.628–6.482 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.834 | 21.482–24.002 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.948 | 2.644–3.103 | 58.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.551 | 26.898–39.568 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 3.336 | 2.949–3.842 | 59.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.468 | 4.301–7.153 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.524 | 6.251–8.106 | 57.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.532 | 54.014–71.752 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.963 | 3.805–7.992 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.396 | 7.182–8.963 | 57.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.463 | 4.724–8.968 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 88.977 | 67.148–115.244 | 47.58 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.845 | 8.300–15.472 | 61.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.439 | 16.587–19.071 | 60.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 245.156 | 179.677–284.205 | 49.16 | reference | — | — | — |
| literal-type | 512 | python-reference | 277.357 | 252.018–346.208 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 10.823 | 10.405–12.658 | 62.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.457 | 20.754–22.998 | 60.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 28.434 | 26.382–42.632 | 63.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 348.922 | 315.515–392.174 | 51.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.863 | 12.641–22.861 | 64.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.167 | 36.840–46.704 | 63.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 473.853 | 468.547–490.213 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.569 | 19.468–36.952 | 65.23 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
