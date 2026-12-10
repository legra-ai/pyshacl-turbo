# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-10T00:28:21.295305+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.297 | 7.283–16.477 | 58.89 | equal | 6.23× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.141 | 60.297–75.062 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 23.494 | 20.416–30.528 | 54.45 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.488 | 16.286–24.670 | 59.17 | equal | 8.79× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.439 | 145.182–193.305 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.440 | 28.122–36.718 | 56.80 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 206.568 | 194.420–274.321 | 106.86 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 707.229 | 671.104–806.464 | 64.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 68.389 | 61.690–91.915 | 64.62 | equal | 10.34× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1105.270 | 969.475–1220.775 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 86.055 | 80.347–101.255 | 63.77 | equal | 12.84× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 273.744 | 264.832–304.157 | 116.67 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 23.029 | 21.144–25.685 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.558 | 4.341–11.215 | 56.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.969 | 24.664–44.609 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 5.434 | 4.814–8.267 | 56.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.475 | 50.324–59.876 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.530 | 7.144–13.483 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.226 | 8.577–13.032 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 69.695 | 67.126–74.017 | 47.80 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.900 | 17.253–23.233 | 59.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 238.462 | 235.637–267.635 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 246.086 | 234.104–297.605 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 22.948 | 22.425–28.667 | 59.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 417.216 | 357.485–587.603 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 30.779 | 28.888–36.956 | 62.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 480.511 | 466.502–664.443 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 49.056 | 41.679–61.878 | 63.00 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
