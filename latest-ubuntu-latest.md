# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T12:49:21.740926+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `5fe6bfb4d8c0cbade22123de0a0e59a422e05b27`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.592 | 8.287–8.772 | 83.94 | equal | 10.84× | — | — |
| pipeline_rdfs | 100 | python-reference | 93.174 | 91.186–96.456 | 55.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 26.538 | 26.103–30.829 | 78.59 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.225 | 11.820–12.646 | 84.44 | equal | 17.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 214.203 | 212.857–219.396 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 48.081 | 43.623–49.261 | 81.65 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 222.002 | 220.158–322.761 | 93.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 958.960 | 951.929–1091.863 | 60.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.981 | 52.003–53.770 | 87.47 | equal | 18.10× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1508.107 | 1497.483–1617.332 | 62.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.744 | 62.903–65.517 | 88.31 | equal | 23.66× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 300.172 | 298.222–457.040 | 98.35 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.719 | 4.581–5.029 | 76.01 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 31.933 | 31.150–32.178 | 61.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.264 | 3.139–3.441 | 79.99 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.328 | 36.015–37.395 | 96.86 | reference | — | — | — |
| literal-type | 32 | candidate | 3.690 | 3.635–3.827 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.332 | 5.152–5.387 | 96.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 8.419 | 8.242–8.573 | 173.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.524 | 77.239–80.538 | 173.41 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.013 | 4.904–5.129 | 182.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 10.479 | 10.259–10.703 | 319.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.248 | 6.115–6.320 | 319.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 98.110 | 96.482–99.489 | 319.43 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.118 | 10.630–11.164 | 485.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 22.756 | 22.265–23.314 | 485.60 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 262.098 | 258.385–308.835 | 485.60 | reference | — | — | — |
| literal-type | 512 | python-reference | 342.726 | 339.603–393.329 | 971.43 | reference | — | — | — |
| literal-type | 512 | candidate | 15.552 | 15.372–15.682 | 971.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 31.485 | 30.718–31.896 | 971.43 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 41.452 | 40.792–42.234 | 1573.11 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 491.884 | 483.767–594.969 | 1573.11 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.433 | 18.214–18.724 | 1573.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 57.893 | 57.800–59.163 | 2470.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 652.927 | 646.448–666.763 | 2470.73 | reference | — | — | — |
| literal-type | 1000 | candidate | 27.339 | 27.037–27.776 | 2470.73 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.55, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
