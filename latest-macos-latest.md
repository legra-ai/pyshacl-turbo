# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-17T11:32:20.829087+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `83fe1c049705078ae51462d157d900ef68df6489`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.627 | 7.927–15.918 | 59.11 | equal | 8.95× | — | — |
| pipeline_rdfs | 100 | python-reference | 113.068 | 91.276–118.899 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 28.525 | 21.629–36.531 | 54.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 23.939 | 18.192–31.098 | 59.67 | equal | 6.65× | — | — |
| pipeline_owlrl | 100 | python-reference | 159.140 | 151.330–175.640 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 38.908 | 32.073–43.071 | 56.73 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 225.147 | 185.120–288.080 | 110.86 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 776.934 | 710.689–907.857 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.484 | 48.987–59.791 | 64.83 | equal | 14.80× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1739.902 | 1192.669–2160.250 | 66.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 149.141 | 99.908–164.307 | 64.27 | equal | 11.67× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 449.786 | 354.559–541.419 | 120.33 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3576.542 | 3275.395–4913.894 | 683.95 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 31648.254 | 23587.889–35904.326 | 140.58 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 573.242 | 491.020–1135.256 | 128.41 | equal | 55.21× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11792.482 | 10811.656–13309.340 | 149.62 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1284.453 | 1054.101–1635.545 | 122.59 | equal | 9.18× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5011.811 | 4790.320–6192.687 | 793.81 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 22.140 | 21.593–28.274 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.467 | 4.293–6.515 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.899 | 4.672–5.551 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.820 | 25.027–32.347 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.969 | 6.910–7.229 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 74.156 | 68.831–80.145 | 47.56 | reference | — | — | — |
| literal-type | 128 | python-reference | 68.663 | 67.248–85.694 | 47.55 | reference | — | — | — |
| literal-type | 128 | candidate | 8.637 | 8.241–12.044 | 57.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.319 | 182.425–220.882 | 49.14 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.774 | 17.951–27.594 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 244.493 | 227.681–268.176 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 23.824 | 22.893–24.647 | 59.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 45.069 | 32.197–65.944 | 62.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 412.250 | 386.529–572.322 | 51.44 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.171 | 41.295–63.492 | 63.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 533.549 | 464.555–629.917 | 51.94 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.29, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
