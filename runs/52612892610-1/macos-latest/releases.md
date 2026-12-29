# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T21:28:10.656966+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `67cb22057d18130e551192add19258c3afa6b15e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.048 | 5.798–9.750 | 62.03 | equal | 12.03× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.751 | 59.792–99.834 | 59.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 17.076 | 16.704–19.990 | 61.42 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.978 | 8.832–18.371 | 62.38 | equal | 14.00× | — | — |
| pipeline_owlrl | 100 | python-reference | 167.642 | 145.635–197.009 | 59.75 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 30.417 | 28.154–32.740 | 62.53 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 142.188 | 127.417–186.257 | 77.73 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 683.907 | 597.260–735.361 | 64.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 39.120 | 31.861–42.010 | 67.31 | equal | 17.48× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1068.390 | 1004.872–1436.205 | 66.02 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 46.570 | 41.397–54.818 | 66.27 | equal | 22.94× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 190.045 | 164.378–273.071 | 78.81 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.348 | 3.000–4.306 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 23.209 | 21.939–25.208 | 47.58 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.730 | 2.493–3.094 | 58.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.639 | 24.273–32.408 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 2.988 | 2.864–3.208 | 58.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.603 | 4.261–7.204 | 56.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 5.597 | 5.460–7.298 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 51.133 | 48.698–53.910 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.691 | 3.328–4.288 | 58.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 6.968 | 6.769–8.369 | 57.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.482 | 4.187–5.041 | 58.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 81.642 | 77.063–105.240 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.689 | 7.604–9.434 | 61.20 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 16.722 | 15.369–18.803 | 59.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 191.745 | 171.959–212.740 | 49.38 | reference | — | — | — |
| literal-type | 512 | python-reference | 218.363 | 210.009–248.831 | 49.61 | reference | — | — | — |
| literal-type | 512 | candidate | 11.308 | 10.198–12.161 | 61.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.935 | 21.475–30.486 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 32.464 | 30.310–45.671 | 63.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 437.814 | 373.635–496.913 | 51.47 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 19.176 | 13.524–23.628 | 64.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 58.343 | 41.168–72.661 | 63.44 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 469.633 | 426.725–583.058 | 51.98 | reference | — | — | — |
| literal-type | 1000 | candidate | 19.892 | 18.451–28.938 | 64.67 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.53, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
