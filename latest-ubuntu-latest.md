# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-10T20:08:21.730302+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.281 | 7.126–7.438 | 79.73 | equal | 8.37× | — | — |
| pipeline_rdfs | 100 | python-reference | 60.909 | 60.440–64.985 | 55.61 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 18.598 | 18.360–23.468 | 54.06 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.333 | 18.001–18.564 | 80.29 | equal | 7.95× | — | — |
| pipeline_owlrl | 100 | python-reference | 145.715 | 142.905–147.695 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 30.883 | 29.052–34.179 | 54.26 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 194.253 | 186.058–344.142 | 82.40 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 589.005 | 584.516–691.868 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.201 | 47.923–51.827 | 83.65 | equal | 11.73× | — | — |
| pipeline_owlrl | 1000 | python-reference | 985.106 | 978.046–1153.562 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 114.121 | 110.839–118.523 | 84.20 | equal | 8.63× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.462 | 271.701–399.027 | 88.89 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3674.417 | 3351.662–3781.921 | 400.55 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 16322.195 | 16066.422–16560.965 | 129.07 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 671.240 | 650.177–718.712 | 126.85 | equal | 24.32× | — | — |
| pipeline_owlrl | 10000 | python-reference | 10545.215 | 10359.253–10753.030 | 135.06 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1430.516 | 1419.339–2042.030 | 127.77 | equal | 7.37× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5320.802 | 5124.581–5579.917 | 460.34 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.386 | 21.046–21.754 | 169.45 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.287 | 4.221–4.400 | 169.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.807 | 4.682–4.988 | 202.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.918 | 24.745–24.971 | 202.33 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.323 | 7.200–7.495 | 241.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.788 | 51.210–52.451 | 241.16 | reference | — | — | — |
| literal-type | 128 | python-reference | 64.786 | 64.012–66.061 | 329.77 | reference | — | — | — |
| literal-type | 128 | candidate | 9.021 | 8.854–9.186 | 329.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 175.798 | 172.108–241.931 | 440.59 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.979 | 18.562–19.354 | 440.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 231.015 | 227.022–295.726 | 753.81 | reference | — | — | — |
| literal-type | 512 | candidate | 26.334 | 25.834–26.432 | 753.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 34.688 | 34.421–35.738 | 1159.85 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 331.339 | 328.683–462.330 | 1159.85 | reference | — | — | — |
| literal-type | 1000 | candidate | 48.020 | 47.524–49.766 | 1754.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 447.706 | 442.640–454.474 | 1754.11 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a8, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a62

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
