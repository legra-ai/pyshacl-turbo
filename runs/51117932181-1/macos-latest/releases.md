# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T18:11:31.973069+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b992b579bc68c7c1cb4636657377c19413a3d61d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.584 | 6.820–16.918 | 59.62 | equal | 4.37× | — | — |
| pipeline_rdfs | 100 | python-reference | 55.015 | 54.254–56.957 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.363 | 14.765–17.721 | 61.39 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.719 | 8.211–11.170 | 60.00 | equal | 17.84× | — | — |
| pipeline_owlrl | 100 | python-reference | 155.556 | 141.673–159.777 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.692 | 31.221–34.219 | 62.48 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 162.756 | 148.605–271.354 | 77.92 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 858.100 | 765.590–1367.509 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.957 | 39.879–54.987 | 65.30 | equal | 16.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1230.602 | 993.150–1371.649 | 66.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.535 | 47.162–60.617 | 64.08 | equal | 24.84× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 210.073 | 163.992–244.628 | 78.80 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.712 | 3.349–4.433 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.479 | 20.998–28.654 | 47.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.729 | 2.365–3.041 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.648 | 23.505–28.285 | 47.59 | reference | — | — | — |
| literal-type | 32 | candidate | 3.139 | 2.886–3.920 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.610 | 4.138–5.870 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.286 | 5.593–6.928 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 55.733 | 50.207–68.391 | 47.69 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.417 | 3.363–3.564 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.336 | 7.063–7.478 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.577 | 4.398–7.969 | 57.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 63.643 | 62.127–70.905 | 47.64 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.171 | 8.085–10.076 | 59.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.594 | 14.467–19.420 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.013 | 171.796–253.848 | 49.27 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.631 | 235.902–261.935 | 49.53 | reference | — | — | — |
| literal-type | 512 | candidate | 11.417 | 10.678–14.762 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.876 | 20.615–21.291 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 37.167 | 31.181–45.244 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 368.918 | 348.970–469.513 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 12.620 | 12.005–14.688 | 62.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 37.496 | 36.823–48.458 | 63.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 464.956 | 427.090–514.408 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.475 | 17.922–20.879 | 62.92 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
