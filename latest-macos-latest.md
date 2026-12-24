# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-24T12:15:41.957676+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `34bb90fb3f1caf16d44d32e00e498c1d147f924c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 8.911 | 6.800–12.941 | 60.06 | equal | 8.15× | — | — |
| pipeline_rdfs | 100 | python-reference | 72.620 | 59.565–89.274 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 22.469 | 19.651–23.826 | 61.34 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.757 | 9.311–12.514 | 60.53 | equal | 17.29× | — | — |
| pipeline_owlrl | 100 | python-reference | 168.714 | 153.043–178.499 | 59.69 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 35.380 | 32.310–45.194 | 62.69 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 172.801 | 143.810–269.101 | 77.91 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 637.107 | 609.582–746.880 | 64.98 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 37.473 | 35.665–43.317 | 65.62 | equal | 17.00× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1012.254 | 969.787–1057.303 | 66.09 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 42.971 | 41.460–44.440 | 64.70 | equal | 23.56× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 185.429 | 166.597–230.834 | 78.83 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 1727.633 | 1602.922–1905.808 | 263.30 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 17628.991 | 16964.215–19000.967 | 140.59 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 354.805 | 352.221–430.719 | 130.44 | equal | 49.69× | — | — |
| pipeline_owlrl | 10000 | python-reference | 14196.319 | 11253.821–15745.573 | 149.70 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 523.324 | 488.378–862.946 | 114.61 | equal | 27.13× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3272.698 | 2916.377–3984.733 | 267.14 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.147 | 3.651–5.056 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 27.068 | 23.112–32.086 | 47.47 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.777 | 2.474–3.333 | 56.98 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.511 | 3.885–5.594 | 56.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.842 | 2.750–6.712 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 26.822 | 25.326–29.952 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.683 | 3.931–9.826 | 57.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.224 | 6.565–7.595 | 57.00 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.835 | 52.430–66.419 | 47.56 | reference | — | — | — |
| literal-type | 128 | python-reference | 73.575 | 66.372–88.344 | 47.59 | reference | — | — | — |
| literal-type | 128 | candidate | 5.142 | 4.441–6.273 | 57.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.347 | 7.261–10.666 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 18.651 | 16.895–20.424 | 59.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 245.173 | 204.952–299.212 | 49.27 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.222 | 9.548–15.878 | 59.67 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 25.792 | 21.939–27.365 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 269.598 | 264.505–331.334 | 49.50 | reference | — | — | — |
| literal-type | 512 | candidate | 13.107 | 12.270–14.380 | 59.94 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 14.578 | 14.330–16.443 | 62.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 391.956 | 375.169–492.973 | 51.50 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 39.823 | 32.613–51.677 | 62.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 42.121 | 39.185–46.482 | 63.41 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 21.894 | 19.870–34.501 | 63.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 525.720 | 500.043–533.665 | 52.02 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.38, rdflib-turbo 0.2.24

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
