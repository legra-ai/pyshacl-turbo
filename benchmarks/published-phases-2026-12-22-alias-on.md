# Versioned shared-dataset pipeline benchmarks

Turbo aliases: on (the drop-in setup). Workflow run: https://github.com/legra-ai/pyshacl-turbo/actions/runs/51084608711 (`turbo_aliases=true`, `scope=phases`).

Serial isolated wheel environments; each product's own public operation measured alone: RDFLib/rdflib-turbo parsing, serialization and SPARQL; OWL-RL/owlrl-turbo copy-mode RDFS and OWL-RL closure of an already parsed dataset; pySHACL/pyshacl-turbo validation of an already parsed graph with shapes prepared before timing. Inputs are rebuilt outside timers. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Phase times are independent and must not be summed.

Measured: 2026-12-22T14:38:28.224968+00:00; platform: Linux-7.0.0-1018-aws-x86_64-with-glibc2.39.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| parse_turtle | 100 | python-reference | 6.614 | 6.560–6.632 | 50.25 | reference | — | — | — |
| parse_turtle | 100 | published-trio | 0.991 | 0.943–1.037 | 67.71 | equal | 6.68× | — | — |
| parse_nquads | 100 | published-trio | 0.826 | 0.770–0.887 | 67.57 | equal | 6.22× | — | — |
| parse_nquads | 100 | python-reference | 5.133 | 5.101–7.703 | 50.24 | reference | — | — | — |
| serialize_nt | 100 | python-reference | 0.697 | 0.685–0.730 | 50.20 | reference | — | — | — |
| serialize_nt | 100 | published-trio | 0.964 | 0.937–0.983 | 68.09 | equal | 0.72× | — | — |
| select | 100 | published-trio | 0.532 | 0.507–0.991 | 70.11 | equal | 13.54× | — | — |
| select | 100 | python-reference | 7.199 | 7.004–9.170 | 60.12 | reference | — | — | — |
| construct | 100 | published-trio | 0.547 | 0.515–0.574 | 70.07 | equal | 4.62× | — | — |
| construct | 100 | python-reference | 2.523 | 2.382–2.612 | 60.07 | reference | — | — | — |
| rdfs | 100 | python-reference | 49.029 | 48.454–52.714 | 50.26 | reference | — | — | — |
| rdfs | 100 | published-trio | 3.874 | 3.782–4.004 | 72.34 | equal | 12.66× | — | — |
| owlrl | 100 | python-reference | 126.775 | 125.984–142.342 | 50.29 | reference | — | — | — |
| owlrl | 100 | published-trio | 6.739 | 6.638–6.951 | 73.41 | equal | 18.81× | — | — |
| validate | 100 | published-trio | 1.415 | 1.398–1.483 | 72.10 | equal | 2.60× | — | — |
| validate | 100 | python-reference | 3.678 | 3.595–3.807 | 61.12 | reference | — | — | — |
| parse_turtle | 1000 | python-reference | 64.929 | 64.523–106.375 | 52.25 | reference | — | — | — |
| parse_turtle | 1000 | published-trio | 6.608 | 6.200–6.814 | 69.26 | equal | 9.83× | — | — |
| parse_nquads | 1000 | python-reference | 51.554 | 49.786–96.665 | 53.73 | reference | — | — | — |
| parse_nquads | 1000 | published-trio | 6.833 | 6.681–6.995 | 70.28 | equal | 7.54× | — | — |
| serialize_nt | 1000 | published-trio | 8.642 | 8.546–8.730 | 69.66 | equal | 0.84× | — | — |
| serialize_nt | 1000 | python-reference | 7.248 | 6.929–7.372 | 52.32 | reference | — | — | — |
| select | 1000 | published-trio | 3.339 | 3.083–3.415 | 71.78 | equal | 12.82× | — | — |
| select | 1000 | python-reference | 42.788 | 42.209–43.865 | 64.32 | reference | — | — | — |
| construct | 1000 | published-trio | 2.308 | 2.221–2.974 | 71.94 | equal | 6.61× | — | — |
| construct | 1000 | python-reference | 15.248 | 14.832–16.451 | 64.52 | reference | — | — | — |
| rdfs | 1000 | published-trio | 29.460 | 28.766–29.767 | 75.57 | equal | 17.60× | — | — |
| rdfs | 1000 | python-reference | 518.471 | 511.501–583.424 | 56.69 | reference | — | — | — |
| owlrl | 1000 | python-reference | 883.639 | 875.734–950.733 | 58.15 | reference | — | — | — |
| owlrl | 1000 | published-trio | 38.733 | 38.197–39.027 | 77.07 | equal | 22.81× | — | — |
| validate | 1000 | python-reference | 32.192 | 31.604–33.243 | 66.71 | reference | — | — | — |
| validate | 1000 | published-trio | 7.556 | 7.445–7.686 | 74.34 | equal | 4.26× | — | — |
| parse_turtle | 10000 | python-reference | 720.399 | 705.672–733.286 | 100.93 | reference | — | — | — |
| parse_turtle | 10000 | published-trio | 58.396 | 55.978–61.683 | 88.29 | equal | 12.34× | — | — |
| parse_nquads | 10000 | published-trio | 57.889 | 57.197–63.473 | 106.70 | equal | 10.64× | — | — |
| parse_nquads | 10000 | python-reference | 616.152 | 602.111–630.310 | 127.61 | reference | — | — | — |
| serialize_nt | 10000 | published-trio | 83.594 | 82.922–85.251 | 88.30 | equal | 1.03× | — | — |
| serialize_nt | 10000 | python-reference | 86.299 | 81.656–91.264 | 104.61 | reference | — | — | — |
| select | 10000 | python-reference | 398.989 | 395.156–405.226 | 114.57 | reference | — | — | — |
| select | 10000 | published-trio | 34.959 | 31.845–81.723 | 90.29 | equal | 11.41× | — | — |
| construct | 10000 | published-trio | 18.057 | 16.916–18.465 | 115.12 | equal | 8.03× | — | — |
| construct | 10000 | python-reference | 144.937 | 141.425–181.743 | 118.64 | reference | — | — | — |
| rdfs | 10000 | published-trio | 320.869 | 316.179–335.683 | 118.27 | equal | 49.22× | — | — |
| rdfs | 10000 | python-reference | 15792.379 | 15425.638–16216.870 | 156.68 | reference | — | — | — |
| owlrl | 10000 | published-trio | 394.648 | 389.000–400.925 | 120.05 | equal | 22.27× | — | — |
| owlrl | 10000 | python-reference | 8787.605 | 8679.693–9362.369 | 165.73 | reference | — | — | — |
| validate | 10000 | python-reference | 330.446 | 328.065–419.843 | 128.77 | reference | — | — | — |
| validate | 10000 | published-trio | 81.217 | 79.865–83.805 | 115.12 | equal | 4.07× | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.2, rdflib 7.6.0
- published-trio: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
