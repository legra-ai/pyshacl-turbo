# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-10T00:20:52.394678+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.759 | 9.506–10.265 | 79.78 | equal | 9.32× | — | — |
| pipeline_rdfs | 100 | python-reference | 90.926 | 89.526–95.656 | 55.65 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.389 | 26.890–32.789 | 55.06 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.337 | 22.211–22.452 | 80.34 | equal | 9.35× | — | — |
| pipeline_owlrl | 100 | python-reference | 208.891 | 207.088–212.816 | 55.79 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.178 | 41.695–46.189 | 55.20 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 280.221 | 277.090–400.994 | 83.43 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 920.351 | 914.840–1039.693 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 66.561 | 65.896–71.921 | 83.65 | equal | 13.83× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1509.492 | 1481.659–1626.861 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 143.558 | 140.902–146.024 | 84.06 | equal | 10.51× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 386.025 | 372.757–474.096 | 89.96 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 30.544 | 30.084–31.079 | 52.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.312 | 5.283–5.398 | 77.07 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 35.070 | 34.601–35.366 | 86.48 | reference | — | — | — |
| literal-type | 32 | candidate | 6.046 | 5.984–6.146 | 95.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 75.211 | 74.579–78.332 | 120.85 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 9.087 | 8.883–9.206 | 136.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.053 | 10.892–11.506 | 231.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 92.471 | 91.139–95.037 | 231.80 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 22.806 | 22.464–23.053 | 342.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 257.131 | 248.434–305.789 | 342.66 | reference | — | — | — |
| literal-type | 512 | python-reference | 329.819 | 325.644–381.451 | 656.89 | reference | — | — | — |
| literal-type | 512 | candidate | 31.077 | 30.642–33.728 | 656.89 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 478.659 | 476.698–588.447 | 1065.19 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 41.524 | 41.176–42.086 | 1065.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 638.832 | 625.498–650.161 | 1661.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 58.073 | 57.238–58.320 | 1661.57 | different | — | logical_inplace_owlrl_different | — |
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
