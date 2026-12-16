# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T07:20:19.190009+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `612fcc321e95d0527474da79c6cca95fdf6324f2`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.232 | 6.039–10.976 | 79.31 | equal | 8.20× | — | — |
| pipeline_rdfs | 100 | python-reference | 51.119 | 49.307–97.680 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 16.363 | 16.293–21.044 | 54.07 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.044 | 14.558–15.200 | 80.23 | equal | 8.00× | — | — |
| pipeline_owlrl | 100 | python-reference | 120.309 | 117.829–133.625 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 25.370 | 24.408–29.245 | 54.21 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 166.653 | 160.078–267.209 | 82.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 535.142 | 513.196–622.063 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 45.178 | 44.078–45.693 | 83.55 | equal | 11.85× | — | — |
| pipeline_owlrl | 1000 | python-reference | 879.314 | 844.462–1003.902 | 62.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 102.105 | 96.162–130.116 | 84.16 | equal | 8.61× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 238.830 | 226.501–327.521 | 88.87 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 18.191 | 17.328–18.339 | 52.43 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.592 | 3.497–3.717 | 77.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.156 | 20.290–21.763 | 86.18 | reference | — | — | — |
| literal-type | 32 | candidate | 4.142 | 4.023–4.212 | 95.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.524 | 43.208–45.271 | 120.68 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.349 | 6.213–6.597 | 136.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.633 | 7.507–10.422 | 231.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 55.970 | 55.402–57.446 | 231.63 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.717 | 15.434–15.891 | 342.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 152.604 | 146.291–201.977 | 342.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 191.513 | 187.546–243.796 | 656.57 | reference | — | — | — |
| literal-type | 512 | candidate | 21.210 | 20.982–21.726 | 656.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 288.508 | 281.167–399.004 | 1064.77 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.074 | 28.604–29.314 | 1064.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 391.587 | 374.733–407.319 | 1661.15 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.702 | 41.197–42.475 | 1661.15 | different | — | logical_inplace_owlrl_different | — |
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
