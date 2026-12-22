# Versioned shared-dataset pipeline benchmarks

Turbo aliases: off (the turbo arm receives a graph from the original RDFLib and copies it on every call). Workflow run: https://github.com/legra-ai/pyshacl-turbo/actions/runs/50929271063 (`turbo_aliases=false`, `scope=phases`).

Serial isolated wheel environments; each product's own public operation measured alone: RDFLib/rdflib-turbo parsing, serialization and SPARQL; OWL-RL/owlrl-turbo copy-mode RDFS and OWL-RL closure of an already parsed dataset; pySHACL/pyshacl-turbo validation of an already parsed graph with shapes prepared before timing. Inputs are rebuilt outside timers. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Phase times are independent and must not be summed.

Measured: 2026-12-21T23:51:47.885643+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.39.
Harness revision: `e01bce0ed9b1c67262533814d44dde85268d010f`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| parse_turtle | 100 | python-reference | 6.626 | 6.519–6.703 | 50.24 | reference | — | — | — |
| parse_turtle | 100 | published-trio | 0.966 | 0.935–1.030 | 74.63 | equal | 6.86× | — | — |
| parse_nquads | 100 | published-trio | 0.811 | 0.797–0.858 | 74.59 | equal | 6.43× | — | — |
| parse_nquads | 100 | python-reference | 5.209 | 5.145–8.167 | 50.25 | reference | — | — | — |
| serialize_nt | 100 | python-reference | 0.712 | 0.683–0.722 | 50.24 | reference | — | — | — |
| serialize_nt | 100 | published-trio | 0.986 | 0.963–4.144 | 75.18 | equal | 0.72× | — | — |
| select | 100 | published-trio | 0.529 | 0.500–1.064 | 78.09 | equal | 13.46× | — | — |
| select | 100 | python-reference | 7.118 | 6.992–9.380 | 60.16 | reference | — | — | — |
| construct | 100 | published-trio | 0.563 | 0.548–0.598 | 78.90 | equal | 4.56× | — | — |
| construct | 100 | python-reference | 2.571 | 2.389–2.658 | 60.11 | reference | — | — | — |
| rdfs | 100 | python-reference | 49.446 | 48.788–52.834 | 50.24 | reference | — | — | — |
| rdfs | 100 | published-trio | 4.426 | 4.316–4.683 | 80.57 | equal | 11.17× | — | — |
| owlrl | 100 | python-reference | 129.098 | 126.989–131.103 | 50.30 | reference | — | — | — |
| owlrl | 100 | published-trio | 14.223 | 14.088–14.301 | 82.73 | equal | 9.08× | — | — |
| validate | 100 | published-trio | 2.696 | 2.633–2.826 | 78.59 | equal | 1.37× | — | — |
| validate | 100 | python-reference | 3.684 | 3.619–3.792 | 61.05 | reference | — | — | — |
| parse_turtle | 1000 | python-reference | 64.935 | 64.768–106.543 | 52.22 | reference | — | — | — |
| parse_turtle | 1000 | published-trio | 6.796 | 6.168–7.152 | 76.21 | equal | 9.55× | — | — |
| parse_nquads | 1000 | python-reference | 51.798 | 51.043–95.175 | 53.66 | reference | — | — | — |
| parse_nquads | 1000 | published-trio | 6.954 | 6.766–7.212 | 77.32 | equal | 7.45× | — | — |
| serialize_nt | 1000 | published-trio | 8.696 | 8.545–8.734 | 76.73 | equal | 0.82× | — | — |
| serialize_nt | 1000 | python-reference | 7.163 | 7.050–7.600 | 52.36 | reference | — | — | — |
| select | 1000 | published-trio | 3.466 | 3.406–3.553 | 79.75 | equal | 12.50× | — | — |
| select | 1000 | python-reference | 43.339 | 43.057–44.478 | 64.36 | reference | — | — | — |
| construct | 1000 | published-trio | 2.281 | 2.157–2.413 | 80.62 | equal | 6.70× | — | — |
| construct | 1000 | python-reference | 15.286 | 14.851–16.591 | 64.54 | reference | — | — | — |
| rdfs | 1000 | published-trio | 35.644 | 35.086–35.876 | 83.87 | equal | 14.02× | — | — |
| rdfs | 1000 | python-reference | 499.659 | 495.048–578.661 | 57.14 | reference | — | — | — |
| owlrl | 1000 | python-reference | 868.772 | 859.441–950.983 | 58.11 | reference | — | — | — |
| owlrl | 1000 | published-trio | 93.250 | 92.768–94.026 | 86.43 | equal | 9.32× | — | — |
| validate | 1000 | python-reference | 32.318 | 31.989–34.046 | 66.67 | reference | — | — | — |
| validate | 1000 | published-trio | 20.305 | 19.828–22.062 | 83.89 | equal | 1.59× | — | — |
| parse_turtle | 10000 | python-reference | 746.298 | 735.089–759.321 | 100.86 | reference | — | — | — |
| parse_turtle | 10000 | published-trio | 60.338 | 57.012–63.108 | 95.33 | equal | 12.37× | — | — |
| parse_nquads | 10000 | published-trio | 61.024 | 60.421–65.384 | 113.82 | equal | 10.44× | — | — |
| parse_nquads | 10000 | python-reference | 637.362 | 623.614–660.978 | 127.52 | reference | — | — | — |
| serialize_nt | 10000 | published-trio | 85.127 | 84.844–86.304 | 95.25 | equal | 0.97× | — | — |
| serialize_nt | 10000 | python-reference | 82.394 | 81.159–91.590 | 104.62 | reference | — | — | — |
| select | 10000 | python-reference | 407.094 | 404.752–410.577 | 114.55 | reference | — | — | — |
| select | 10000 | published-trio | 32.616 | 31.933–78.243 | 98.36 | equal | 12.48× | — | — |
| construct | 10000 | published-trio | 18.391 | 17.314–18.785 | 115.29 | equal | 8.14× | — | — |
| construct | 10000 | python-reference | 149.635 | 146.659–189.529 | 118.62 | reference | — | — | — |
| rdfs | 10000 | published-trio | 392.849 | 385.843–397.180 | 124.22 | equal | 40.35× | — | — |
| rdfs | 10000 | python-reference | 15852.527 | 15731.225–16244.649 | 156.73 | reference | — | — | — |
| owlrl | 10000 | published-trio | 1155.627 | 1115.102–1187.990 | 132.75 | equal | 7.81× | — | — |
| owlrl | 10000 | python-reference | 9025.910 | 8789.544–9694.136 | 165.55 | reference | — | — | — |
| validate | 10000 | python-reference | 339.348 | 334.966–428.227 | 128.79 | reference | — | — | — |
| validate | 10000 | published-trio | 197.060 | 194.437–198.875 | 145.23 | equal | 1.72× | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.2, rdflib 7.6.0
- published-trio: owlrl-turbo 0.2.4, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
