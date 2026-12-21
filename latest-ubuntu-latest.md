# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T16:23:13.341720+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `6cee0499f551e67947335d1efb0f947f066f821f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.846 | 8.539–9.168 | 79.92 | equal | 10.34× | — | — |
| pipeline_rdfs | 100 | python-reference | 91.477 | 88.902–95.790 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 26.670 | 26.178–31.206 | 77.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 21.239 | 20.561–25.049 | 80.84 | equal | 9.82× | — | — |
| pipeline_owlrl | 100 | python-reference | 208.585 | 205.702–224.697 | 55.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 46.097 | 42.668–56.455 | 79.26 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 220.242 | 214.853–298.690 | 93.17 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 932.766 | 924.174–1014.294 | 60.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 61.367 | 60.528–61.955 | 83.49 | equal | 15.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1473.799 | 1460.635–1572.666 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 141.712 | 140.416–143.286 | 84.79 | equal | 10.40× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 294.021 | 289.262–398.435 | 95.80 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 5.475 | 5.196–5.526 | 74.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.068 | 31.371–32.772 | 61.43 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.496 | 4.398–4.616 | 77.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 36.426 | 35.859–37.596 | 110.56 | reference | — | — | — |
| literal-type | 32 | candidate | 5.189 | 5.142–5.317 | 110.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 6.133 | 6.100–6.190 | 110.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 9.134 | 9.000–12.158 | 171.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.376 | 77.906–79.591 | 171.51 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.318 | 8.266–11.252 | 182.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 11.503 | 11.275–11.641 | 319.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 10.580 | 10.365–13.357 | 319.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 97.037 | 95.449–99.982 | 319.07 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.635 | 22.001–23.219 | 485.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 23.276 | 22.963–23.966 | 485.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 262.890 | 254.304–310.905 | 485.26 | reference | — | — | — |
| literal-type | 512 | python-reference | 342.727 | 333.998–386.374 | 953.33 | reference | — | — | — |
| literal-type | 512 | candidate | 30.999 | 29.603–32.275 | 953.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 32.049 | 31.403–32.751 | 953.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 42.801 | 42.054–43.909 | 1558.13 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 502.212 | 485.410–562.418 | 1558.13 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.810 | 41.118–42.111 | 1558.13 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 59.818 | 57.253–60.608 | 2470.04 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 654.715 | 650.750–677.975 | 2470.04 | reference | — | — | — |
| literal-type | 1000 | candidate | 58.345 | 57.369–64.130 | 2470.04 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.32, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
