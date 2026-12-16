# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T00:36:58.757071+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `528182668793569dbd271ee071f766b3a8a3d872`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 11.296 | 8.454–13.801 | 59.05 | equal | 7.14× | — | — |
| pipeline_rdfs | 100 | python-reference | 80.630 | 67.316–93.171 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.959 | 20.250–28.684 | 54.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.774 | 16.244–17.871 | 59.52 | equal | 9.02× | — | — |
| pipeline_owlrl | 100 | python-reference | 151.260 | 148.253–173.077 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 39.455 | 32.761–57.178 | 57.02 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 195.249 | 187.446–283.732 | 109.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 669.115 | 632.058–831.284 | 64.92 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 57.822 | 55.897–80.479 | 64.50 | equal | 11.57× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1551.679 | 1439.219–1934.790 | 65.94 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 145.584 | 129.460–171.739 | 63.88 | equal | 10.66× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 413.412 | 345.197–553.006 | 120.12 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.045 | 21.067–25.513 | 47.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.342 | 4.947–8.147 | 56.53 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 33.383 | 28.697–39.932 | 47.72 | reference | — | — | — |
| literal-type | 32 | candidate | 7.780 | 5.742–10.416 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 72.465 | 62.456–99.604 | 47.48 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.166 | 7.503–12.025 | 56.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.335 | 9.564–13.134 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 82.978 | 79.650–117.827 | 47.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 20.507 | 16.618–27.219 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 242.789 | 220.277–289.058 | 49.36 | reference | — | — | — |
| literal-type | 512 | python-reference | 401.606 | 302.152–464.778 | 49.39 | reference | — | — | — |
| literal-type | 512 | candidate | 29.576 | 27.132–40.655 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 467.227 | 389.894–637.645 | 51.30 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 36.210 | 33.321–44.433 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 515.296 | 488.424–775.399 | 52.16 | reference | — | — | — |
| literal-type | 1000 | candidate | 37.846 | 36.428–39.737 | 63.22 | different | — | logical_inplace_owlrl_different | — |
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
