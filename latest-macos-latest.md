# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2027-01-01T13:38:23.881645+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.251 | 5.218–9.705 | 63.30 | equal | 13.54× | — | — |
| pipeline_rdfs | 100 | python-reference | 84.668 | 73.146–100.840 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 16.964 | 14.992–22.933 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.001 | 8.748–10.819 | 63.72 | equal | 15.42× | — | — |
| pipeline_owlrl | 100 | python-reference | 138.760 | 127.788–151.346 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.177 | 27.853–33.460 | 62.73 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 174.532 | 141.780–236.399 | 77.88 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 874.768 | 736.676–1192.907 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 45.764 | 41.597–84.304 | 68.81 | equal | 19.11× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1251.523 | 1138.902–1386.065 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 44.279 | 41.311–55.425 | 67.95 | equal | 28.26× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 196.454 | 193.474–255.901 | 79.00 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1874.025 | 1789.191–1984.384 | 266.92 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 23125.641 | 17567.430–26090.033 | 140.69 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 386.409 | 357.820–669.172 | 133.69 | equal | 59.85× | — | — |
| pipeline_owlrl | 10000 | python-reference | 10617.558 | 10346.196–11498.684 | 149.86 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 475.560 | 441.739–809.352 | 117.62 | equal | 22.33× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2536.863 | 2305.144–2866.829 | 267.98 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.934 | 3.785–4.262 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.000 | 21.235–26.644 | 47.73 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.695 | 2.578–2.875 | 59.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.211 | 4.037–5.074 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.932 | 2.665–3.752 | 59.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.905 | 26.885–31.553 | 47.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.099 | 3.994–4.580 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.600 | 5.623–6.883 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.837 | 53.492–62.755 | 47.69 | reference | — | — | — |
| literal-type | 128 | python-reference | 75.274 | 70.547–80.883 | 47.69 | reference | — | — | — |
| literal-type | 128 | candidate | 5.336 | 4.978–5.851 | 59.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.479 | 6.935–10.039 | 57.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.198 | 15.690–25.391 | 60.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 183.923 | 181.549–211.078 | 49.36 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.766 | 8.384–9.793 | 62.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 22.865 | 19.826–23.903 | 60.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 288.922 | 228.281–298.273 | 49.72 | reference | — | — | — |
| literal-type | 512 | candidate | 12.996 | 12.034–17.296 | 62.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 14.742 | 12.481–16.169 | 64.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 354.239 | 339.729–437.743 | 51.64 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 35.354 | 26.446–45.681 | 63.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 41.766 | 41.308–49.709 | 63.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 19.858 | 19.192–21.149 | 65.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 476.889 | 460.309–508.683 | 52.20 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
