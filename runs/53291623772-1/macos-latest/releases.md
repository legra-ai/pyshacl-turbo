# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2027-01-02T12:30:00.223206+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `dc8b1a79b884d677eea883c6f598a1eb5e52429e`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.771 | 6.138–8.757 | 63.08 | equal | 13.22× | — | — |
| pipeline_rdfs | 100 | python-reference | 89.528 | 70.142–112.276 | 59.48 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.803 | 17.794–22.196 | 61.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.564 | 9.075–19.931 | 63.61 | equal | 13.33× | — | — |
| pipeline_owlrl | 100 | python-reference | 180.799 | 168.626–186.126 | 59.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 40.709 | 35.208–46.874 | 62.56 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 174.956 | 157.281–261.841 | 77.66 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 864.975 | 770.974–1108.929 | 64.94 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.415 | 35.028–56.513 | 68.73 | equal | 20.39× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1306.757 | 1253.852–1569.050 | 66.05 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 56.203 | 46.437–70.374 | 67.80 | equal | 23.25× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 216.611 | 198.718–284.293 | 78.97 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2358.401 | 2180.479–2424.291 | 265.67 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 29787.496 | 27560.267–32107.506 | 140.66 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 409.383 | 382.462–511.981 | 133.16 | equal | 72.76× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11884.711 | 11247.256–12338.965 | 149.75 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 509.712 | 484.201–823.818 | 117.17 | equal | 23.32× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 2660.979 | 2515.997–2884.182 | 267.30 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.613 | 3.503–5.028 | 56.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 22.148 | 21.699–24.368 | 47.64 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.629 | 2.578–2.851 | 59.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.267 | 4.168–5.489 | 56.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.970 | 2.907–3.316 | 59.12 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.031 | 24.916–31.009 | 47.64 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.142 | 3.657–6.296 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.362 | 6.131–6.933 | 57.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.014 | 51.722–53.917 | 47.59 | reference | — | — | — |
| literal-type | 128 | python-reference | 69.052 | 66.786–73.591 | 47.66 | reference | — | — | — |
| literal-type | 128 | candidate | 5.340 | 4.656–5.990 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.418 | 7.176–8.459 | 57.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.059 | 15.785–21.100 | 60.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 188.403 | 178.676–218.835 | 49.30 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.546 | 8.119–9.317 | 62.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 21.828 | 21.186–23.149 | 60.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 238.005 | 233.237–271.476 | 49.56 | reference | — | — | — |
| literal-type | 512 | candidate | 11.443 | 11.074–12.177 | 62.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 13.921 | 13.195–14.966 | 64.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.901 | 345.354–435.869 | 51.55 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 29.634 | 29.026–32.628 | 63.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 40.810 | 37.868–48.915 | 63.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 22.271 | 19.711–23.384 | 65.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 500.219 | 458.955–641.864 | 52.08 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.16, pyshacl-turbo 0.10.58, rdflib-turbo 0.2.85

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
