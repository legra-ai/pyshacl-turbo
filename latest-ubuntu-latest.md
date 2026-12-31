# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T00:32:56.316905+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `234c4cd944acd4f59e04217dfc715bf1fbd5d82c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.219 | 7.894–8.477 | 91.59 | equal | 11.58× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.165 | 94.652–99.106 | 55.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.704 | 25.153–28.825 | 77.20 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.676 | 11.557–12.731 | 92.39 | equal | 19.03× | — | — |
| pipeline_owlrl | 100 | python-reference | 222.169 | 220.226–228.400 | 55.85 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 44.362 | 41.663–45.474 | 79.87 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 212.013 | 207.929–311.510 | 92.37 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1015.308 | 1009.162–1108.380 | 60.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.957 | 51.304–53.758 | 94.95 | equal | 19.17× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1520.239 | 1504.719–1629.845 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.443 | 62.475–67.133 | 96.11 | equal | 23.96× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 267.872 | 259.513–373.946 | 96.70 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.339 | 4.302–4.556 | 74.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.807 | 32.584–33.394 | 61.62 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.218 | 3.131–3.321 | 86.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.742 | 37.319–40.577 | 103.88 | reference | — | — | — |
| literal-type | 32 | candidate | 3.668 | 3.509–3.818 | 113.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.857 | 4.734–5.072 | 123.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.955 | 7.824–8.116 | 157.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.778 | 78.613–81.828 | 163.33 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.859 | 4.724–4.956 | 185.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.796 | 9.478–9.996 | 321.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.340 | 6.132–8.315 | 321.60 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 99.629 | 99.102–101.247 | 321.60 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.355 | 11.273–11.869 | 487.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.475 | 21.016–22.913 | 487.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 267.452 | 266.015–305.252 | 487.80 | reference | — | — | — |
| literal-type | 512 | python-reference | 349.370 | 344.266–378.261 | 955.91 | reference | — | — | — |
| literal-type | 512 | candidate | 16.235 | 15.947–16.467 | 955.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.000 | 28.423–31.890 | 955.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.966 | 38.375–39.943 | 1558.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 511.510 | 511.338–603.467 | 1558.56 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.243 | 18.527–20.141 | 1558.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.585 | 53.229–54.304 | 2470.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 664.564 | 657.204–674.545 | 2470.56 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.902 | 28.101–29.715 | 2470.56 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.56, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
