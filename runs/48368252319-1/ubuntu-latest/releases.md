# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T18:16:07.882597+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.532 | 5.368–5.745 | 80.00 | equal | 8.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 48.221 | 47.776–49.616 | 55.49 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 14.793 | 14.636–17.486 | 54.27 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.791 | 13.570–13.866 | 80.52 | equal | 8.28× | — | — |
| pipeline_owlrl | 100 | python-reference | 114.209 | 113.505–116.290 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 23.367 | 22.840–25.305 | 54.33 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 150.794 | 146.096–229.899 | 82.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 496.839 | 490.978–571.554 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.537 | 39.558–41.064 | 83.86 | equal | 12.26× | — | — |
| pipeline_owlrl | 1000 | python-reference | 777.758 | 773.907–875.554 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 88.639 | 88.146–89.715 | 84.16 | equal | 8.77× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 201.347 | 197.513–262.848 | 88.91 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2492.021 | 2372.433–2587.145 | 400.59 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 12692.745 | 12602.597–12816.663 | 126.96 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 449.934 | 435.113–456.387 | 127.14 | equal | 28.21× | — | — |
| pipeline_owlrl | 10000 | python-reference | 7997.432 | 7947.250–8338.235 | 134.83 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 924.838 | 898.549–1286.686 | 127.97 | equal | 8.65× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 3600.786 | 3571.841–3725.248 | 459.59 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 17.086 | 16.882–17.345 | 169.34 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.208 | 3.169–3.268 | 169.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.776 | 3.725–3.975 | 202.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 20.785 | 20.704–20.881 | 202.18 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.748 | 5.619–5.863 | 240.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.837 | 43.490–43.901 | 240.91 | reference | — | — | — |
| literal-type | 128 | python-reference | 55.589 | 55.354–56.901 | 329.50 | reference | — | — | — |
| literal-type | 128 | candidate | 6.777 | 6.745–6.840 | 329.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 147.832 | 139.388–180.865 | 440.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.304 | 14.943–15.599 | 440.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 185.814 | 179.191–210.644 | 753.64 | reference | — | — | — |
| literal-type | 512 | candidate | 21.277 | 20.958–21.603 | 753.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 28.004 | 27.708–28.478 | 1159.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 276.968 | 268.814–335.733 | 1159.61 | reference | — | — | — |
| literal-type | 1000 | candidate | 36.910 | 36.380–38.552 | 1753.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 346.128 | 340.589–351.977 | 1753.95 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a3, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
