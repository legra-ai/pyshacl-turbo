# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T17:21:51.064764+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `b992b579bc68c7c1cb4636657377c19413a3d61d`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.429 | 6.279–6.589 | 79.66 | equal | 10.82× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.562 | 68.995–80.635 | 55.54 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.167 | 18.587–23.178 | 78.77 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.276 | 9.051–12.458 | 81.53 | equal | 17.50× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.373 | 161.381–163.986 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.545 | 31.445–35.648 | 81.14 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 159.009 | 156.320–241.190 | 93.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 704.905 | 702.173–792.014 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 44.236 | 43.306–45.100 | 83.18 | equal | 15.94× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1121.997 | 1111.505–1213.054 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.011 | 51.308–52.763 | 85.53 | equal | 21.57× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 209.272 | 200.980–318.464 | 97.58 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.514 | 3.471–3.639 | 75.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.207 | 24.017–24.584 | 61.65 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.565 | 2.492–2.619 | 77.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.039 | 27.795–28.449 | 110.78 | reference | — | — | — |
| literal-type | 32 | candidate | 2.757 | 2.671–2.795 | 110.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.907 | 3.857–3.951 | 110.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.260 | 6.188–6.415 | 171.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.493 | 58.322–60.663 | 171.79 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.807 | 3.700–3.901 | 183.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.911 | 7.767–8.027 | 319.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.897 | 4.734–4.981 | 319.54 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.745 | 73.939–75.718 | 319.54 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.792 | 8.511–9.074 | 485.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.302 | 17.031–17.422 | 485.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 200.844 | 197.790–238.192 | 485.70 | reference | — | — | — |
| literal-type | 512 | python-reference | 257.416 | 256.276–297.300 | 953.73 | reference | — | — | — |
| literal-type | 512 | candidate | 12.426 | 12.261–13.233 | 953.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.279 | 23.164–23.653 | 953.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.291 | 31.192–31.923 | 1558.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 378.342 | 376.622–468.366 | 1558.57 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.157 | 14.761–15.710 | 1558.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.171 | 43.957–45.817 | 2470.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 511.818 | 507.007–517.853 | 2470.55 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.941 | 21.331–23.652 | 2470.55 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
