# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T23:11:56.860524+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `59419275eb228c2bd3ec1dc9720fbd6559a33056`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.804 | 6.462–10.057 | 80.84 | equal | 10.15× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.082 | 68.191–72.309 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.640 | 18.856–23.074 | 78.94 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.302 | 9.096–11.820 | 81.50 | equal | 17.41× | — | — |
| pipeline_owlrl | 100 | python-reference | 161.929 | 161.159–163.893 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.102 | 32.087–35.859 | 81.34 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 167.045 | 161.642–284.459 | 94.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 718.028 | 707.939–820.611 | 60.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.551 | 43.356–46.253 | 84.39 | equal | 16.12× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1148.586 | 1134.425–1269.049 | 62.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 54.203 | 52.717–57.681 | 85.22 | equal | 21.19× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 217.178 | 210.956–344.911 | 98.22 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.622 | 3.547–3.705 | 75.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.174 | 24.099–24.678 | 61.54 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.625 | 2.504–2.906 | 77.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.844 | 27.310–28.055 | 110.67 | reference | — | — | — |
| literal-type | 32 | candidate | 2.909 | 2.751–3.002 | 110.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.128 | 4.058–4.296 | 110.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.430 | 6.298–6.584 | 171.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.529 | 58.290–60.170 | 171.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.009 | 3.865–4.550 | 182.85 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.073 | 7.822–8.368 | 319.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.975 | 4.897–4.996 | 319.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.463 | 73.541–75.149 | 319.35 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.927 | 8.566–10.032 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.892 | 17.626–18.030 | 485.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 203.313 | 198.790–246.468 | 485.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 262.823 | 259.808–308.069 | 953.52 | reference | — | — | — |
| literal-type | 512 | candidate | 12.493 | 12.100–12.688 | 953.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.916 | 23.405–24.545 | 953.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.915 | 31.698–32.542 | 1558.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.282 | 382.271–489.681 | 1558.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.862 | 14.651–15.309 | 1558.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.185 | 44.472–45.808 | 2470.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 503.966 | 498.213–508.751 | 2470.45 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.232 | 21.666–22.999 | 2470.45 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.40, rdflib-turbo 0.2.30

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
