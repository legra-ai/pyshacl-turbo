# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T20:01:09.985806+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `0338c27c0a5436489fdf15775bbb17332268e328`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.176 | 7.981–8.311 | 82.98 | equal | 11.33× | — | — |
| pipeline_rdfs | 100 | python-reference | 92.611 | 91.280–96.242 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.477 | 25.956–30.368 | 77.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.783 | 11.460–11.932 | 83.81 | equal | 17.93× | — | — |
| pipeline_owlrl | 100 | python-reference | 211.211 | 208.455–218.797 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 47.085 | 43.058–48.833 | 80.25 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 218.009 | 214.952–319.358 | 92.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 951.220 | 945.052–1072.818 | 61.04 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.781 | 49.875–51.576 | 86.55 | equal | 18.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1508.524 | 1480.118–1603.107 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 61.619 | 60.694–62.848 | 87.65 | equal | 24.48× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 294.020 | 287.054–420.697 | 96.99 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.609 | 4.492–4.811 | 75.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 30.631 | 30.360–31.659 | 61.65 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.241 | 3.171–3.327 | 79.99 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.509 | 35.193–36.317 | 96.90 | reference | — | — | — |
| literal-type | 32 | candidate | 3.545 | 3.458–3.551 | 96.90 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.238 | 5.134–5.309 | 96.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.333 | 8.248–8.559 | 178.04 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.388 | 76.325–79.272 | 178.04 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.750 | 4.686–4.857 | 182.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.524 | 10.198–10.710 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.000 | 5.840–6.219 | 319.46 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 95.869 | 92.391–97.263 | 319.46 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.696 | 10.304–10.754 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.625 | 22.175–22.771 | 485.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 255.891 | 251.993–302.320 | 485.58 | reference | — | — | — |
| literal-type | 512 | python-reference | 337.980 | 334.268–395.126 | 971.33 | reference | — | — | — |
| literal-type | 512 | candidate | 15.053 | 14.889–15.351 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.363 | 31.065–32.539 | 971.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 42.224 | 41.605–42.508 | 1573.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 508.553 | 492.919–605.144 | 1573.12 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.062 | 17.363–18.331 | 1573.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 58.912 | 58.496–60.220 | 2470.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 656.778 | 650.793–664.538 | 2470.71 | reference | — | — | — |
| literal-type | 1000 | candidate | 26.311 | 25.973–27.754 | 2470.71 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.45, rdflib-turbo 0.2.53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
