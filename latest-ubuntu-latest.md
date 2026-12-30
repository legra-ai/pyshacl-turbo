# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T11:18:23.898181+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `9a293385b0741a65137a36eca95d05bd4458620c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.800 | 6.566–6.900 | 83.84 | equal | 10.10× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.656 | 67.947–71.870 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.815 | 19.304–23.034 | 78.77 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.901 | 9.629–10.113 | 84.23 | equal | 16.60× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.337 | 163.338–167.103 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.583 | 32.845–36.457 | 81.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 168.071 | 164.461–280.883 | 93.98 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 734.381 | 727.226–859.048 | 61.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.764 | 42.016–44.627 | 87.25 | equal | 16.78× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1161.175 | 1145.660–1290.100 | 62.04 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.391 | 51.316–54.250 | 88.18 | equal | 22.16× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 226.476 | 216.698–349.839 | 97.77 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.736 | 3.676–3.866 | 75.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.285 | 24.171–24.467 | 61.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.750 | 2.591–2.785 | 80.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.073 | 27.981–28.241 | 97.04 | reference | — | — | — |
| literal-type | 32 | candidate | 3.036 | 3.001–3.753 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.252 | 4.169–4.318 | 97.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.531 | 6.385–6.649 | 178.18 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.686 | 58.330–60.902 | 178.18 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.139 | 4.060–4.211 | 183.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.081 | 7.902–8.310 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.147 | 4.975–5.217 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.518 | 73.524–77.014 | 319.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.392 | 9.039–9.619 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.599 | 17.504–18.534 | 485.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.335 | 199.084–246.794 | 485.74 | reference | — | — | — |
| literal-type | 512 | python-reference | 269.145 | 265.486–314.128 | 971.48 | reference | — | — | — |
| literal-type | 512 | candidate | 13.440 | 12.979–13.857 | 971.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.009 | 23.632–24.953 | 971.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.053 | 32.455–38.820 | 1573.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 385.602 | 377.172–493.956 | 1573.11 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 16.205 | 16.014–17.198 | 1573.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.653 | 45.217–47.022 | 2470.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 507.296 | 504.481–513.012 | 2470.81 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.547 | 23.199–24.130 | 2470.81 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
