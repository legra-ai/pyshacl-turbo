# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T15:18:26.970136+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `4055fd3cbd520ae8aa8563862a315380e8feaa58`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.864 | 9.721–10.144 | 79.70 | equal | 9.17× | — | — |
| pipeline_rdfs | 100 | python-reference | 90.497 | 89.796–93.670 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.755 | 27.076–33.101 | 54.25 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.664 | 21.232–22.079 | 80.34 | equal | 9.68× | — | — |
| pipeline_owlrl | 100 | python-reference | 209.808 | 207.894–221.991 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 43.682 | 42.582–47.164 | 54.24 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 279.993 | 270.265–387.838 | 82.43 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 919.610 | 908.493–1028.078 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 69.257 | 68.691–70.942 | 83.65 | equal | 13.28× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1460.876 | 1447.483–1610.334 | 62.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 134.344 | 132.418–136.292 | 84.31 | equal | 10.87× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 378.163 | 370.388–467.024 | 88.79 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 30.974 | 30.699–31.280 | 52.33 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.235 | 5.085–5.315 | 77.32 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.529 | 36.039–37.045 | 86.45 | reference | — | — | — |
| literal-type | 32 | candidate | 5.801 | 5.705–5.941 | 95.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 75.400 | 74.735–76.838 | 120.83 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.837 | 8.696–8.974 | 136.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.852 | 10.578–11.045 | 231.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 95.149 | 94.439–96.047 | 231.72 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.160 | 22.744–23.276 | 342.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 264.295 | 259.578–304.922 | 342.51 | reference | — | — | — |
| literal-type | 512 | python-reference | 335.929 | 335.265–375.803 | 656.62 | reference | — | — | — |
| literal-type | 512 | candidate | 30.872 | 30.341–31.385 | 656.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 489.822 | 483.739–595.809 | 1064.94 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.230 | 40.389–43.256 | 1064.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 649.510 | 644.624–653.742 | 1661.34 | reference | — | — | — |
| literal-type | 1000 | candidate | 56.929 | 56.352–59.816 | 1661.34 | different | — | logical_inplace_owlrl_different | — |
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
