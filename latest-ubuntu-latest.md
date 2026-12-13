# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T21:31:35.886693+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `22c290661e4296b342142d337708d11370211ac8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.038 | 7.536–8.376 | 79.82 | equal | 9.13× | — | — |
| pipeline_rdfs | 100 | python-reference | 73.389 | 72.328–78.060 | 55.71 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.356 | 21.091–25.748 | 54.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.777 | 17.208–18.295 | 80.41 | equal | 9.41× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.204 | 166.412–170.564 | 55.90 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.084 | 32.338–35.540 | 54.22 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 220.466 | 215.059–304.335 | 82.65 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 736.893 | 728.573–808.642 | 61.18 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.174 | 52.189–54.124 | 83.74 | equal | 13.86× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1186.411 | 1145.291–1266.634 | 62.21 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 108.857 | 108.246–110.403 | 84.45 | equal | 10.90× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 296.202 | 291.459–364.896 | 88.91 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.428 | 24.311–25.286 | 52.57 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.141 | 4.024–4.325 | 77.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.428 | 28.052–29.193 | 86.57 | reference | — | — | — |
| literal-type | 32 | candidate | 4.623 | 4.559–4.693 | 96.07 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.012 | 59.380–61.743 | 120.94 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.950 | 6.676–7.236 | 136.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.709 | 8.355–8.979 | 231.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.734 | 73.733–76.274 | 231.82 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.761 | 17.502–17.888 | 342.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.882 | 202.114–240.592 | 342.67 | reference | — | — | — |
| literal-type | 512 | python-reference | 268.407 | 265.116–304.659 | 656.88 | reference | — | — | — |
| literal-type | 512 | candidate | 24.079 | 23.733–24.184 | 656.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 390.662 | 382.037–457.742 | 1065.07 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.619 | 32.421–33.017 | 1065.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 525.096 | 518.438–531.721 | 1661.55 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.906 | 43.944–45.440 | 1661.55 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.21, rdflib-turbo 0.2.0a68

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
