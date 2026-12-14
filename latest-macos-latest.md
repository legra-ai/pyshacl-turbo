# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T16:20:54.449695+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `4055fd3cbd520ae8aa8563862a315380e8feaa58`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.446 | 6.702–9.398 | 58.69 | equal | 7.62× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.375 | 62.705–74.801 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.798 | 20.247–23.919 | 54.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.944 | 16.321–18.088 | 59.25 | equal | 9.63× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.209 | 153.478–202.106 | 59.91 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.419 | 32.019–49.199 | 56.75 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 221.165 | 198.219–278.101 | 107.80 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 711.924 | 666.252–909.802 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 59.133 | 52.753–68.751 | 64.31 | equal | 12.04× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1119.658 | 1041.860–1408.513 | 66.22 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 102.001 | 96.512–109.564 | 63.78 | equal | 10.98× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 321.718 | 285.064–892.757 | 117.27 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.506 | 22.002–25.423 | 47.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.535 | 4.216–6.264 | 56.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.155 | 25.321–27.146 | 47.52 | reference | — | — | — |
| literal-type | 32 | candidate | 5.453 | 5.260–8.799 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.278 | 52.516–58.594 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.718 | 6.496–8.783 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.320 | 7.863–9.124 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 70.202 | 65.617–78.128 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 32.459 | 20.880–44.262 | 59.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 193.757 | 185.680–265.103 | 49.20 | reference | — | — | — |
| literal-type | 512 | python-reference | 253.254 | 243.831–395.668 | 49.45 | reference | — | — | — |
| literal-type | 512 | candidate | 25.307 | 22.908–31.458 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 449.296 | 370.808–574.848 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.835 | 30.956–38.092 | 62.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 538.919 | 491.089–668.280 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 47.367 | 42.684–50.446 | 63.17 | different | — | logical_inplace_owlrl_different | — |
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
