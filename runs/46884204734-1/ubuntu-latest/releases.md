# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T13:22:28.284355+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `6915292cacfb406e97b25aa86406b0cefff13ef7`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.095 | 8.847–9.219 | 80.04 | equal | 10.46× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.094 | 94.857–97.419 | 55.71 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.077 | 26.886–31.126 | 54.08 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.233 | 19.951–20.787 | 80.78 | equal | 10.99× | — | — |
| pipeline_owlrl | 100 | python-reference | 222.369 | 220.606–224.628 | 55.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.638 | 41.013–44.890 | 54.10 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 270.662 | 264.695–357.732 | 82.37 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1002.208 | 997.491–1082.753 | 61.14 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.195 | 64.404–65.852 | 83.92 | equal | 15.37× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1521.630 | 1507.474–1615.347 | 62.18 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 124.353 | 124.040–127.326 | 84.73 | equal | 12.24× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 356.577 | 353.437–423.353 | 88.82 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.428 | 32.241–34.066 | 52.35 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.841 | 4.773–4.881 | 77.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.787 | 37.382–38.031 | 86.23 | reference | — | — | — |
| literal-type | 32 | candidate | 5.467 | 5.370–5.517 | 95.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.246 | 79.801–81.407 | 120.60 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.130 | 7.982–8.192 | 120.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.010 | 9.811–10.159 | 229.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.459 | 98.893–100.174 | 229.09 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.064 | 20.801–21.641 | 340.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.444 | 268.468–293.943 | 340.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 349.482 | 345.734–379.853 | 656.35 | reference | — | — | — |
| literal-type | 512 | candidate | 28.764 | 28.499–29.389 | 656.35 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 505.346 | 501.357–567.687 | 1064.60 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.009 | 37.915–38.836 | 1064.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 667.057 | 662.031–671.899 | 1660.24 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.655 | 52.347–54.110 | 1660.24 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.13, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
