# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2027-01-01T13:19:07.952448+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.487 | 6.189–6.728 | 89.30 | equal | 10.60× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.785 | 68.095–70.451 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.442 | 18.725–22.218 | 77.28 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.517 | 9.393–9.652 | 90.07 | equal | 17.13× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.000 | 162.818–165.235 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.530 | 31.294–39.644 | 80.12 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 158.021 | 156.795–278.442 | 92.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 721.374 | 714.237–808.385 | 60.96 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.706 | 42.197–43.542 | 92.71 | equal | 16.89× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1148.624 | 1136.839–1266.542 | 62.03 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 52.501 | 51.321–53.876 | 93.82 | equal | 21.88× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 216.644 | 213.364–346.148 | 96.75 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2422.079 | 2400.559–2740.906 | 252.54 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 23562.055 | 23333.722–25525.823 | 126.46 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 549.058 | 516.519–578.544 | 132.50 | equal | 42.91× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11641.294 | 11596.799–11992.099 | 134.66 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 621.571 | 601.487–1118.116 | 134.00 | equal | 18.73× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3304.841 | 3226.932–3487.824 | 257.56 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.683 | 3.623–3.749 | 174.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.125 | 23.998–25.240 | 174.02 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.718 | 2.682–2.814 | 174.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.109 | 4.008–4.289 | 223.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.029 | 3.000–3.227 | 223.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.506 | 28.296–28.822 | 223.27 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.131 | 4.041–4.286 | 281.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.499 | 6.323–6.597 | 281.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 62.557 | 61.937–90.128 | 281.36 | reference | — | — | — |
| literal-type | 128 | python-reference | 75.448 | 74.213–77.600 | 414.34 | reference | — | — | — |
| literal-type | 128 | candidate | 5.242 | 5.046–5.334 | 414.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.100 | 8.029–8.187 | 414.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.080 | 17.902–18.481 | 581.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.982 | 199.802–253.025 | 581.89 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.456 | 8.999–9.497 | 581.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.997 | 23.574–24.771 | 1050.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 269.069 | 265.355–316.706 | 1050.47 | reference | — | — | — |
| literal-type | 512 | candidate | 13.490 | 13.246–13.769 | 1050.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 16.146 | 15.676–16.394 | 1656.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 392.793 | 379.974–494.199 | 1656.33 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.421 | 32.947–34.957 | 1656.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.410 | 44.553–46.414 | 2549.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 23.741 | 23.419–24.693 | 2549.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 510.203 | 508.896–516.398 | 2549.66 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
