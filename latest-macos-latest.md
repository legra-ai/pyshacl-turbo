# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-02T13:27:13.716163+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `6915292cacfb406e97b25aa86406b0cefff13ef7`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.925 | 7.438–12.767 | 58.53 | equal | 7.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 62.025 | 58.519–62.934 | 59.31 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 24.209 | 20.209–28.098 | 54.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.402 | 17.996–23.642 | 59.09 | equal | 7.84× | — | — |
| pipeline_owlrl | 100 | python-reference | 160.043 | 145.478–187.481 | 59.56 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 30.549 | 27.410–43.980 | 56.92 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 195.787 | 170.706–274.182 | 110.83 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 713.286 | 654.242–772.049 | 64.80 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 60.399 | 48.252–83.159 | 64.42 | equal | 11.81× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1152.230 | 1037.291–1404.824 | 65.89 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 112.527 | 93.072–138.793 | 63.59 | equal | 10.24× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 295.573 | 274.496–339.845 | 118.73 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 21.243 | 20.593–21.687 | 47.48 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.474 | 4.206–5.637 | 55.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 24.597 | 24.066–28.654 | 47.58 | reference | — | — | — |
| literal-type | 32 | candidate | 5.315 | 4.738–8.971 | 56.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.035 | 50.319–56.566 | 47.56 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.062 | 6.909–7.209 | 56.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.434 | 8.143–8.612 | 56.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 71.753 | 64.827–76.488 | 47.53 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 17.281 | 16.958–21.025 | 59.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 186.137 | 181.085–214.119 | 49.14 | reference | — | — | — |
| literal-type | 512 | python-reference | 248.404 | 237.493–322.498 | 49.48 | reference | — | — | — |
| literal-type | 512 | candidate | 22.193 | 21.127–27.652 | 59.22 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 365.026 | 339.823–462.767 | 51.41 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 33.735 | 30.425–36.997 | 62.23 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 613.094 | 517.560–746.246 | 52.02 | reference | — | — | — |
| literal-type | 1000 | candidate | 48.532 | 40.985–67.150 | 62.81 | different | — | logical_inplace_owlrl_different | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.13, rdflib-turbo 0.2.0a53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
