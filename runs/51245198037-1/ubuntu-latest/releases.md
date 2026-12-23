# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-23T04:37:38.134061+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `26c3f86f70edfcbb750057cee24fe1dda2dcf9fa`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.043 | 7.687–8.242 | 80.36 | equal | 11.97× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.254 | 95.319–98.777 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.704 | 24.969–28.732 | 79.44 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.944 | 11.787–14.789 | 81.24 | equal | 18.56× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.739 | 219.733–231.496 | 55.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.043 | 41.258–45.740 | 82.68 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 210.465 | 202.692–308.889 | 94.47 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1009.371 | 1001.495–1094.721 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.692 | 53.111–56.162 | 83.86 | equal | 18.46× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1538.158 | 1522.143–1641.404 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.343 | 64.024–65.664 | 85.14 | equal | 23.91× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 265.762 | 262.660–371.985 | 98.98 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.354 | 4.275–4.471 | 77.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.744 | 32.365–34.880 | 61.59 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.071 | 2.963–3.252 | 77.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.781 | 37.312–37.977 | 110.72 | reference | — | — | — |
| literal-type | 32 | candidate | 3.436 | 3.349–3.537 | 110.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.788 | 4.704–4.882 | 110.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.993 | 7.763–8.482 | 171.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.524 | 78.862–81.870 | 171.70 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.817 | 4.734–4.974 | 182.92 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.688 | 9.533–9.792 | 319.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.907 | 5.786–6.016 | 319.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.764 | 98.512–100.562 | 319.42 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.867 | 10.464–11.096 | 485.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.436 | 21.163–21.904 | 485.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 270.680 | 268.037–304.772 | 485.61 | reference | — | — | — |
| literal-type | 512 | python-reference | 347.636 | 344.833–381.217 | 953.66 | reference | — | — | — |
| literal-type | 512 | candidate | 15.518 | 14.990–15.734 | 953.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.629 | 29.344–30.113 | 953.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.328 | 37.848–38.597 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 511.377 | 508.461–602.441 | 1558.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.450 | 18.052–18.940 | 1558.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.363 | 52.897–54.188 | 2470.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 689.887 | 673.253–695.272 | 2470.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.910 | 27.343–28.157 | 2470.38 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
