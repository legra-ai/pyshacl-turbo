# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T18:49:00.749196+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `17294b7e8c8fd17b1d6986f60230aa40c1e9b7a3`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.298 | 7.983–12.436 | 59.72 | equal | 7.89× | — | — |
| pipeline_rdfs | 100 | python-reference | 81.233 | 68.699–98.276 | 59.56 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 21.094 | 18.244–31.364 | 61.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 10.355 | 9.292–18.874 | 60.20 | equal | 24.19× | — | — |
| pipeline_owlrl | 100 | python-reference | 250.520 | 178.142–290.852 | 59.86 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 51.040 | 43.904–73.274 | 62.59 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 221.865 | 202.115–313.166 | 77.94 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 679.889 | 645.731–734.340 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 36.714 | 34.247–47.823 | 65.20 | equal | 18.52× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1076.285 | 939.197–1543.040 | 66.19 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 58.645 | 42.803–72.318 | 64.23 | equal | 18.35× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 203.861 | 188.156–307.509 | 78.94 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.530 | 3.367–4.075 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.267 | 19.909–23.349 | 47.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.567 | 2.477–3.068 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.877 | 28.880–38.101 | 47.80 | reference | — | — | — |
| literal-type | 32 | candidate | 3.025 | 2.911–4.198 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.947 | 4.486–9.954 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.617 | 6.078–8.128 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.630 | 50.416–66.555 | 47.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.472 | 3.340–3.771 | 57.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.437 | 7.126–7.844 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.593 | 4.263–4.849 | 57.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.525 | 63.358–68.701 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.554 | 8.878–14.068 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.048 | 15.490–21.052 | 59.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.576 | 177.821–213.769 | 49.14 | reference | — | — | — |
| literal-type | 512 | python-reference | 233.290 | 224.305–265.986 | 49.70 | reference | — | — | — |
| literal-type | 512 | candidate | 13.794 | 11.472–16.992 | 59.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.520 | 19.788–21.612 | 59.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 27.527 | 26.278–34.207 | 62.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 374.122 | 335.661–1155.676 | 51.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.620 | 13.243–15.391 | 62.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 38.890 | 37.059–43.374 | 63.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 466.857 | 448.829–518.437 | 52.17 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.416 | 17.860–21.832 | 62.97 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.37, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
