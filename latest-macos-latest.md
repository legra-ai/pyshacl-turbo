# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T09:44:06.540749+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b7562f2f2fa61af02183a177084f8d1bb7bca002`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.584 | 6.824–10.517 | 60.73 | equal | 7.42× | — | — |
| pipeline_rdfs | 100 | python-reference | 63.681 | 63.017–69.548 | 59.36 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 31.365 | 17.842–35.874 | 61.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.647 | 8.312–9.859 | 61.08 | equal | 17.50× | — | — |
| pipeline_owlrl | 100 | python-reference | 151.367 | 148.173–156.038 | 59.67 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.512 | 28.447–33.000 | 62.38 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 155.954 | 140.419–208.987 | 77.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 652.792 | 641.095–729.278 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.535 | 35.738–45.991 | 66.27 | equal | 17.87× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1064.369 | 1033.793–1255.153 | 66.22 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.913 | 40.912–48.119 | 65.20 | equal | 24.24× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 199.194 | 184.514–272.292 | 78.69 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.749 | 3.299–4.024 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.343 | 21.307–23.766 | 47.55 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.564 | 2.504–2.884 | 57.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 32.784 | 25.628–42.223 | 47.50 | reference | — | — | — |
| literal-type | 32 | candidate | 3.131 | 2.924–4.359 | 57.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.135 | 3.954–4.206 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.324 | 6.205–6.915 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.688 | 52.781–56.204 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.949 | 3.487–4.113 | 58.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.619 | 7.184–7.785 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.695 | 4.467–4.841 | 58.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.901 | 66.732–82.763 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.411 | 7.987–10.231 | 60.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.035 | 15.494–16.663 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 182.119 | 177.285–211.083 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 237.888 | 229.563–277.196 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 11.410 | 10.704–11.601 | 60.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.620 | 20.915–24.317 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 30.750 | 28.595–42.867 | 62.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 396.365 | 348.544–463.711 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.874 | 12.894–15.049 | 63.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.359 | 41.836–82.743 | 63.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 454.431 | 421.356–685.891 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 17.974 | 16.986–19.680 | 64.09 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.43, rdflib-turbo 0.2.49

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
