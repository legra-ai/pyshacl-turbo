# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T03:37:29.280947+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `d3e39396154902b967c99e1c60d4ccafcdff0be4`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.106 | 9.121–14.842 | 59.14 | equal | 6.29× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.878 | 61.611–73.707 | 59.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 25.333 | 22.259–30.447 | 54.67 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.317 | 16.225–30.385 | 59.67 | equal | 8.87× | — | — |
| pipeline_owlrl | 100 | python-reference | 153.613 | 146.889–156.928 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 40.690 | 37.624–56.962 | 57.02 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 209.739 | 180.219–322.590 | 110.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 853.799 | 674.509–1221.175 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.729 | 44.195–61.870 | 64.83 | equal | 16.83× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1273.089 | 1043.670–1315.184 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 133.513 | 111.767–146.991 | 64.17 | equal | 9.54× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 465.711 | 384.537–551.731 | 120.03 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 30.335 | 26.028–32.488 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 7.632 | 4.881–9.527 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 40.131 | 31.803–53.222 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 6.529 | 6.027–7.043 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 66.592 | 58.463–85.256 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.104 | 6.891–10.476 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 12.365 | 9.985–19.600 | 57.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 71.255 | 67.993–84.154 | 47.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.178 | 15.854–19.822 | 59.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.639 | 184.564–250.390 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 274.406 | 242.320–298.114 | 49.44 | reference | — | — | — |
| literal-type | 512 | candidate | 24.307 | 21.105–29.604 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 386.135 | 356.501–454.736 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 47.062 | 29.994–78.827 | 62.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 571.498 | 451.140–779.806 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 42.276 | 41.090–47.022 | 63.39 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.28, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
