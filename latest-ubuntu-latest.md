# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T15:48:59.317668+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `612fcc321e95d0527474da79c6cca95fdf6324f2`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.168 | 9.848–16.739 | 80.32 | equal | 8.14× | — | — |
| pipeline_rdfs | 100 | python-reference | 90.855 | 90.060–94.369 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 26.874 | 26.492–32.424 | 54.12 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.345 | 21.945–24.949 | 81.02 | equal | 9.48× | — | — |
| pipeline_owlrl | 100 | python-reference | 211.943 | 209.879–217.537 | 55.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 40.663 | 40.505–44.359 | 54.18 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 275.007 | 266.202–409.190 | 82.27 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 935.664 | 929.446–1045.811 | 60.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 73.529 | 70.420–79.016 | 84.52 | equal | 12.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1496.632 | 1486.467–1610.887 | 62.13 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 149.596 | 147.072–160.713 | 84.91 | equal | 10.00× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 379.678 | 365.361–450.617 | 88.83 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3974.710 | 3883.152–4167.429 | 400.51 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 26341.674 | 25633.222–27485.205 | 125.86 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 934.101 | 916.695–1400.665 | 127.36 | equal | 28.20× | — | — |
| pipeline_owlrl | 10000 | python-reference | 14939.026 | 14812.751–15257.804 | 134.73 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1790.035 | 1721.028–2247.235 | 118.91 | equal | 8.35× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 6123.795 | 5912.854–6247.868 | 458.90 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.913 | 31.523–32.576 | 169.40 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.289 | 5.239–5.672 | 169.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 6.229 | 5.924–6.917 | 202.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.259 | 35.999–38.253 | 202.29 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.194 | 8.795–11.600 | 241.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.132 | 76.299–79.067 | 241.02 | reference | — | — | — |
| literal-type | 128 | python-reference | 95.576 | 93.821–97.536 | 329.69 | reference | — | — | — |
| literal-type | 128 | candidate | 11.565 | 10.762–14.559 | 329.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 261.029 | 258.027–320.280 | 440.40 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 24.330 | 23.405–24.768 | 440.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 338.289 | 333.827–383.445 | 753.86 | reference | — | — | — |
| literal-type | 512 | candidate | 32.790 | 32.364–34.536 | 753.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 47.166 | 43.816–54.766 | 1159.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 493.869 | 489.323–592.091 | 1159.66 | reference | — | — | — |
| literal-type | 1000 | candidate | 63.567 | 60.194–68.991 | 1754.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 648.815 | 645.780–656.963 | 1754.06 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
