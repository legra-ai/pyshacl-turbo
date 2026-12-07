# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-07T15:51:28.484292+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `66b0a1137bd30a7811105fe3cc1b5c406e1a9c96`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.021 | 5.584–6.450 | 58.55 | equal | 9.14× | — | — |
| pipeline_rdfs | 100 | python-reference | 55.026 | 52.146–57.643 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 17.935 | 16.415–21.755 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.047 | 12.469–16.251 | 59.05 | equal | 9.51× | — | — |
| pipeline_owlrl | 100 | python-reference | 133.514 | 127.308–140.540 | 59.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 26.398 | 24.325–31.799 | 57.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 169.619 | 157.881–212.130 | 110.70 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 560.434 | 541.953–632.080 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 39.993 | 39.585–41.252 | 64.25 | equal | 14.01× | — | — |
| pipeline_owlrl | 1000 | python-reference | 903.318 | 866.517–949.365 | 65.91 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 82.346 | 76.407–90.842 | 63.64 | equal | 10.97× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 239.088 | 209.314–257.873 | 119.92 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2315.943 | 2102.445–2486.475 | 689.05 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 14342.428 | 14072.791–14605.993 | 140.42 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 462.288 | 441.204–479.646 | 128.47 | equal | 31.02× | — | — |
| pipeline_owlrl | 10000 | python-reference | 9289.268 | 9161.193–10017.811 | 149.56 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 831.134 | 759.411–1134.940 | 121.38 | equal | 11.18× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 3248.759 | 2920.714–3899.213 | 790.77 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 18.946 | 17.947–19.627 | 47.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.599 | 3.287–4.029 | 56.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.264 | 4.017–4.911 | 56.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.012 | 20.400–22.720 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.056 | 5.893–6.928 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.342 | 48.527–54.739 | 47.53 | reference | — | — | — |
| literal-type | 128 | python-reference | 65.808 | 62.647–68.878 | 47.48 | reference | — | — | — |
| literal-type | 128 | candidate | 7.944 | 7.547–8.200 | 56.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 156.641 | 149.156–197.974 | 49.16 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.462 | 13.811–16.179 | 59.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 200.733 | 194.832–231.546 | 49.44 | reference | — | — | — |
| literal-type | 512 | candidate | 18.332 | 17.460–20.095 | 59.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 22.831 | 22.254–24.390 | 62.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 313.151 | 290.360–371.840 | 51.34 | reference | — | — | — |
| literal-type | 1000 | candidate | 33.009 | 31.689–33.496 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 385.745 | 372.919–404.861 | 51.88 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.18, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
