# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T08:53:24.999572+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `11f5c6bc8c53c048e14ff3101ff109749c48cfd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.958 | 7.396–14.953 | 59.00 | equal | 7.02× | — | — |
| pipeline_rdfs | 100 | python-reference | 62.920 | 59.882–66.650 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.307 | 21.586–26.274 | 54.67 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.639 | 15.725–28.572 | 59.56 | equal | 9.13× | — | — |
| pipeline_owlrl | 100 | python-reference | 161.002 | 146.522–222.382 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 31.914 | 29.558–35.162 | 56.98 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 194.416 | 185.516–281.815 | 110.00 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 670.874 | 637.939–925.423 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.785 | 47.395–73.060 | 64.72 | equal | 12.96× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1145.794 | 1051.695–1297.396 | 66.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 100.257 | 90.396–178.768 | 64.09 | equal | 11.43× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 272.604 | 258.809–353.868 | 120.45 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.594 | 22.502–33.537 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.376 | 4.315–5.385 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.069 | 24.256–35.318 | 47.69 | reference | — | — | — |
| literal-type | 32 | candidate | 4.710 | 4.677–4.876 | 56.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.633 | 51.831–56.601 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.058 | 6.748–9.229 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.539 | 8.698–11.555 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 78.574 | 71.650–83.478 | 47.67 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.665 | 16.574–20.183 | 59.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 209.926 | 197.141–224.791 | 49.33 | reference | — | — | — |
| literal-type | 512 | python-reference | 265.148 | 239.694–301.721 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 28.335 | 26.129–35.183 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 472.453 | 417.167–563.126 | 51.53 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 35.768 | 30.514–36.702 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 530.680 | 492.330–591.865 | 52.09 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.661 | 40.517–48.255 | 63.31 | different | — | logical_inplace_owlrl_different | — |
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
