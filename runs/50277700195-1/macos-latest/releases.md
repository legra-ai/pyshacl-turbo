# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-18T12:10:41.195756+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `3474c91d5600863830629596233e85f503741d10`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 13.263 | 9.664–13.920 | 59.05 | equal | 5.03× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.710 | 58.972–94.213 | 59.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.058 | 19.505–22.718 | 54.58 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.580 | 15.383–19.102 | 59.59 | equal | 9.44× | — | — |
| pipeline_owlrl | 100 | python-reference | 156.549 | 150.091–201.010 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 36.929 | 32.082–41.263 | 56.67 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 261.343 | 183.059–296.866 | 108.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 798.173 | 731.007–955.126 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 59.429 | 45.502–67.905 | 64.39 | equal | 13.43× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1178.224 | 1055.731–1391.116 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 107.088 | 93.074–125.446 | 63.78 | equal | 11.00× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 295.198 | 265.237–339.174 | 117.33 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 4102.341 | 3267.879–4879.851 | 680.05 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 25754.000 | 21166.875–38484.622 | 140.61 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 654.117 | 516.808–830.171 | 129.36 | equal | 39.37× | — | — |
| pipeline_owlrl | 10000 | python-reference | 13208.149 | 11829.176–15583.492 | 149.80 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1302.027 | 1043.352–1793.481 | 122.91 | equal | 10.14× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5647.112 | 5095.071–5896.442 | 766.41 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 30.570 | 24.185–65.364 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.963 | 4.830–5.109 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.516 | 5.042–6.230 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.303 | 24.110–25.864 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.800 | 6.718–7.022 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.788 | 52.070–60.878 | 47.64 | reference | — | — | — |
| literal-type | 128 | python-reference | 93.017 | 79.322–122.431 | 47.62 | reference | — | — | — |
| literal-type | 128 | candidate | 10.183 | 9.914–13.348 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 193.239 | 176.022–211.278 | 49.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.538 | 19.466–32.073 | 59.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 280.992 | 264.700–330.802 | 49.55 | reference | — | — | — |
| literal-type | 512 | candidate | 35.571 | 26.894–38.684 | 59.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 44.326 | 34.441–60.830 | 62.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 452.250 | 395.801–618.926 | 51.48 | reference | — | — | — |
| literal-type | 1000 | candidate | 51.441 | 44.540–75.453 | 63.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 586.187 | 483.716–675.275 | 51.86 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.31, rdflib-turbo 0.2.8

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
