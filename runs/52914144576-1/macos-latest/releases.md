# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-31T08:41:22.076536+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a3437db8751641e51191a3aa16897e8d6bffef36`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 13.307 | 6.381–19.170 | 63.09 | equal | 5.06× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.293 | 64.185–75.125 | 59.41 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.738 | 18.576–21.804 | 61.41 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.559 | 9.132–17.583 | 63.58 | equal | 12.07× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.669 | 158.625–187.705 | 59.72 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 32.795 | 31.061–42.234 | 62.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 174.456 | 157.820–230.417 | 77.67 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 714.085 | 680.993–781.850 | 64.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 43.989 | 36.788–55.435 | 68.56 | equal | 16.23× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1228.752 | 1170.509–1256.795 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 49.910 | 48.938–54.669 | 67.61 | equal | 24.62× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 274.128 | 210.116–301.665 | 78.78 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.310 | 3.706–13.815 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.915 | 22.504–31.912 | 47.61 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.905 | 2.978–5.914 | 58.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.427 | 24.324–33.581 | 47.47 | reference | — | — | — |
| literal-type | 32 | candidate | 2.901 | 2.754–3.033 | 58.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.951 | 3.862–3.990 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.325 | 6.118–7.178 | 57.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.293 | 55.932–58.877 | 47.66 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.404 | 3.492–4.860 | 59.56 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.133 | 7.986–9.871 | 57.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 5.643 | 4.794–7.914 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 81.648 | 78.182–87.129 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.341 | 9.373–12.387 | 61.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 28.612 | 21.455–33.683 | 60.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 242.488 | 213.020–279.070 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 340.963 | 332.432–421.654 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 14.784 | 14.411–19.609 | 62.31 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 29.862 | 23.035–32.658 | 60.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.717 | 29.888–38.528 | 63.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 419.611 | 373.063–526.068 | 51.48 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.400 | 14.472–25.281 | 64.64 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 44.727 | 38.709–48.620 | 63.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 470.169 | 449.550–560.350 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 24.219 | 19.878–28.615 | 65.23 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.57, rdflib-turbo 0.2.79

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
