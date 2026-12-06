# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-06T14:00:53.756674+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `48c1218b8bdb96bde9c20c0d91c505f6a605f061`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.891 | 7.195–10.172 | 58.77 | equal | 6.47× | — | — |
| pipeline_rdfs | 100 | python-reference | 57.524 | 55.759–62.141 | 59.58 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 21.861 | 20.039–24.608 | 54.88 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.410 | 15.304–16.275 | 59.33 | equal | 8.94× | — | — |
| pipeline_owlrl | 100 | python-reference | 137.833 | 135.844–143.033 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 35.445 | 32.701–38.699 | 57.11 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 190.459 | 160.660–256.392 | 110.97 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 615.353 | 601.309–658.479 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 46.842 | 44.910–49.129 | 64.50 | equal | 13.14× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1010.940 | 956.229–1073.131 | 66.14 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 83.888 | 82.874–103.714 | 63.75 | equal | 12.05× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 243.502 | 235.631–282.205 | 120.53 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 20.196 | 19.820–20.838 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.855 | 3.728–4.206 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.182 | 22.308–24.194 | 47.70 | reference | — | — | — |
| literal-type | 32 | candidate | 5.427 | 4.795–7.166 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 50.191 | 49.540–51.680 | 47.67 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.194 | 6.088–7.968 | 56.77 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.560 | 7.378–7.992 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.672 | 62.834–68.928 | 47.73 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 15.806 | 14.811–16.567 | 59.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.808 | 166.170–242.621 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 206.075 | 202.820–228.456 | 49.66 | reference | — | — | — |
| literal-type | 512 | candidate | 24.327 | 21.434–27.321 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 305.481 | 297.000–359.674 | 51.61 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 25.315 | 25.112–27.275 | 62.58 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 427.389 | 418.976–439.661 | 52.11 | reference | — | — | — |
| literal-type | 1000 | candidate | 37.681 | 36.871–66.476 | 63.16 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
