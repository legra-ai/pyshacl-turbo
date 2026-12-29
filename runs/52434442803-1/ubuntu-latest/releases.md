# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T02:55:11.717866+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `bdaf93700d52842d5db68f0867ec566c7b923876`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.025 | 5.874–6.209 | 84.23 | equal | 11.38× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.545 | 67.890–70.474 | 55.51 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.666 | 18.223–21.795 | 77.78 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 8.831 | 8.575–9.313 | 84.68 | equal | 18.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.764 | 161.256–173.425 | 55.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.146 | 30.639–33.977 | 80.26 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 158.107 | 154.204–242.836 | 92.95 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 706.238 | 702.078–786.170 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.350 | 39.792–41.657 | 87.86 | equal | 17.08× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1107.868 | 1095.599–1219.752 | 62.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 48.428 | 47.810–49.366 | 88.76 | equal | 22.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 205.086 | 200.973–306.273 | 96.92 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.455 | 3.355–3.499 | 74.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.840 | 23.703–24.544 | 61.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.425 | 2.394–2.474 | 80.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.066 | 27.448–29.051 | 96.81 | reference | — | — | — |
| literal-type | 32 | candidate | 2.691 | 2.661–2.833 | 96.81 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.860 | 3.767–3.904 | 96.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.111 | 6.040–6.203 | 178.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.692 | 57.656–59.318 | 178.00 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.706 | 3.601–3.737 | 182.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.608 | 7.470–7.677 | 319.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.675 | 4.566–4.693 | 319.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.140 | 73.117–74.811 | 319.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.469 | 8.249–8.642 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.904 | 16.734–19.794 | 485.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.785 | 197.482–231.692 | 485.52 | reference | — | — | — |
| literal-type | 512 | python-reference | 258.982 | 254.175–290.016 | 971.37 | reference | — | — | — |
| literal-type | 512 | candidate | 12.091 | 11.909–12.376 | 971.37 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.969 | 22.730–23.400 | 971.37 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.112 | 30.770–31.803 | 1573.14 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 377.050 | 374.647–458.342 | 1573.14 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.430 | 14.174–14.672 | 1573.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 43.796 | 43.193–44.253 | 2470.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 492.919 | 490.209–509.055 | 2470.75 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.605 | 21.239–22.333 | 2470.75 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.47, rdflib-turbo 0.2.55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
