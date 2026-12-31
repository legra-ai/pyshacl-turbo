# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T08:16:57.597095+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.828 | 8.587–9.009 | 91.71 | equal | 10.58× | — | — |
| pipeline_rdfs | 100 | python-reference | 93.384 | 91.609–99.053 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.747 | 25.876–30.827 | 79.61 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.512 | 12.445–13.148 | 92.79 | equal | 17.14× | — | — |
| pipeline_owlrl | 100 | python-reference | 214.434 | 211.106–216.629 | 55.80 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 48.374 | 44.446–50.189 | 82.77 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 223.477 | 221.098–341.969 | 94.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 962.839 | 952.847–1088.710 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.273 | 52.636–54.632 | 95.38 | equal | 17.74× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1507.583 | 1488.286–1635.287 | 62.04 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 64.693 | 63.694–65.841 | 96.58 | equal | 23.30× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 295.970 | 289.217–414.110 | 99.34 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.806 | 4.762–5.275 | 77.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.243 | 31.272–32.654 | 61.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.397 | 3.345–3.586 | 86.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.231 | 36.748–37.839 | 103.78 | reference | — | — | — |
| literal-type | 32 | candidate | 3.782 | 3.742–3.905 | 113.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.324 | 5.249–5.379 | 122.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.491 | 8.319–8.542 | 157.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 77.659 | 76.744–79.984 | 163.33 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.092 | 4.898–5.237 | 185.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.622 | 10.539–10.729 | 321.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.341 | 6.276–6.415 | 321.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 96.646 | 95.205–99.743 | 321.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.263 | 11.059–11.323 | 487.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.909 | 22.529–23.441 | 487.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 261.242 | 259.060–323.896 | 487.84 | reference | — | — | — |
| literal-type | 512 | python-reference | 345.189 | 339.734–397.812 | 955.84 | reference | — | — | — |
| literal-type | 512 | candidate | 15.811 | 15.372–15.881 | 955.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.327 | 31.209–31.862 | 955.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 42.614 | 41.792–43.698 | 1558.50 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 504.838 | 498.508–627.065 | 1558.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.262 | 18.883–19.494 | 1558.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 59.952 | 59.459–60.805 | 2470.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 675.361 | 669.744–679.488 | 2470.50 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.371 | 28.014–28.844 | 2470.50 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
