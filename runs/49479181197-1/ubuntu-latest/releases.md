# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T06:42:26.583266+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `c4c400d9427d81d36c5c5c81a93e7b296ea96566`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.010 | 7.856–8.201 | 79.53 | equal | 8.65× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.305 | 68.146–72.005 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.058 | 21.688–26.755 | 54.25 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.119 | 16.896–17.598 | 80.16 | equal | 9.90× | — | — |
| pipeline_owlrl | 100 | python-reference | 169.405 | 166.775–170.957 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 34.212 | 33.553–38.273 | 54.17 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 223.583 | 213.862–324.787 | 82.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 746.056 | 718.606–842.409 | 61.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.473 | 56.644–59.100 | 83.59 | equal | 12.98× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1160.715 | 1113.682–1232.579 | 61.99 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 104.155 | 103.868–104.968 | 84.04 | equal | 11.14× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 292.661 | 290.144–368.493 | 89.02 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 25.493 | 25.275–25.678 | 52.24 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.042 | 3.969–4.190 | 77.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.318 | 28.056–28.512 | 86.24 | reference | — | — | — |
| literal-type | 32 | candidate | 4.472 | 4.406–4.649 | 95.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.582 | 59.323–60.937 | 120.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.762 | 6.650–7.408 | 136.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.273 | 8.087–8.305 | 231.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.361 | 73.401–74.933 | 231.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.769 | 17.634–17.870 | 342.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.779 | 197.354–232.569 | 342.39 | reference | — | — | — |
| literal-type | 512 | python-reference | 257.513 | 255.575–296.910 | 656.54 | reference | — | — | — |
| literal-type | 512 | candidate | 23.800 | 23.753–24.179 | 656.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.260 | 375.871–476.187 | 1064.86 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.446 | 31.923–32.657 | 1064.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 502.767 | 494.047–539.434 | 1661.26 | reference | — | — | — |
| literal-type | 1000 | candidate | 45.242 | 44.764–45.798 | 1661.26 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
