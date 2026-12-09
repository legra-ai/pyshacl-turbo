# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-09T03:52:37.319929+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `054956c8cb82b91b9b6eb1aaf8ea3db515787c30`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.639 | 7.327–7.784 | 79.95 | equal | 9.12× | — | — |
| pipeline_rdfs | 100 | python-reference | 69.687 | 68.951–73.650 | 55.50 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 22.011 | 21.482–26.411 | 54.14 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 16.770 | 16.563–17.016 | 80.52 | equal | 9.80× | — | — |
| pipeline_owlrl | 100 | python-reference | 164.405 | 162.703–168.276 | 55.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 33.687 | 33.170–38.264 | 54.21 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 219.645 | 212.737–319.021 | 82.38 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 708.954 | 702.553–811.484 | 61.00 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 54.328 | 53.111–55.195 | 83.79 | equal | 13.05× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1148.693 | 1122.710–1257.814 | 62.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 104.721 | 103.813–106.232 | 84.37 | equal | 10.97× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 297.618 | 288.398–381.186 | 89.02 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 24.230 | 24.042–24.577 | 52.41 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.002 | 3.957–4.090 | 77.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.925 | 27.808–29.413 | 86.41 | reference | — | — | — |
| literal-type | 32 | candidate | 4.542 | 4.404–4.655 | 95.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 60.646 | 60.360–61.911 | 120.78 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.965 | 6.766–7.071 | 136.20 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.461 | 8.347–8.595 | 231.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 75.114 | 74.387–76.166 | 231.70 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.892 | 17.818–18.047 | 342.35 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.893 | 197.495–241.768 | 342.35 | reference | — | — | — |
| literal-type | 512 | python-reference | 256.784 | 255.850–292.964 | 656.46 | reference | — | — | — |
| literal-type | 512 | candidate | 24.006 | 23.667–24.086 | 656.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 383.124 | 375.438–472.864 | 1064.84 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 32.312 | 32.059–33.062 | 1064.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 501.677 | 495.007–514.335 | 1661.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 44.102 | 43.597–44.477 | 1661.38 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a3, pyshacl-turbo 0.10.19, rdflib-turbo 0.2.0a58

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
