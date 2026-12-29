# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T09:29:48.071952+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `c4f79e085773a1219fae5995245372c1edf6a8d0`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.189 | 5.974–6.420 | 83.68 | equal | 10.94× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.739 | 67.554–70.608 | 55.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.500 | 18.569–22.833 | 79.18 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.722 | 9.564–9.821 | 84.25 | equal | 16.87× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.979 | 162.004–170.700 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.520 | 31.210–36.467 | 82.23 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.467 | 157.045–260.101 | 94.62 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 718.947 | 708.484–842.476 | 60.88 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.253 | 41.153–43.373 | 87.13 | equal | 17.02× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1132.892 | 1119.693–1257.636 | 62.16 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.016 | 50.279–52.064 | 88.06 | equal | 22.21× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 208.511 | 206.700–321.178 | 98.70 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.482 | 3.413–3.657 | 77.15 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.116 | 23.537–24.585 | 61.63 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.509 | 2.476–2.613 | 80.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.727 | 27.201–28.177 | 96.89 | reference | — | — | — |
| literal-type | 32 | candidate | 2.876 | 2.811–2.888 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.914 | 3.854–3.964 | 96.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.359 | 6.255–6.455 | 178.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.353 | 58.663–59.643 | 178.04 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.952 | 3.815–4.109 | 182.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.983 | 7.717–8.082 | 319.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.983 | 4.865–5.220 | 319.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.863 | 74.162–75.451 | 319.38 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.128 | 8.693–9.279 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.600 | 17.561–17.956 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.832 | 200.572–240.993 | 485.58 | reference | — | — | — |
| literal-type | 512 | python-reference | 261.784 | 258.047–301.113 | 971.33 | reference | — | — | — |
| literal-type | 512 | candidate | 13.180 | 12.772–13.859 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.719 | 23.301–24.093 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.141 | 31.327–32.631 | 1573.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 383.556 | 375.873–497.477 | 1573.09 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.759 | 15.337–16.137 | 1573.09 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.744 | 43.756–45.671 | 2470.65 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 502.993 | 500.919–517.911 | 2470.65 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.126 | 22.752–23.771 | 2470.65 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
