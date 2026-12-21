# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T13:01:14.414914+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `a1181073f87c04b5abda6ef854de84b3f3de5bd1`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.995 | 6.618–8.130 | 59.70 | equal | 9.17× | — | — |
| pipeline_rdfs | 100 | python-reference | 64.153 | 61.987–93.300 | 59.34 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 18.857 | 18.260–26.005 | 60.69 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 15.706 | 15.297–18.941 | 60.12 | equal | 12.43× | — | — |
| pipeline_owlrl | 100 | python-reference | 195.276 | 170.989–233.748 | 59.59 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 43.766 | 37.598–52.113 | 61.84 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 156.313 | 145.997–204.386 | 77.50 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 655.285 | 615.832–797.645 | 64.83 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 39.470 | 38.001–42.265 | 65.33 | equal | 16.60× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1063.675 | 962.887–1208.966 | 65.95 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 102.577 | 88.120–119.001 | 64.44 | equal | 10.37× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 197.728 | 172.842–319.579 | 78.20 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.254 | 4.199–4.443 | 56.44 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 21.244 | 20.234–24.257 | 47.31 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.868 | 3.609–4.060 | 56.59 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 23.720 | 22.937–25.564 | 47.39 | reference | — | — | — |
| literal-type | 32 | candidate | 3.707 | 3.681–4.660 | 56.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.969 | 4.537–7.587 | 56.39 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 6.908 | 6.468–9.154 | 56.83 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 59.552 | 51.645–69.901 | 47.53 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.146 | 5.990–6.405 | 57.02 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 11.131 | 10.075–12.014 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.629 | 7.737–12.025 | 57.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 66.862 | 65.061–77.242 | 47.58 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.447 | 16.241–22.467 | 59.62 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 22.037 | 19.915–37.297 | 59.52 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 189.541 | 184.332–218.313 | 49.23 | reference | — | — | — |
| literal-type | 512 | python-reference | 290.200 | 268.081–470.352 | 49.47 | reference | — | — | — |
| literal-type | 512 | candidate | 23.206 | 22.096–24.655 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 26.017 | 21.799–31.465 | 59.77 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 32.564 | 26.406–37.921 | 62.78 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 351.610 | 337.277–431.244 | 51.42 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 24.809 | 24.628–26.269 | 62.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 39.886 | 37.943–41.917 | 63.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 484.890 | 467.782–570.836 | 51.97 | reference | — | — | — |
| literal-type | 1000 | candidate | 47.284 | 44.103–72.823 | 63.45 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.32, rdflib-turbo 0.2.13

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
