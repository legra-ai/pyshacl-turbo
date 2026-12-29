# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T19:35:35.160543+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7223fb3c50017b0630dd08b4471cd5995c6a3b67`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 5.245 | 4.898–5.532 | 61.95 | equal | 10.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 56.789 | 55.521–59.578 | 59.41 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 15.715 | 15.221–17.308 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 7.431 | 7.187–7.761 | 62.42 | equal | 18.15× | — | — |
| pipeline_owlrl | 100 | python-reference | 134.855 | 132.032–140.490 | 59.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 27.561 | 26.209–32.788 | 62.41 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 125.662 | 119.114–174.232 | 77.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 592.241 | 583.430–631.703 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 34.724 | 32.122–35.791 | 67.34 | equal | 17.06× | — | — |
| pipeline_owlrl | 1000 | python-reference | 959.811 | 933.275–1032.954 | 65.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 45.737 | 43.233–47.094 | 66.34 | equal | 20.99× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 175.641 | 167.370–232.247 | 78.88 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.060 | 2.973–3.211 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.080 | 18.792–21.411 | 47.56 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.571 | 2.298–2.767 | 58.25 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 22.973 | 22.163–23.982 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 2.420 | 2.300–2.687 | 58.36 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.636 | 3.480–3.783 | 56.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.342 | 5.297–5.422 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 48.915 | 47.057–50.849 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.234 | 3.213–3.765 | 58.80 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.427 | 6.350–6.505 | 56.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.082 | 3.961–4.227 | 58.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 59.285 | 58.908–60.542 | 47.61 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.190 | 6.984–7.648 | 61.27 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 13.991 | 13.871–14.653 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 162.715 | 160.409–183.231 | 49.30 | reference | — | — | — |
| literal-type | 512 | python-reference | 206.576 | 205.802–227.455 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 9.830 | 9.705–9.997 | 61.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 18.680 | 18.557–19.316 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 24.767 | 24.688–25.049 | 62.95 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 324.163 | 293.977–347.278 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 11.755 | 11.542–12.086 | 64.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 33.905 | 33.536–38.307 | 63.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 395.517 | 393.185–440.793 | 52.05 | reference | — | — | — |
| literal-type | 1000 | candidate | 21.069 | 19.132–22.331 | 64.70 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.52, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
