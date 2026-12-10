# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-10T20:05:21.562695+00:00; platform: macOS-26.7.2-arm64-arm-64bit-Mach-O.
Harness revision: `99f08f6bc311fdf6de9eb54a3a55947560c8185a`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.403 | 5.091–6.040 | 58.86 | equal | 9.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 52.505 | 47.412–56.186 | 59.53 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 16.040 | 15.097–19.516 | 54.50 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 12.094 | 11.893–13.643 | 59.38 | equal | 9.56× | — | — |
| pipeline_owlrl | 100 | python-reference | 115.594 | 114.071–117.005 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 28.487 | 26.981–32.485 | 56.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 149.110 | 144.453–189.690 | 107.03 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 583.387 | 515.872–614.588 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.854 | 42.565–44.709 | 64.61 | equal | 13.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1037.452 | 982.553–1069.273 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 81.955 | 74.974–93.961 | 63.73 | equal | 12.66× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 238.457 | 225.670–279.903 | 117.92 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 2498.322 | 2210.308–2812.691 | 652.58 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 15385.240 | 12941.149–16456.459 | 140.55 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 503.193 | 385.246–549.282 | 129.50 | equal | 30.58× | — | — |
| pipeline_owlrl | 10000 | python-reference | 9647.539 | 9475.203–10187.273 | 149.64 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 841.286 | 724.921–1219.556 | 120.62 | equal | 11.47× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 3533.422 | 3090.009–3834.285 | 771.39 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 19.264 | 17.323–21.668 | 47.66 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.535 | 3.390–4.142 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 3.991 | 3.521–5.008 | 56.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 21.620 | 19.364–22.042 | 47.55 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.752 | 5.046–6.481 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 43.248 | 41.079–52.842 | 47.73 | reference | — | — | — |
| literal-type | 128 | python-reference | 66.338 | 65.329–67.382 | 47.70 | reference | — | — | — |
| literal-type | 128 | candidate | 6.514 | 6.209–7.225 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 162.006 | 150.269–261.565 | 49.20 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 14.431 | 13.024–16.031 | 59.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 209.294 | 186.064–263.779 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 18.387 | 17.727–22.470 | 59.48 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 26.939 | 24.181–28.384 | 62.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 325.350 | 296.109–391.128 | 51.61 | reference | — | — | — |
| literal-type | 1000 | candidate | 35.436 | 33.121–37.165 | 63.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 384.294 | 376.841–423.465 | 52.17 | reference | — | — | — |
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
