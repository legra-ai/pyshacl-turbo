# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T20:05:12.661963+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `0d45082a5131469962254f7e19e0e302dc50b514`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.541 | 6.415–6.690 | 82.06 | equal | 10.49× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.610 | 68.197–71.348 | 55.57 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.595 | 19.248–22.559 | 78.22 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.707 | 9.251–12.753 | 82.60 | equal | 16.74× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.523 | 160.920–163.344 | 55.83 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.821 | 30.808–36.391 | 81.09 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 158.887 | 156.831–244.085 | 93.37 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 710.532 | 707.475–802.123 | 60.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.996 | 43.016–45.183 | 85.50 | equal | 16.15× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1142.385 | 1130.080–1260.199 | 62.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.674 | 51.158–52.607 | 86.48 | equal | 22.11× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 205.910 | 203.796–318.487 | 97.51 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.468 | 3.373–3.713 | 75.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.935 | 23.635–24.319 | 61.68 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.465 | 2.432–2.487 | 78.87 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.949 | 27.750–28.451 | 110.93 | reference | — | — | — |
| literal-type | 32 | candidate | 2.762 | 2.685–2.903 | 110.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.911 | 3.846–4.040 | 110.93 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.228 | 6.145–6.384 | 171.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.563 | 58.152–59.492 | 171.94 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.693 | 3.624–3.764 | 183.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.745 | 7.589–7.805 | 319.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.699 | 4.563–4.740 | 319.63 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 73.296 | 72.574–74.565 | 319.63 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.511 | 8.249–8.628 | 485.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.239 | 17.014–17.273 | 485.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.844 | 196.323–231.554 | 485.86 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.281 | 255.185–288.039 | 953.88 | reference | — | — | — |
| literal-type | 512 | candidate | 12.151 | 11.923–12.441 | 953.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.592 | 23.286–23.835 | 953.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.797 | 31.095–31.961 | 1558.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 372.267 | 367.567–461.717 | 1558.69 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.657 | 14.141–14.802 | 1558.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.323 | 43.446–44.766 | 2470.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 493.802 | 487.006–503.088 | 2470.58 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.514 | 21.077–22.149 | 2470.58 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.29

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
