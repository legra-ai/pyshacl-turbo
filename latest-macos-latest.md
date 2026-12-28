# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-28T18:42:53.025069+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `0338c27c0a5436489fdf15775bbb17332268e328`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.642 | 5.966–12.463 | 61.19 | equal | 7.83× | — | — |
| pipeline_rdfs | 100 | python-reference | 67.694 | 61.617–80.010 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 20.066 | 17.455–23.588 | 61.31 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.033 | 7.581–13.835 | 61.66 | equal | 15.01× | — | — |
| pipeline_owlrl | 100 | python-reference | 165.561 | 147.619–174.841 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.011 | 32.044–37.350 | 62.55 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 153.840 | 132.272–205.044 | 77.69 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 700.662 | 659.434–734.715 | 64.97 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 38.153 | 32.358–58.864 | 66.95 | equal | 18.36× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1002.759 | 956.852–1061.891 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 42.849 | 39.146–61.809 | 65.92 | equal | 23.40× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 203.494 | 165.444–231.289 | 78.84 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.045 | 2.968–3.199 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 19.208 | 18.869–23.451 | 47.69 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.094 | 1.990–2.288 | 58.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.831 | 22.205–29.598 | 47.64 | reference | — | — | — |
| literal-type | 32 | candidate | 2.852 | 2.424–3.158 | 58.47 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.398 | 3.348–3.529 | 56.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.342 | 5.215–6.889 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 64.131 | 58.521–72.194 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.802 | 3.234–4.047 | 58.69 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 8.042 | 7.605–10.804 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.303 | 4.236–4.668 | 58.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 65.987 | 62.333–80.485 | 47.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 7.139 | 6.972–8.316 | 61.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.620 | 14.049–17.830 | 59.69 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 176.653 | 164.668–198.589 | 49.25 | reference | — | — | — |
| literal-type | 512 | python-reference | 224.578 | 211.184–265.556 | 49.62 | reference | — | — | — |
| literal-type | 512 | candidate | 11.717 | 10.359–14.710 | 61.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 20.776 | 18.754–24.708 | 59.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 33.812 | 31.184–38.877 | 62.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 506.009 | 369.632–598.619 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 14.848 | 13.608–18.898 | 64.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.340 | 36.560–47.677 | 63.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 480.114 | 439.814–525.609 | 52.03 | reference | — | — | — |
| literal-type | 1000 | candidate | 20.203 | 19.692–21.315 | 64.62 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.45, rdflib-turbo 0.2.53

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
