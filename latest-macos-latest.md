# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T08:39:45.470281+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `68c64a88263f7841efddc464f7edd1fc2cd3b0df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.062 | 5.827–6.144 | 59.84 | equal | 10.95× | — | — |
| pipeline_rdfs | 100 | python-reference | 66.376 | 64.258–70.403 | 59.17 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 19.776 | 18.796–37.654 | 60.77 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.261 | 15.900–18.692 | 60.31 | equal | 8.64× | — | — |
| pipeline_owlrl | 100 | python-reference | 140.573 | 135.072–185.927 | 59.56 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 29.833 | 27.301–32.456 | 61.94 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 138.845 | 132.685–209.295 | 77.14 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 598.260 | 592.214–699.196 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.689 | 39.319–41.348 | 65.14 | equal | 14.70× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1045.346 | 962.106–1373.244 | 66.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 84.770 | 84.016–103.142 | 64.77 | equal | 12.33× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 176.338 | 168.466–238.647 | 78.08 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.042 | 3.895–4.841 | 56.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.178 | 20.008–25.429 | 47.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.925 | 3.583–6.152 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.227 | 24.310–30.604 | 47.73 | reference | — | — | — |
| literal-type | 32 | candidate | 4.025 | 3.936–4.161 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.684 | 4.598–5.041 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.713 | 6.541–7.019 | 56.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 52.486 | 51.341–57.948 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.005 | 5.918–6.342 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 8.462 | 8.343–8.973 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.562 | 8.256–10.758 | 57.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.216 | 64.996–67.629 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.823 | 16.300–22.100 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 17.348 | 17.168–17.489 | 59.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 187.409 | 172.360–235.600 | 49.03 | reference | — | — | — |
| literal-type | 512 | python-reference | 239.603 | 232.598–274.150 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 21.876 | 21.600–27.802 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 22.313 | 21.716–25.814 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 29.605 | 29.129–35.543 | 62.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 375.832 | 332.966–402.399 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 29.898 | 29.022–35.635 | 63.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 39.030 | 38.753–41.070 | 63.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 433.008 | 429.064–479.082 | 52.14 | reference | — | — | — |
| literal-type | 1000 | candidate | 40.142 | 39.406–42.425 | 63.55 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
