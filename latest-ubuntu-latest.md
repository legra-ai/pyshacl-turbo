# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-01T14:07:34.396327+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `72c0052b6ce7a9f493250651b53b0bdae9bdcf60`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.970 | 7.293–8.148 | 80.23 | equal | 9.12× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.726 | 71.636–75.614 | 55.87 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.192 | 20.831–25.485 | 54.00 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.673 | 16.839–18.098 | 81.05 | equal | 9.25× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.559 | 162.735–168.281 | 56.06 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.706 | 32.412–35.601 | 54.02 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 217.518 | 213.478–300.744 | 82.09 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 730.972 | 726.245–807.562 | 61.34 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.998 | 52.620–54.954 | 84.12 | equal | 13.79× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1133.389 | 1109.025–1217.732 | 62.36 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.222 | 107.421–109.818 | 84.92 | equal | 10.47× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 283.464 | 276.637–348.489 | 88.48 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.840 | 24.535–24.995 | 52.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.124 | 3.943–4.199 | 77.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.276 | 27.923–28.519 | 86.48 | reference | — | — | — |
| literal-type | 32 | candidate | 4.477 | 4.447–4.778 | 95.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.143 | 58.931–60.943 | 120.86 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.749 | 6.661–6.922 | 120.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.313 | 8.195–8.421 | 229.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.689 | 73.240–75.672 | 229.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.270 | 17.199–17.880 | 340.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.286 | 200.617–232.650 | 340.66 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.186 | 258.407–301.185 | 656.76 | reference | — | — | — |
| literal-type | 512 | candidate | 23.699 | 23.648–23.962 | 656.76 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.498 | 373.921–441.327 | 1065.12 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.792 | 32.254–33.315 | 1065.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 501.498 | 490.668–509.221 | 1660.52 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.075 | 44.564–45.473 | 1660.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-historical: owlrl-turbo 0.1.0a2, pyshacl-turbo 0.2.4, rdflib-turbo 0.1.0a2
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
