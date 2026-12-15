# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T08:05:30.031087+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `11f5c6bc8c53c048e14ff3101ff109749c48cfd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.902 | 6.738–11.221 | 59.17 | equal | 9.04× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.422 | 65.818–82.242 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.732 | 20.952–26.980 | 54.94 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.551 | 16.043–17.619 | 59.64 | equal | 9.80× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.212 | 152.005–236.923 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 44.729 | 33.705–57.462 | 57.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 266.678 | 214.791–326.226 | 111.23 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 826.753 | 734.209–938.579 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.510 | 56.813–82.434 | 64.77 | equal | 12.62× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1473.516 | 1391.104–1659.603 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 126.927 | 100.975–138.337 | 64.20 | equal | 11.61× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 366.892 | 315.271–431.856 | 120.27 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 27.458 | 21.781–36.672 | 47.77 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.812 | 4.198–9.796 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.883 | 27.387–43.850 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 5.185 | 4.852–9.447 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 70.875 | 61.563–75.378 | 47.84 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.317 | 7.395–21.232 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.616 | 8.639–12.786 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 78.246 | 72.040–81.972 | 47.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 24.973 | 23.191–26.381 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 222.484 | 187.607–281.468 | 49.42 | reference | — | — | — |
| literal-type | 512 | python-reference | 289.614 | 256.367–390.112 | 49.72 | reference | — | — | — |
| literal-type | 512 | candidate | 24.283 | 22.119–32.049 | 59.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 426.975 | 361.355–494.887 | 51.66 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.831 | 29.199–36.513 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 464.122 | 421.991–492.023 | 52.19 | reference | — | — | — |
| literal-type | 1000 | candidate | 47.642 | 44.343–60.636 | 63.38 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.26, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
