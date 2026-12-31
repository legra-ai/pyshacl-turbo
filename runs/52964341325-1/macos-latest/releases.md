# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T13:21:27.789757+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.003 | 5.594–7.013 | 63.05 | equal | 9.84× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.039 | 57.666–61.955 | 59.44 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.214 | 17.965–22.796 | 61.47 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.243 | 8.962–9.970 | 63.56 | equal | 15.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 142.583 | 140.077–146.626 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.010 | 28.170–31.085 | 62.73 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 161.191 | 128.828–221.042 | 78.11 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 649.198 | 616.475–742.129 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.364 | 33.823–36.228 | 68.47 | equal | 18.89× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1036.743 | 1003.806–1124.017 | 66.12 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.950 | 43.224–54.245 | 67.52 | equal | 22.56× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 180.782 | 174.661–246.237 | 78.84 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1900.041 | 1697.921–2020.805 | 263.36 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 18701.570 | 17420.478–20664.972 | 140.64 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 440.830 | 409.633–488.815 | 133.17 | equal | 42.42× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11611.968 | 11254.999–12464.839 | 149.80 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 515.919 | 498.774–877.915 | 117.39 | equal | 22.51× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3126.544 | 2810.782–3345.156 | 267.16 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.187 | 3.865–5.178 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.138 | 21.414–27.789 | 47.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.203 | 2.799–4.465 | 58.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.129 | 3.967–4.437 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.665 | 3.283–5.908 | 59.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.215 | 25.529–39.178 | 47.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.558 | 3.981–6.044 | 59.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.721 | 6.114–7.199 | 57.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.108 | 57.612–67.986 | 47.77 | reference | — | — | — |
| literal-type | 128 | python-reference | 95.037 | 73.657–116.712 | 47.72 | reference | — | — | — |
| literal-type | 128 | candidate | 5.316 | 5.109–7.108 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.948 | 8.418–9.795 | 57.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.086 | 17.071–21.729 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 207.730 | 186.502–440.776 | 49.33 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.473 | 8.615–15.586 | 61.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.066 | 23.690–39.349 | 60.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 328.213 | 277.805–405.191 | 49.70 | reference | — | — | — |
| literal-type | 512 | candidate | 16.426 | 11.251–17.799 | 62.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.378 | 14.633–19.534 | 64.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 412.428 | 378.420–525.921 | 51.64 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 42.912 | 33.629–59.226 | 63.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 55.658 | 47.885–87.630 | 63.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 23.299 | 20.102–28.630 | 65.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 524.198 | 498.793–644.983 | 52.22 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
