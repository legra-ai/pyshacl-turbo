# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T17:11:04.918655+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.174 | 6.988–7.903 | 63.09 | equal | 9.92× | — | — |
| pipeline_rdfs | 100 | python-reference | 71.147 | 67.958–132.213 | 59.39 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.173 | 20.051–27.459 | 61.36 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.128 | 10.692–13.875 | 63.62 | equal | 18.67× | — | — |
| pipeline_owlrl | 100 | python-reference | 245.082 | 220.340–270.672 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 47.230 | 31.151–65.544 | 62.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 186.607 | 160.962–263.603 | 77.94 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 865.500 | 705.309–1104.862 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.631 | 35.252–46.501 | 68.66 | equal | 20.30× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1190.008 | 1130.669–1557.666 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 51.201 | 44.319–77.638 | 67.69 | equal | 23.24× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 216.523 | 195.457–302.097 | 78.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.221 | 3.761–4.425 | 56.91 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.707 | 21.274–24.226 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.653 | 2.554–3.427 | 59.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.115 | 27.587–30.919 | 47.55 | reference | — | — | — |
| literal-type | 32 | candidate | 3.253 | 2.941–4.822 | 59.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.222 | 3.987–4.749 | 56.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.263 | 6.372–11.739 | 57.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 78.987 | 71.826–96.384 | 47.61 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.470 | 4.072–7.089 | 59.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.993 | 8.459–23.843 | 57.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.004 | 6.441–9.806 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 79.104 | 73.924–100.297 | 47.69 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 9.281 | 8.395–9.759 | 61.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 19.107 | 15.897–23.217 | 59.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 205.852 | 199.524–239.036 | 49.22 | reference | — | — | — |
| literal-type | 512 | python-reference | 289.683 | 268.822–356.453 | 49.52 | reference | — | — | — |
| literal-type | 512 | candidate | 13.025 | 12.290–13.696 | 62.27 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 24.470 | 23.299–29.067 | 60.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.639 | 28.032–36.842 | 63.23 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 421.539 | 372.667–510.861 | 51.44 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 16.053 | 14.981–18.075 | 64.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.140 | 38.242–47.708 | 63.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 521.363 | 499.223–638.091 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 23.159 | 21.113–27.070 | 65.27 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
