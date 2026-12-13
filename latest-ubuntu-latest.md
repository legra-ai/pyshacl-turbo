# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-13T07:34:36.217204+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `84efa3ce459a4cbfc2ea46c97c4bb3d7a9f91b32`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.531 | 7.266–8.777 | 79.67 | equal | 9.21× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.370 | 68.701–73.991 | 55.59 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.709 | 21.196–26.229 | 54.14 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.598 | 16.338–16.796 | 80.29 | equal | 10.00× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.909 | 164.989–166.859 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.976 | 32.409–36.952 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 220.707 | 210.582–302.747 | 82.35 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 728.256 | 710.478–821.416 | 61.04 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 53.988 | 53.233–55.682 | 83.56 | equal | 13.49× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1136.080 | 1128.814–1258.897 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 104.072 | 102.785–105.457 | 84.15 | equal | 10.92× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 292.300 | 283.230–358.428 | 89.12 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.505 | 24.212–24.804 | 52.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.150 | 3.982–4.225 | 77.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.165 | 27.820–28.534 | 86.16 | reference | — | — | — |
| literal-type | 32 | candidate | 4.436 | 4.387–4.527 | 95.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.101 | 58.199–60.593 | 120.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.769 | 6.661–6.905 | 136.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.433 | 8.299–8.675 | 231.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.643 | 73.051–74.250 | 231.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.613 | 17.586–18.039 | 342.32 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.613 | 198.221–234.626 | 342.32 | reference | — | — | — |
| literal-type | 512 | python-reference | 262.254 | 257.435–297.761 | 656.56 | reference | — | — | — |
| literal-type | 512 | candidate | 23.802 | 23.509–24.107 | 656.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 382.787 | 377.331–470.455 | 1064.92 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.319 | 31.447–32.530 | 1064.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 496.006 | 491.517–507.310 | 1661.30 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.339 | 43.402–45.666 | 1661.30 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
