# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T06:39:18.028605+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.938 | 7.735–8.053 | 91.79 | equal | 11.37× | — | — |
| pipeline_rdfs | 100 | python-reference | 90.280 | 89.345–94.154 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 24.064 | 23.876–29.016 | 77.88 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.471 | 11.251–11.569 | 92.73 | equal | 18.65× | — | — |
| pipeline_owlrl | 100 | python-reference | 213.958 | 212.656–215.825 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.288 | 40.715–45.122 | 80.44 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 200.973 | 198.213–278.615 | 93.28 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 924.774 | 920.659–997.875 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.262 | 50.867–52.310 | 95.47 | equal | 18.04× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1489.659 | 1473.909–1557.484 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 62.473 | 60.994–64.687 | 96.66 | equal | 23.84× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 272.603 | 269.554–370.172 | 96.98 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.372 | 4.260–4.679 | 74.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 30.950 | 30.707–31.499 | 61.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.076 | 3.023–3.425 | 86.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.600 | 36.319–36.791 | 103.89 | reference | — | — | — |
| literal-type | 32 | candidate | 3.345 | 3.320–3.451 | 113.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.838 | 4.819–5.006 | 122.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.798 | 7.690–7.886 | 157.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.175 | 76.476–79.691 | 163.27 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.632 | 4.586–4.811 | 185.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.690 | 9.594–9.772 | 321.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.031 | 5.879–7.320 | 321.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 96.039 | 94.167–97.606 | 321.50 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.300 | 10.124–11.591 | 487.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.561 | 22.349–23.025 | 487.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 257.912 | 251.282–297.031 | 487.71 | reference | — | — | — |
| literal-type | 512 | python-reference | 335.224 | 334.407–369.943 | 955.81 | reference | — | — | — |
| literal-type | 512 | candidate | 15.799 | 15.625–16.137 | 955.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 30.338 | 29.938–30.725 | 955.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 40.884 | 40.707–41.430 | 1558.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 487.840 | 485.307–561.196 | 1558.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.925 | 18.607–19.545 | 1558.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 57.388 | 55.922–58.019 | 2470.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 645.523 | 639.108–650.475 | 2470.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.481 | 26.917–28.175 | 2470.57 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
