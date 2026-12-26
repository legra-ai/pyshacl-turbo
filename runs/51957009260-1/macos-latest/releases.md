# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-26T14:22:52.477193+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `b777b30d4895750064dc135c80f81514e91cf23c`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.706 | 5.956–10.931 | 60.41 | equal | 7.76× | — | — |
| pipeline_rdfs | 100 | python-reference | 59.828 | 56.612–62.027 | 59.45 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 19.018 | 18.090–34.124 | 61.38 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.489 | 8.146–13.942 | 60.77 | equal | 15.31× | — | — |
| pipeline_owlrl | 100 | python-reference | 145.316 | 141.780–156.888 | 59.78 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 31.700 | 26.910–38.769 | 62.62 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 175.180 | 139.817–214.544 | 78.00 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 633.604 | 610.194–686.028 | 65.05 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 35.683 | 34.006–48.453 | 65.70 | equal | 17.76× | — | — |
| pipeline_owlrl | 1000 | python-reference | 978.557 | 915.884–1180.319 | 66.11 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 43.658 | 39.293–49.841 | 64.66 | equal | 22.41× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 203.460 | 172.295–238.966 | 78.95 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.776 | 3.490–4.218 | 56.67 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.204 | 19.853–25.096 | 47.70 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.379 | 2.287–2.604 | 57.14 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 27.412 | 25.413–31.653 | 47.61 | reference | — | — | — |
| literal-type | 32 | candidate | 3.189 | 2.969–4.933 | 57.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.777 | 3.708–6.082 | 56.61 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.639 | 6.220–8.537 | 57.05 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 54.587 | 52.927–64.446 | 47.73 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.531 | 3.202–4.423 | 57.42 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.468 | 7.047–8.221 | 57.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 4.864 | 4.393–5.466 | 57.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 68.548 | 63.806–78.893 | 47.62 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.048 | 7.864–9.912 | 59.88 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 15.844 | 14.208–19.618 | 59.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 202.163 | 158.840–256.284 | 49.28 | reference | — | — | — |
| literal-type | 512 | python-reference | 227.500 | 214.251–258.155 | 49.59 | reference | — | — | — |
| literal-type | 512 | candidate | 12.446 | 11.655–13.029 | 60.17 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 26.581 | 21.861–28.239 | 59.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 34.310 | 32.361–42.872 | 62.81 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 455.897 | 402.131–723.502 | 51.52 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 15.786 | 13.521–20.606 | 62.78 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 47.123 | 43.836–55.673 | 63.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 458.659 | 401.879–478.616 | 52.12 | reference | — | — | — |
| literal-type | 1000 | candidate | 18.685 | 16.856–19.920 | 63.34 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.42, rdflib-turbo 0.2.32

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
