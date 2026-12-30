# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T12:53:31.583147+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `5fe6bfb4d8c0cbade22123de0a0e59a422e05b27`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.974 | 7.049–17.257 | 62.03 | equal | 8.49× | — | — |
| pipeline_rdfs | 100 | python-reference | 84.720 | 71.269–120.133 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 30.197 | 27.297–40.924 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 14.239 | 10.218–22.378 | 62.59 | equal | 12.85× | — | — |
| pipeline_owlrl | 100 | python-reference | 183.030 | 155.574–200.926 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 37.827 | 34.688–43.542 | 62.67 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 232.135 | 148.059–314.691 | 77.94 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 680.629 | 652.019–831.444 | 65.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 35.779 | 32.300–48.998 | 67.75 | equal | 19.02× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1155.825 | 1083.207–1401.569 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.069 | 42.845–67.048 | 66.48 | equal | 25.09× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 198.831 | 189.010–273.638 | 78.80 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.751 | 3.658–3.901 | 56.80 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 37.471 | 23.979–52.644 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.738 | 2.613–3.063 | 58.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.102 | 23.708–27.623 | 47.67 | reference | — | — | — |
| literal-type | 32 | candidate | 3.370 | 2.829–4.294 | 58.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.634 | 4.414–5.647 | 56.75 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.486 | 6.084–8.805 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.674 | 51.504–63.385 | 47.77 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.372 | 3.876–6.526 | 58.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.942 | 6.976–8.562 | 57.22 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.478 | 4.235–8.357 | 59.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 67.925 | 62.631–84.992 | 47.77 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.543 | 7.233–8.424 | 61.30 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 14.866 | 14.650–18.046 | 59.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 178.650 | 167.672–210.693 | 49.34 | reference | — | — | — |
| literal-type | 512 | python-reference | 249.108 | 224.156–304.714 | 49.64 | reference | — | — | — |
| literal-type | 512 | candidate | 11.678 | 11.243–12.387 | 61.62 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 19.821 | 19.522–23.150 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.634 | 29.672–44.653 | 62.97 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 369.034 | 337.116–392.111 | 51.59 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 13.990 | 12.356–15.794 | 64.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.654 | 36.513–47.261 | 63.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 447.147 | 439.616–512.902 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.566 | 21.053–23.418 | 64.75 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.55, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
