# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T18:28:56.281017+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `35f8501e73afabf94f1ce07b6b7c525a5bfdd67e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.208 | 8.087–8.568 | 83.84 | equal | 11.79× | — | — |
| pipeline_rdfs | 100 | python-reference | 96.753 | 95.023–100.158 | 55.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 25.962 | 25.622–29.985 | 78.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.951 | 11.418–12.473 | 84.35 | equal | 18.74× | — | — |
| pipeline_owlrl | 100 | python-reference | 223.915 | 221.624–226.897 | 55.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.947 | 40.729–45.955 | 81.37 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 210.798 | 209.157–298.770 | 93.83 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 1011.255 | 1000.316–1095.088 | 60.99 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.334 | 50.200–52.320 | 87.24 | equal | 19.70× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1545.221 | 1532.212–1654.081 | 62.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 63.138 | 62.017–64.806 | 87.87 | equal | 24.47× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 271.236 | 267.712–379.191 | 97.91 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.449 | 4.310–4.598 | 75.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 32.574 | 32.164–32.974 | 61.63 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.149 | 3.105–3.272 | 79.87 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.678 | 37.407–38.058 | 97.01 | reference | — | — | — |
| literal-type | 32 | candidate | 3.552 | 3.430–3.797 | 97.01 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 5.006 | 4.851–5.101 | 97.01 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.902 | 7.811–8.257 | 178.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.069 | 79.766–81.730 | 178.03 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.907 | 4.836–5.101 | 183.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.723 | 9.479–10.765 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.256 | 6.147–6.572 | 319.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 101.090 | 100.013–102.027 | 319.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 11.223 | 10.993–11.392 | 485.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 21.102 | 20.851–21.414 | 485.90 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 272.013 | 266.392–305.416 | 485.90 | reference | — | — | — |
| literal-type | 512 | python-reference | 356.868 | 349.513–386.815 | 971.64 | reference | — | — | — |
| literal-type | 512 | candidate | 16.129 | 15.825–16.268 | 971.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.062 | 28.467–29.471 | 971.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.537 | 38.057–40.992 | 1573.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 520.125 | 512.670–607.304 | 1573.39 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.202 | 18.756–19.764 | 1573.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.630 | 53.249–55.127 | 2470.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 673.827 | 667.019–680.594 | 2470.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.547 | 28.178–29.381 | 2470.97 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.51, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
