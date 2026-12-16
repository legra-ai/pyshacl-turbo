# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T00:26:28.925907+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `528182668793569dbd271ee071f766b3a8a3d872`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.798 | 9.576–10.124 | 79.60 | equal | 9.86× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.558 | 95.366–100.138 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.416 | 27.304–32.470 | 54.37 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.121 | 20.670–21.395 | 80.20 | equal | 10.48× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.309 | 220.706–225.120 | 55.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.587 | 41.386–45.912 | 54.30 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 274.744 | 265.543–364.604 | 82.24 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1021.106 | 1005.848–1112.440 | 60.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 69.031 | 67.737–69.971 | 83.53 | equal | 14.79× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1550.861 | 1534.919–1648.402 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 129.220 | 127.990–130.795 | 84.04 | equal | 12.00× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 369.921 | 363.897–452.265 | 88.56 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.361 | 31.897–32.784 | 52.43 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.903 | 4.836–5.536 | 77.10 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.536 | 36.931–37.817 | 86.30 | reference | — | — | — |
| literal-type | 32 | candidate | 5.456 | 5.390–5.540 | 95.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.600 | 78.915–81.291 | 120.80 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.390 | 8.276–8.656 | 136.18 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.192 | 10.071–10.298 | 231.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.703 | 98.434–107.139 | 231.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.007 | 21.528–22.107 | 342.42 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 273.527 | 266.562–304.065 | 342.42 | reference | — | — | — |
| literal-type | 512 | python-reference | 350.446 | 346.880–382.436 | 656.53 | reference | — | — | — |
| literal-type | 512 | candidate | 29.661 | 29.346–30.319 | 656.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 514.069 | 509.705–590.243 | 1064.82 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 39.303 | 38.496–39.990 | 1064.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 661.788 | 661.694–668.122 | 1661.23 | reference | — | — | — |
| literal-type | 1000 | candidate | 54.429 | 53.753–55.791 | 1661.23 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
