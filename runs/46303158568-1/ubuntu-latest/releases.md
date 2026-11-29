# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-11-29T20:07:52.158222+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `2a59abb6713dafd7de7f4d6fbaa2c855bf54245e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.286 | 6.966–7.358 | 80.07 | equal | 9.25× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.396 | 65.557–70.249 | 55.62 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.612 | 20.310–25.235 | 54.00 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.024 | 15.930–16.340 | 80.98 | equal | 9.86× | — | — |
| pipeline_owlrl | 100 | python-reference | 158.059 | 152.811–178.592 | 55.95 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 34.888 | 32.630–36.978 | 54.01 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 215.407 | 212.944–305.143 | 82.27 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 702.156 | 689.543–782.369 | 61.09 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 51.228 | 50.313–59.284 | 83.98 | equal | 13.71× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1118.330 | 1084.680–1204.487 | 62.19 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 104.743 | 103.110–105.648 | 84.83 | equal | 10.68× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 297.958 | 293.767–390.697 | 88.62 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 26.723 | 24.740–28.304 | 52.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.988 | 3.898–4.043 | 77.49 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.835 | 28.161–30.912 | 86.38 | reference | — | — | — |
| literal-type | 32 | candidate | 4.361 | 4.332–4.484 | 95.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.049 | 56.090–57.878 | 120.75 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.561 | 6.466–6.733 | 120.75 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.070 | 7.955–8.126 | 229.26 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 71.077 | 69.816–72.214 | 229.26 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.879 | 16.609–17.994 | 340.53 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 192.955 | 190.035–239.947 | 340.53 | reference | — | — | — |
| literal-type | 512 | python-reference | 247.970 | 244.649–289.511 | 656.58 | reference | — | — | — |
| literal-type | 512 | candidate | 22.768 | 22.309–22.838 | 656.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 373.544 | 353.639–465.647 | 1064.93 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 31.206 | 30.549–35.718 | 1064.93 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 483.293 | 471.890–498.085 | 1660.46 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.073 | 42.018–44.072 | 1660.46 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.12, rdflib-turbo 0.2.0a50

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
