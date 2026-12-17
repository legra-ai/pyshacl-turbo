# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; each product's own public operation measured alone: RDFLib/rdflib-turbo parsing, serialization and SPARQL; OWL-RL/owlrl-turbo copy-mode RDFS and OWL-RL closure of an already parsed dataset; pySHACL/pyshacl-turbo validation of an already parsed graph with shapes prepared before timing. Inputs are rebuilt outside timers. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Phase times are independent and must not be summed.

Measured: 2026-12-17T01:55:17.033658+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.39.
Harness revision: `57b46f15fa71f1ca7eadfc244b924226b43e65aa`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| parse_turtle | 100 | python-reference | 6.635 | 6.577–6.656 | 50.25 | reference | — | — | — |
| parse_turtle | 100 | published-trio | 0.964 | 0.945–1.023 | 73.78 | equal | 6.88× | — | — |
| parse_nquads | 100 | published-trio | 0.810 | 0.795–0.855 | 73.42 | equal | 6.41× | — | — |
| parse_nquads | 100 | python-reference | 5.190 | 5.135–8.331 | 50.24 | reference | — | — | — |
| serialize_nt | 100 | python-reference | 0.707 | 0.699–0.733 | 50.31 | reference | — | — | — |
| serialize_nt | 100 | published-trio | 0.974 | 0.966–4.210 | 73.71 | equal | 0.73× | — | — |
| select | 100 | published-trio | 0.543 | 0.515–1.010 | 76.55 | equal | 13.05× | — | — |
| select | 100 | python-reference | 7.086 | 6.970–9.326 | 60.14 | reference | — | — | — |
| construct | 100 | published-trio | 0.570 | 0.541–0.682 | 77.07 | equal | 4.38× | — | — |
| construct | 100 | python-reference | 2.498 | 2.374–2.656 | 60.12 | reference | — | — | — |
| rdfs | 100 | python-reference | 49.696 | 49.076–54.016 | 50.27 | reference | — | — | — |
| rdfs | 100 | published-trio | 5.352 | 5.001–5.528 | 79.75 | equal | 9.29× | — | — |
| owlrl | 100 | python-reference | 127.476 | 125.825–131.076 | 50.28 | reference | — | — | — |
| owlrl | 100 | published-trio | 15.236 | 14.927–15.457 | 81.41 | equal | 8.37× | — | — |
| validate | 100 | published-trio | 2.682 | 2.605–2.735 | 76.98 | equal | 1.38× | — | — |
| validate | 100 | python-reference | 3.698 | 3.618–3.828 | 61.04 | reference | — | — | — |
| parse_turtle | 1000 | python-reference | 64.804 | 64.709–106.030 | 52.23 | reference | — | — | — |
| parse_turtle | 1000 | published-trio | 6.702 | 6.465–7.057 | 75.36 | equal | 9.67× | — | — |
| parse_nquads | 1000 | python-reference | 52.812 | 50.533–103.017 | 53.60 | reference | — | — | — |
| parse_nquads | 1000 | published-trio | 6.946 | 6.686–7.262 | 76.32 | equal | 7.60× | — | — |
| serialize_nt | 1000 | published-trio | 8.646 | 8.452–8.740 | 75.38 | equal | 0.86× | — | — |
| serialize_nt | 1000 | python-reference | 7.465 | 7.173–7.922 | 52.34 | reference | — | — | — |
| select | 1000 | published-trio | 3.318 | 3.214–3.478 | 78.18 | equal | 13.00× | — | — |
| select | 1000 | python-reference | 43.119 | 42.970–44.442 | 64.34 | reference | — | — | — |
| construct | 1000 | published-trio | 2.285 | 2.161–2.462 | 78.83 | equal | 6.86× | — | — |
| construct | 1000 | python-reference | 15.683 | 15.204–17.276 | 64.55 | reference | — | — | — |
| rdfs | 1000 | published-trio | 39.868 | 39.320–40.398 | 83.46 | equal | 13.09× | — | — |
| rdfs | 1000 | python-reference | 521.686 | 514.182–602.366 | 56.61 | reference | — | — | — |
| owlrl | 1000 | python-reference | 872.356 | 859.850–960.642 | 58.14 | reference | — | — | — |
| owlrl | 1000 | published-trio | 93.751 | 93.117–94.801 | 85.15 | equal | 9.31× | — | — |
| validate | 1000 | python-reference | 32.506 | 32.071–34.388 | 66.72 | reference | — | — | — |
| validate | 1000 | published-trio | 20.729 | 20.305–21.897 | 82.08 | equal | 1.57× | — | — |
| parse_turtle | 10000 | python-reference | 726.394 | 715.979–744.295 | 100.85 | reference | — | — | — |
| parse_turtle | 10000 | published-trio | 60.968 | 57.358–63.099 | 94.26 | equal | 11.91× | — | — |
| parse_nquads | 10000 | published-trio | 61.006 | 59.464–65.532 | 113.99 | equal | 10.51× | — | — |
| parse_nquads | 10000 | python-reference | 641.058 | 627.597–654.773 | 127.53 | reference | — | — | — |
| serialize_nt | 10000 | published-trio | 84.472 | 83.630–85.198 | 94.27 | equal | 1.13× | — | — |
| serialize_nt | 10000 | python-reference | 95.228 | 86.958–98.148 | 104.67 | reference | — | — | — |
| select | 10000 | python-reference | 410.139 | 405.617–412.652 | 114.55 | reference | — | — | — |
| select | 10000 | published-trio | 35.751 | 34.176–82.825 | 96.71 | equal | 11.47× | — | — |
| construct | 10000 | published-trio | 18.028 | 17.230–19.008 | 114.93 | equal | 8.37× | — | — |
| construct | 10000 | python-reference | 150.850 | 148.900–195.110 | 118.57 | reference | — | — | — |
| rdfs | 10000 | published-trio | 477.105 | 448.895–506.081 | 128.93 | equal | 33.67× | — | — |
| rdfs | 10000 | python-reference | 16064.320 | 15668.399–16220.763 | 156.83 | reference | — | — | — |
| owlrl | 10000 | published-trio | 1069.521 | 1020.994–1127.526 | 129.01 | equal | 8.41× | — | — |
| owlrl | 10000 | python-reference | 8998.389 | 8853.194–9436.479 | 165.65 | reference | — | — | — |
| validate | 10000 | python-reference | 345.291 | 340.827–452.368 | 128.80 | reference | — | — | — |
| validate | 10000 | published-trio | 227.587 | 222.664–230.782 | 143.35 | equal | 1.52× | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.2, rdflib 7.6.0
- published-trio: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.4

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
