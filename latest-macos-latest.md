# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-27T14:07:13.287363+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a8dc8801157140e801dea294ef85cf48adad4461`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.387 | 6.071–8.515 | 60.77 | equal | 8.41× | — | — |
| pipeline_rdfs | 100 | python-reference | 53.713 | 53.117–55.723 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 14.204 | 14.075–16.471 | 61.30 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.156 | 6.938–7.366 | 61.16 | equal | 18.18× | — | — |
| pipeline_owlrl | 100 | python-reference | 130.132 | 128.531–167.721 | 59.73 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.532 | 27.751–33.759 | 62.42 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 151.151 | 130.017–209.498 | 77.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 600.536 | 586.847–664.223 | 64.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 32.845 | 30.218–34.370 | 66.27 | equal | 18.28× | — | — |
| pipeline_owlrl | 1000 | python-reference | 917.327 | 900.773–1246.837 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 37.921 | 36.752–42.062 | 65.09 | equal | 24.19× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 174.290 | 155.717–228.840 | 78.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.149 | 2.994–3.283 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.213 | 18.997–20.506 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.177 | 2.077–2.770 | 57.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.961 | 21.585–22.156 | 47.56 | reference | — | — | — |
| literal-type | 32 | candidate | 2.487 | 2.280–2.742 | 57.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.104 | 3.839–4.309 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.093 | 5.908–6.348 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 46.779 | 46.361–48.061 | 47.47 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 2.984 | 2.946–3.162 | 58.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.400 | 6.332–7.037 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 3.769 | 3.722–3.973 | 58.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 58.240 | 57.866–59.273 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 6.790 | 6.744–7.849 | 60.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.342 | 14.129–14.424 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 159.454 | 155.512–178.518 | 49.14 | reference | — | — | — |
| literal-type | 512 | python-reference | 208.166 | 205.665–233.320 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 9.802 | 9.494–10.008 | 60.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 18.451 | 18.394–18.596 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 25.196 | 24.579–28.055 | 62.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 302.160 | 300.241–351.829 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.413 | 11.242–11.641 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 34.226 | 33.970–40.401 | 63.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 404.845 | 394.339–428.280 | 51.91 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.128 | 19.883–21.050 | 64.12 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
