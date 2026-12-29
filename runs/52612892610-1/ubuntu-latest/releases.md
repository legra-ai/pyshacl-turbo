# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T21:21:29.671710+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `67cb22057d18130e551192add19258c3afa6b15e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.642 | 6.539–6.829 | 83.80 | equal | 10.30× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.387 | 68.100–71.023 | 55.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.759 | 19.195–22.824 | 78.02 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.624 | 9.411–9.685 | 84.30 | equal | 16.92× | — | — |
| pipeline_owlrl | 100 | python-reference | 162.793 | 161.110–164.260 | 55.68 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.014 | 33.191–37.974 | 80.86 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 160.789 | 157.938–278.517 | 93.20 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 715.726 | 707.033–819.347 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 41.772 | 41.518–44.022 | 87.12 | equal | 17.13× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1138.748 | 1123.942–1276.353 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.040 | 50.602–67.535 | 88.01 | equal | 21.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 213.069 | 209.588–332.476 | 97.37 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.634 | 3.528–3.802 | 75.45 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.217 | 24.042–24.648 | 61.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.806 | 2.654–2.809 | 79.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.241 | 27.891–28.717 | 96.91 | reference | — | — | — |
| literal-type | 32 | candidate | 2.949 | 2.852–3.277 | 96.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.156 | 4.082–4.278 | 96.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.467 | 6.346–6.661 | 178.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.316 | 59.503–61.237 | 178.05 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.018 | 3.944–4.085 | 182.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.994 | 7.761–8.077 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.058 | 4.921–5.194 | 319.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.275 | 73.198–74.860 | 319.41 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.057 | 8.755–9.248 | 485.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.364 | 17.108–17.709 | 485.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.640 | 201.008–243.199 | 485.59 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.195 | 257.433–302.378 | 971.21 | reference | — | — | — |
| literal-type | 512 | candidate | 13.297 | 12.889–13.453 | 971.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.685 | 23.371–24.031 | 971.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.915 | 31.047–32.647 | 1572.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 377.229 | 376.039–482.437 | 1572.97 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.474 | 15.365–16.063 | 1572.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.112 | 43.377–44.879 | 2470.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 502.472 | 498.380–508.364 | 2470.55 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.274 | 22.997–24.258 | 2470.55 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.53, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
