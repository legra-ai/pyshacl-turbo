# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T10:33:40.426060+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `c4f79e085773a1219fae5995245372c1edf6a8d0`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.631 | 6.541–6.919 | 83.58 | equal | 10.28× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.144 | 67.905–71.666 | 55.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.199 | 18.610–22.583 | 78.21 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.590 | 8.937–10.103 | 84.14 | equal | 16.78× | — | — |
| pipeline_owlrl | 100 | python-reference | 160.892 | 159.513–165.353 | 55.74 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 33.431 | 30.899–34.994 | 81.04 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 164.455 | 157.247–294.970 | 93.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 729.659 | 709.962–800.628 | 61.04 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.861 | 40.656–43.466 | 87.07 | equal | 17.02× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1139.747 | 1123.131–1246.302 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.636 | 49.937–51.106 | 88.01 | equal | 22.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 209.065 | 206.056–322.044 | 97.43 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.660 | 3.581–3.716 | 75.35 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.129 | 23.849–24.533 | 61.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.534 | 2.477–2.559 | 79.96 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.035 | 27.590–28.477 | 96.94 | reference | — | — | — |
| literal-type | 32 | candidate | 2.797 | 2.774–2.853 | 96.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.058 | 3.985–4.152 | 96.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.250 | 6.115–6.382 | 178.09 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.641 | 58.857–69.092 | 178.09 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.915 | 3.847–3.997 | 183.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.899 | 7.670–8.091 | 319.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.943 | 4.784–5.149 | 319.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.199 | 73.804–85.669 | 319.40 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.956 | 8.722–9.129 | 485.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.505 | 17.330–17.683 | 485.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.856 | 197.778–235.853 | 485.66 | reference | — | — | — |
| literal-type | 512 | python-reference | 260.759 | 256.311–295.116 | 971.40 | reference | — | — | — |
| literal-type | 512 | candidate | 12.984 | 12.635–13.429 | 971.40 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.661 | 23.363–24.483 | 971.40 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.992 | 31.609–32.277 | 1573.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 381.732 | 375.488–475.168 | 1573.30 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.403 | 14.829–15.861 | 1573.30 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.188 | 43.551–46.833 | 2470.79 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 498.614 | 491.999–501.535 | 2470.79 | reference | — | — | — |
| literal-type | 1000 | candidate | 22.921 | 22.429–23.595 | 2470.79 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.48, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
