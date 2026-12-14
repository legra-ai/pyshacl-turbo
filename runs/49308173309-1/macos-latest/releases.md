# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T15:29:01.485058+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `4055fd3cbd520ae8aa8563862a315380e8feaa58`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.697 | 7.473–8.178 | 58.77 | equal | 9.78× | — | — |
| pipeline_rdfs | 100 | python-reference | 75.299 | 73.028–76.146 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 34.189 | 24.846–38.782 | 54.56 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.021 | 16.525–28.443 | 59.25 | equal | 8.32× | — | — |
| pipeline_owlrl | 100 | python-reference | 174.917 | 152.538–178.633 | 59.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 38.005 | 30.812–42.834 | 56.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 251.102 | 218.107–300.086 | 107.25 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 856.443 | 759.012–1157.591 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.362 | 57.165–64.049 | 64.55 | equal | 14.19× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1304.463 | 1165.888–1536.531 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 109.993 | 100.525–112.418 | 63.53 | equal | 11.86× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 358.771 | 300.139–443.824 | 116.72 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.812 | 19.839–27.292 | 47.75 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.888 | 3.781–5.986 | 56.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.103 | 27.508–34.552 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 5.908 | 5.365–6.992 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.439 | 51.356–65.609 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.985 | 7.794–13.795 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.672 | 8.205–12.327 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.338 | 63.903–76.527 | 47.75 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.935 | 14.509–15.825 | 59.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 165.192 | 161.227–183.561 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 220.428 | 206.115–228.199 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 22.518 | 20.992–23.801 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 388.981 | 334.434–448.300 | 51.58 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 36.608 | 32.322–41.970 | 62.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 639.141 | 592.843–795.362 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 59.707 | 51.191–70.164 | 63.19 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.24, rdflib-turbo 0.2.0a69

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
