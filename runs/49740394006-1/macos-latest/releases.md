# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T07:30:30.536131+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `612fcc321e95d0527474da79c6cca95fdf6324f2`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 10.590 | 8.349–17.194 | 59.20 | equal | 6.88× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.815 | 67.808–77.463 | 59.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 25.170 | 20.247–30.958 | 54.73 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.808 | 16.296–25.695 | 59.61 | equal | 9.12× | — | — |
| pipeline_owlrl | 100 | python-reference | 153.220 | 150.930–165.636 | 59.81 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.367 | 29.503–33.898 | 56.95 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 208.217 | 200.290–312.438 | 110.22 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 762.338 | 647.188–841.432 | 65.03 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.722 | 49.210–53.922 | 64.91 | equal | 15.03× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1156.966 | 1047.539–1226.366 | 66.17 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 101.005 | 97.987–107.025 | 64.16 | equal | 11.45× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 273.320 | 261.228–321.271 | 116.23 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.901 | 21.225–23.719 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.931 | 4.298–5.564 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 29.468 | 25.935–33.878 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 4.895 | 4.751–6.427 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.526 | 51.947–56.674 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.049 | 6.829–7.842 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 9.669 | 8.838–13.541 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 74.412 | 66.696–86.663 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 18.502 | 17.080–23.848 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 194.777 | 175.507–220.686 | 49.31 | reference | — | — | — |
| literal-type | 512 | python-reference | 286.110 | 243.349–352.344 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 22.790 | 22.151–23.946 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 404.308 | 344.379–480.351 | 51.33 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 38.138 | 30.539–50.763 | 63.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 515.241 | 471.296–653.713 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 42.173 | 39.789–44.193 | 63.52 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
