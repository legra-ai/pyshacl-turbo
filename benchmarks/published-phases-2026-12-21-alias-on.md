# Versioned shared-dataset pipeline benchmarks

Turbo aliases: on for the turbo arm (default drop-in setup: validation receives a native graph). Workflow run: https://github.com/legra-ai/pyshacl-turbo/actions/runs/50929244635 (`turbo_aliases=true`, `scope=phases`).

Serial isolated wheel environments; each product's own public operation measured alone: RDFLib/rdflib-turbo parsing, serialization and SPARQL; OWL-RL/owlrl-turbo copy-mode RDFS and OWL-RL closure of an already parsed dataset; pySHACL/pyshacl-turbo validation of an already parsed graph with shapes prepared before timing. Inputs are rebuilt outside timers. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Phase times are independent and must not be summed.

Measured: 2026-12-21T23:51:41.198439+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.39.
Harness revision: `e01bce0ed9b1c67262533814d44dde85268d010f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| parse_turtle | 100 | python-reference | 6.553 | 6.478–6.627 | 50.30 | reference | — | — | — |
| parse_turtle | 100 | published-trio | 1.023 | 0.952–1.314 | 75.76 | equal | 6.40× | — | — |
| parse_nquads | 100 | published-trio | 0.821 | 0.770–0.922 | 75.82 | equal | 6.30× | — | — |
| parse_nquads | 100 | python-reference | 5.173 | 5.103–7.928 | 50.26 | reference | — | — | — |
| serialize_nt | 100 | python-reference | 0.699 | 0.691–0.730 | 50.25 | reference | — | — | — |
| serialize_nt | 100 | published-trio | 0.954 | 0.943–0.984 | 75.89 | equal | 0.73× | — | — |
| select | 100 | published-trio | 0.545 | 0.497–0.966 | 78.39 | equal | 13.00× | — | — |
| select | 100 | python-reference | 7.086 | 6.958–9.401 | 60.12 | reference | — | — | — |
| construct | 100 | published-trio | 0.554 | 0.525–0.610 | 79.11 | equal | 4.65× | — | — |
| construct | 100 | python-reference | 2.576 | 2.385–2.618 | 60.09 | reference | — | — | — |
| rdfs | 100 | python-reference | 48.870 | 48.495–52.345 | 50.37 | reference | — | — | — |
| rdfs | 100 | published-trio | 4.317 | 4.269–4.496 | 81.32 | equal | 11.32× | — | — |
| owlrl | 100 | python-reference | 128.016 | 125.050–139.506 | 50.30 | reference | — | — | — |
| owlrl | 100 | published-trio | 14.327 | 14.077–14.557 | 83.18 | equal | 8.94× | — | — |
| validate | 100 | published-trio | 1.433 | 1.408–1.630 | 80.29 | equal | 2.60× | — | — |
| validate | 100 | python-reference | 3.729 | 3.637–3.848 | 61.05 | reference | — | — | — |
| parse_turtle | 1000 | python-reference | 64.861 | 64.637–108.472 | 52.23 | reference | — | — | — |
| parse_turtle | 1000 | published-trio | 6.936 | 6.444–7.265 | 77.44 | equal | 9.35× | — | — |
| parse_nquads | 1000 | python-reference | 51.981 | 50.209–99.658 | 53.64 | reference | — | — | — |
| parse_nquads | 1000 | published-trio | 6.941 | 6.820–7.263 | 78.55 | equal | 7.49× | — | — |
| serialize_nt | 1000 | published-trio | 8.576 | 8.471–8.676 | 77.50 | equal | 0.85× | — | — |
| serialize_nt | 1000 | python-reference | 7.324 | 7.062–7.716 | 52.37 | reference | — | — | — |
| select | 1000 | published-trio | 3.380 | 3.348–3.432 | 79.92 | equal | 12.72× | — | — |
| select | 1000 | python-reference | 42.988 | 42.420–44.448 | 64.34 | reference | — | — | — |
| construct | 1000 | published-trio | 2.338 | 2.245–2.453 | 80.97 | equal | 6.66× | — | — |
| construct | 1000 | python-reference | 15.579 | 13.994–16.483 | 64.59 | reference | — | — | — |
| rdfs | 1000 | published-trio | 34.549 | 34.445–35.286 | 84.43 | equal | 14.62× | — | — |
| rdfs | 1000 | python-reference | 505.198 | 496.854–589.958 | 56.56 | reference | — | — | — |
| owlrl | 1000 | python-reference | 873.592 | 860.178–964.819 | 58.37 | reference | — | — | — |
| owlrl | 1000 | published-trio | 92.867 | 92.235–93.961 | 86.89 | equal | 9.41× | — | — |
| validate | 1000 | python-reference | 32.110 | 31.611–33.432 | 66.75 | reference | — | — | — |
| validate | 1000 | published-trio | 7.538 | 7.442–7.644 | 82.52 | equal | 4.26× | — | — |
| parse_turtle | 10000 | python-reference | 724.571 | 713.361–734.665 | 100.92 | reference | — | — | — |
| parse_turtle | 10000 | published-trio | 60.382 | 55.588–62.902 | 96.50 | equal | 12.00× | — | — |
| parse_nquads | 10000 | published-trio | 59.443 | 57.820–63.188 | 115.41 | equal | 10.44× | — | — |
| parse_nquads | 10000 | python-reference | 620.856 | 606.898–626.716 | 127.56 | reference | — | — | — |
| serialize_nt | 10000 | published-trio | 83.918 | 82.849–85.026 | 96.46 | equal | 0.99× | — | — |
| serialize_nt | 10000 | python-reference | 83.162 | 80.403–85.463 | 104.53 | reference | — | — | — |
| select | 10000 | python-reference | 408.852 | 401.738–409.964 | 114.55 | reference | — | — | — |
| select | 10000 | published-trio | 35.372 | 34.181–82.399 | 98.60 | equal | 11.56× | — | — |
| construct | 10000 | published-trio | 18.325 | 16.725–19.048 | 115.03 | equal | 8.17× | — | — |
| construct | 10000 | python-reference | 149.710 | 147.467–187.061 | 118.64 | reference | — | — | — |
| rdfs | 10000 | published-trio | 375.515 | 366.433–380.825 | 125.13 | equal | 41.45× | — | — |
| rdfs | 10000 | python-reference | 15564.066 | 15269.738–15909.370 | 156.20 | reference | — | — | — |
| owlrl | 10000 | published-trio | 991.847 | 969.057–1066.743 | 130.95 | equal | 8.98× | — | — |
| owlrl | 10000 | python-reference | 8903.650 | 8839.710–9455.111 | 165.71 | reference | — | — | — |
| validate | 10000 | python-reference | 338.013 | 335.079–422.552 | 128.75 | reference | — | — | — |
| validate | 10000 | published-trio | 82.714 | 80.176–93.355 | 115.03 | equal | 4.09× | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.2, rdflib 7.6.0
- published-trio: owlrl-turbo 0.2.4, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
