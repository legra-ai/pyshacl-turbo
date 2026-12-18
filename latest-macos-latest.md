# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T09:29:18.707878+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `381ec74a7e622c5144400e95e801f477873af40c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.428 | 6.809–9.627 | 59.16 | equal | 8.16× | — | — |
| pipeline_rdfs | 100 | python-reference | 60.578 | 58.257–63.170 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.114 | 18.382–23.021 | 54.72 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.014 | 15.122–18.828 | 59.67 | equal | 10.30× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.966 | 143.277–179.161 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.195 | 31.096–35.881 | 56.92 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 189.275 | 182.647–252.133 | 110.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 653.160 | 627.261–715.329 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.428 | 41.674–50.216 | 64.80 | equal | 14.70× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1037.328 | 997.389–1109.838 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 106.518 | 102.020–109.691 | 64.28 | equal | 9.74× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 252.438 | 245.389–298.803 | 119.86 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.445 | 21.837–22.798 | 47.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.172 | 3.857–4.388 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.163 | 23.722–25.581 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 4.753 | 4.422–5.046 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.928 | 51.274–58.945 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.761 | 6.246–6.931 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.086 | 7.717–8.935 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.826 | 66.039–71.910 | 47.55 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.605 | 15.656–17.182 | 59.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 174.563 | 172.821–203.985 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.250 | 227.681–288.843 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 21.933 | 21.654–22.521 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 366.423 | 331.650–411.470 | 51.36 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.988 | 28.398–37.148 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 418.823 | 412.615–494.795 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.966 | 37.111–43.132 | 63.36 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.31, rdflib-turbo 0.2.8

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
