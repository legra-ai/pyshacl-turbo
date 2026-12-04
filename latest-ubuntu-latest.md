# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-04T07:42:56.979144+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `610ec521cbc37f82db51b91794954a04b42cf253`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.835 | 7.743–8.017 | 79.81 | equal | 8.75× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.547 | 68.016–70.986 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.933 | 21.500–28.140 | 54.14 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.616 | 16.507–17.344 | 80.34 | equal | 9.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.473 | 161.305–164.132 | 55.82 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.500 | 32.564–37.093 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 218.650 | 209.379–301.550 | 82.52 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 703.790 | 697.365–798.593 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.689 | 52.675–59.116 | 83.72 | equal | 12.87× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1121.984 | 1116.853–1229.472 | 62.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 103.286 | 102.409–105.349 | 84.44 | equal | 10.86× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 290.625 | 284.792–359.553 | 88.93 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.479 | 24.033–25.288 | 52.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.050 | 4.012–4.204 | 77.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.487 | 28.007–28.780 | 86.41 | reference | — | — | — |
| literal-type | 32 | candidate | 4.494 | 4.468–4.571 | 95.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.761 | 58.320–60.383 | 120.79 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.670 | 6.602–6.852 | 136.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.224 | 8.114–8.295 | 231.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.805 | 74.038–76.643 | 231.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.572 | 17.362–18.493 | 342.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 198.212 | 196.518–230.624 | 342.45 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.140 | 255.679–291.628 | 656.64 | reference | — | — | — |
| literal-type | 512 | candidate | 23.922 | 23.674–24.485 | 656.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.460 | 377.277–481.739 | 1064.91 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.752 | 31.417–32.148 | 1064.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 504.902 | 498.491–511.806 | 1656.26 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.513 | 43.392–43.992 | 1656.26 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.15, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
