# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T09:36:05.983656+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b7562f2f2fa61af02183a177084f8d1bb7bca002`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.410 | 6.291–6.659 | 82.45 | equal | 10.70× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.611 | 68.355–71.666 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.561 | 18.860–24.185 | 77.95 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.190 | 8.957–9.588 | 83.14 | equal | 17.74× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.001 | 162.117–165.994 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.195 | 31.906–35.400 | 80.39 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.622 | 156.988–260.129 | 93.32 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 718.809 | 710.001–801.325 | 61.07 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.807 | 39.892–41.723 | 85.86 | equal | 17.61× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1124.260 | 1103.387–1229.580 | 62.01 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.130 | 48.425–50.362 | 87.01 | equal | 22.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 210.495 | 207.710–329.099 | 97.29 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.668 | 3.610–3.849 | 74.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.228 | 23.960–24.589 | 61.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.516 | 2.476–2.554 | 79.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.959 | 27.367–28.616 | 96.77 | reference | — | — | — |
| literal-type | 32 | candidate | 2.743 | 2.654–2.778 | 96.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.942 | 3.837–4.137 | 96.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.315 | 6.062–7.188 | 177.96 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.553 | 58.900–59.735 | 177.96 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.776 | 3.700–3.859 | 182.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.852 | 7.703–8.069 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.721 | 4.626–4.837 | 319.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.595 | 72.675–74.671 | 319.34 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.596 | 8.442–8.768 | 485.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.201 | 16.905–17.341 | 485.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.854 | 197.933–237.710 | 485.48 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.437 | 256.274–290.640 | 971.34 | reference | — | — | — |
| literal-type | 512 | candidate | 12.368 | 12.013–13.101 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.434 | 23.009–23.908 | 971.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.372 | 31.032–32.430 | 1573.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.146 | 381.154–491.201 | 1573.14 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.769 | 14.403–15.026 | 1573.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.645 | 44.026–45.623 | 2470.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 505.959 | 502.177–512.312 | 2470.59 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.832 | 21.249–22.218 | 2470.59 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
