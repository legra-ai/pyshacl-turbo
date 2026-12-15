# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-15T01:23:11.828074+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `2c22bdb84c637a653c7e14a60253db3b1a4d7fe1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.232 | 7.035–9.568 | 59.16 | equal | 10.01× | — | — |
| pipeline_rdfs | 100 | python-reference | 82.430 | 72.386–87.823 | 59.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 20.716 | 19.335–23.234 | 54.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 17.042 | 16.326–18.412 | 59.66 | equal | 8.77× | — | — |
| pipeline_owlrl | 100 | python-reference | 149.395 | 147.783–151.930 | 59.84 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 32.161 | 30.147–35.776 | 56.95 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 223.633 | 187.963–336.812 | 110.41 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 683.976 | 667.093–750.896 | 64.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 49.620 | 47.198–53.666 | 64.80 | equal | 13.78× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1127.531 | 1100.242–1397.139 | 66.19 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 93.412 | 86.847–127.179 | 64.11 | equal | 12.07× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 269.312 | 225.086–314.738 | 119.70 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 19.148 | 18.943–21.154 | 47.78 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.577 | 3.550–3.710 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.324 | 27.077–33.022 | 47.78 | reference | — | — | — |
| literal-type | 32 | candidate | 4.043 | 3.959–4.312 | 56.72 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 50.591 | 47.194–58.332 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.916 | 5.841–8.094 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.322 | 7.151–8.115 | 57.11 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 61.846 | 59.667–62.306 | 47.56 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.792 | 15.304–19.433 | 59.64 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 199.994 | 174.524–226.500 | 49.44 | reference | — | — | — |
| literal-type | 512 | python-reference | 282.166 | 248.115–388.454 | 49.70 | reference | — | — | — |
| literal-type | 512 | candidate | 35.014 | 26.193–46.647 | 59.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 530.693 | 468.386–692.733 | 51.62 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.382 | 34.104–51.369 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 530.966 | 470.280–564.371 | 52.25 | reference | — | — | — |
| literal-type | 1000 | candidate | 43.175 | 39.409–59.605 | 63.41 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.25, rdflib-turbo 0.2.0a71

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
