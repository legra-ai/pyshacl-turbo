# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T03:54:40.747791+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.43.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.680 | 7.469–11.903 | 79.70 | equal | 9.29× | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.403 | 20.951–25.525 | 53.91 | different | — | — | — |
| pipeline_rdfs | 100 | python-reference | 71.361 | 70.712–75.764 | 55.66 | reference | — | — | — |
| pipeline_rdfs | 100 | latest-published | 7.843 | 7.350–7.981 | 76.49 | equal | 9.10× | — | — |
| pipeline_owlrl | 100 | candidate | 17.387 | 16.641–17.904 | 80.25 | equal | 9.61× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.107 | 166.690–171.141 | 55.88 | reference | — | — | — |
| pipeline_owlrl | 100 | latest-published | 17.457 | 16.978–17.881 | 78.02 | equal | 9.57× | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.113 | 31.713–35.078 | 54.04 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 743.732 | 734.048–810.740 | 61.14 | reference | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 214.764 | 208.799–285.703 | 81.97 | different | — | — | — |
| pipeline_rdfs | 1000 | latest-published | 53.844 | 52.813–55.105 | 80.51 | equal | 13.81× | — | — |
| pipeline_rdfs | 1000 | candidate | 54.079 | 53.486–55.833 | 83.71 | equal | 13.75× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1153.585 | 1137.260–1241.885 | 62.29 | reference | — | — | — |
| pipeline_owlrl | 1000 | latest-published | 109.868 | 108.227–110.620 | 82.04 | equal | 10.50× | — | — |
| pipeline_owlrl | 1000 | candidate | 109.410 | 107.588–110.109 | 84.20 | equal | 10.54× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.276 | 280.302–344.265 | 88.57 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2868.595 | 2800.772–3032.101 | 400.20 | different | — | — | — |
| pipeline_rdfs | 10000 | latest-published | 570.318 | 554.116–838.286 | 123.47 | equal | 36.32× | — | — |
| pipeline_rdfs | 10000 | candidate | 555.751 | 543.723–813.988 | 126.77 | equal | 37.28× | — | — |
| pipeline_rdfs | 10000 | python-reference | 20715.763 | 20356.461–20880.322 | 127.07 | reference | — | — | — |
| pipeline_owlrl | 10000 | python-reference | 11700.099 | 11468.713–11880.559 | 135.39 | reference | — | — | — |
| pipeline_owlrl | 10000 | latest-published | 1127.355 | 1110.898–1386.596 | 135.12 | equal | 10.38× | — | — |
| pipeline_owlrl | 10000 | candidate | 1124.785 | 1087.655–1395.106 | 135.12 | equal | 10.40× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 4186.060 | 4081.705–4316.454 | 460.32 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.704 | 24.341–24.934 | 203.91 | reference | — | — | — |
| literal-reflexivity | 32 | latest-published | 4.076 | 3.984–4.155 | 203.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | candidate | 4.112 | 3.990–4.182 | 203.91 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | latest-published | 4.590 | 4.488–4.625 | 253.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.547 | 4.491–4.684 | 253.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.495 | 28.083–28.758 | 253.14 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.880 | 6.731–7.158 | 311.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | latest-published | 6.868 | 6.766–7.137 | 311.17 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.462 | 59.345–61.747 | 311.17 | reference | — | — | — |
| literal-type | 128 | python-reference | 74.733 | 73.563–75.558 | 444.21 | reference | — | — | — |
| literal-type | 128 | candidate | 8.433 | 8.224–8.588 | 444.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | latest-published | 8.438 | 8.204–8.620 | 444.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.826 | 197.995–232.277 | 610.20 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.584 | 17.391–17.765 | 610.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | latest-published | 17.787 | 17.557–18.318 | 610.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | latest-published | 24.094 | 23.915–24.962 | 1079.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | candidate | 24.002 | 23.563–24.448 | 1079.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 259.474 | 257.482–298.449 | 1079.98 | reference | — | — | — |
| literal-reflexivity | 1000 | python-reference | 380.796 | 379.057–449.571 | 1688.25 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.898 | 32.376–33.164 | 1688.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | latest-published | 33.103 | 32.939–33.275 | 1688.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 498.339 | 492.766–501.766 | 2600.10 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.121 | 45.156–46.315 | 2600.10 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | latest-published | 45.925 | 45.200–46.233 | 2600.10 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-historical: owlrl-turbo 0.1.0a2, pyshacl-turbo 0.2.4, rdflib-turbo 0.1.0a2
- latest-published: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
