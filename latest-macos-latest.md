# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T03:24:16.636148+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.005 | 6.631–7.532 | 58.80 | equal | 8.44× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.125 | 58.450–60.729 | 59.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 30.921 | 24.457–41.022 | 54.81 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.104 | 16.037–21.420 | 59.31 | equal | 10.29× | — | — |
| pipeline_owlrl | 100 | python-reference | 176.041 | 150.475–199.368 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 46.481 | 38.964–57.664 | 56.95 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 225.940 | 190.388–320.497 | 110.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 747.412 | 638.098–941.877 | 65.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 56.280 | 44.057–62.866 | 64.55 | equal | 13.28× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1167.144 | 1062.851–1458.403 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 104.956 | 91.774–162.193 | 63.73 | equal | 11.12× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 294.911 | 248.565–342.932 | 120.14 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 43.428 | 31.937–45.845 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.650 | 4.339–10.699 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.216 | 24.006–26.834 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 5.051 | 4.724–5.664 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 56.139 | 53.667–63.718 | 47.62 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.088 | 6.923–7.746 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.718 | 9.019–14.557 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.193 | 63.916–79.188 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.897 | 15.077–16.099 | 59.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 176.452 | 165.665–205.760 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 243.991 | 216.401–294.304 | 49.58 | reference | — | — | — |
| literal-type | 512 | candidate | 20.965 | 19.677–21.303 | 59.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 350.439 | 320.015–386.494 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 27.473 | 27.130–32.624 | 62.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 442.557 | 429.363–493.908 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.835 | 41.041–60.398 | 62.98 | different | — | logical_inplace_owlrl_different | — |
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
