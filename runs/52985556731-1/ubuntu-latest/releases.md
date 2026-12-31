# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T16:46:26.781264+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.347 | 8.003–8.583 | 89.26 | equal | 11.57× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.584 | 95.973–100.203 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.645 | 25.177–29.881 | 77.08 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.281 | 11.697–15.745 | 89.93 | equal | 18.40× | — | — |
| pipeline_owlrl | 100 | python-reference | 225.952 | 223.133–228.711 | 55.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.258 | 41.397–45.660 | 79.88 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 210.249 | 205.487–304.927 | 92.19 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1013.825 | 1007.925–1111.432 | 61.04 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.851 | 51.444–53.836 | 92.80 | equal | 19.18× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1549.327 | 1531.548–1659.042 | 62.00 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.788 | 61.928–66.453 | 93.70 | equal | 24.29× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 269.366 | 261.787–385.178 | 96.30 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.363 | 4.307–4.450 | 74.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.647 | 32.417–32.748 | 61.52 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.168 | 3.130–3.311 | 83.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.580 | 37.154–37.961 | 103.64 | reference | — | — | — |
| literal-type | 32 | candidate | 3.651 | 3.546–3.794 | 113.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.886 | 4.751–5.114 | 122.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.881 | 7.765–8.091 | 156.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.924 | 78.794–81.734 | 162.96 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.999 | 4.897–5.141 | 184.71 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.772 | 9.693–9.946 | 321.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.308 | 5.933–6.432 | 321.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.647 | 99.021–100.501 | 321.25 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.143 | 10.821–11.388 | 487.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.056 | 21.431–22.988 | 487.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 272.862 | 271.521–310.776 | 487.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 351.219 | 349.172–394.706 | 955.63 | reference | — | — | — |
| literal-type | 512 | candidate | 16.071 | 15.872–16.964 | 955.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.287 | 28.621–29.724 | 955.63 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.789 | 38.417–39.921 | 1558.37 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 523.531 | 517.321–613.841 | 1558.37 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.071 | 18.758–19.536 | 1558.37 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 54.180 | 53.838–54.952 | 2470.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 677.944 | 675.730–682.193 | 2470.50 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.966 | 28.204–29.588 | 2470.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
