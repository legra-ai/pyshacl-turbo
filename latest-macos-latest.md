# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T09:30:05.623891+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `5fe40c06803e6629bd0eb27709fc4e0820aeda2b`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.846 | 5.567–6.953 | 60.38 | equal | 12.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 74.346 | 70.464–82.792 | 59.41 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.487 | 18.215–29.011 | 61.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.165 | 8.491–9.642 | 60.78 | equal | 18.37× | — | — |
| pipeline_owlrl | 100 | python-reference | 168.369 | 157.883–215.242 | 59.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.947 | 29.507–38.351 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 228.710 | 197.453–363.403 | 77.80 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 860.965 | 715.915–1157.839 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 45.857 | 38.761–69.999 | 65.89 | equal | 18.77× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1150.743 | 1048.663–1380.686 | 66.08 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.980 | 42.780–64.537 | 64.78 | equal | 24.49× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 223.739 | 206.196–286.473 | 78.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.548 | 3.357–3.730 | 56.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.713 | 19.505–28.627 | 47.67 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.773 | 2.525–3.404 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.595 | 24.390–33.769 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 3.311 | 2.836–6.213 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 7.119 | 4.472–10.593 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.558 | 7.769–9.858 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 71.033 | 63.485–75.017 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.288 | 3.959–4.489 | 57.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.108 | 7.703–8.866 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.264 | 4.897–9.188 | 57.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.966 | 66.947–100.124 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.195 | 8.719–11.481 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.655 | 17.683–24.969 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 192.756 | 182.775–219.863 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 236.356 | 228.536–276.152 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 11.740 | 10.964–12.623 | 60.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.250 | 20.637–24.743 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.635 | 29.515–50.292 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 394.664 | 337.404–415.827 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.380 | 12.897–25.559 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 46.857 | 40.612–58.776 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 502.851 | 484.854–630.968 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 24.463 | 20.819–35.930 | 63.36 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
