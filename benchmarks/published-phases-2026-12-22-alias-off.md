# Versioned shared-dataset pipeline benchmarks

Turbo aliases: off (the turbo arm receives a graph from the original RDFLib; inputs are rebuilt for every call, so every call copies it). Workflow run: https://github.com/legra-ai/pyshacl-turbo/actions/runs/51084602479 (`turbo_aliases=false`, `scope=phases`).

Serial isolated wheel environments; each product's own public operation measured alone: RDFLib/rdflib-turbo parsing, serialization and SPARQL; OWL-RL/owlrl-turbo copy-mode RDFS and OWL-RL closure of an already parsed dataset; pySHACL/pyshacl-turbo validation of an already parsed graph with shapes prepared before timing. Inputs are rebuilt outside timers. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Phase times are independent and must not be summed.

Measured: 2026-12-22T14:38:21.730597+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.39.
Harness revision: `874a30e95da88c2cf2d6d38feb2a657de7b06cfe`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| parse_turtle | 100 | python-reference | 5.165 | 5.094–5.572 | 50.25 | reference | — | — | — |
| parse_turtle | 100 | published-trio | 0.937 | 0.909–1.028 | 67.52 | equal | 5.51× | — | — |
| parse_nquads | 100 | published-trio | 0.760 | 0.748–0.906 | 67.34 | equal | 5.42× | — | — |
| parse_nquads | 100 | python-reference | 4.118 | 4.024–6.378 | 50.32 | reference | — | — | — |
| serialize_nt | 100 | python-reference | 0.644 | 0.628–0.666 | 50.30 | reference | — | — | — |
| serialize_nt | 100 | published-trio | 0.844 | 0.808–4.175 | 67.88 | equal | 0.76× | — | — |
| select | 100 | published-trio | 0.421 | 0.409–0.760 | 70.11 | equal | 12.42× | — | — |
| select | 100 | python-reference | 5.232 | 5.077–6.610 | 60.08 | reference | — | — | — |
| construct | 100 | published-trio | 0.414 | 0.405–1.295 | 69.89 | equal | 4.66× | — | — |
| construct | 100 | python-reference | 1.929 | 1.794–2.034 | 60.14 | reference | — | — | — |
| rdfs | 100 | python-reference | 43.423 | 42.832–46.971 | 50.29 | reference | — | — | — |
| rdfs | 100 | published-trio | 3.453 | 3.316–3.523 | 72.23 | equal | 12.58× | — | — |
| owlrl | 100 | python-reference | 114.506 | 112.076–116.959 | 50.27 | reference | — | — | — |
| owlrl | 100 | published-trio | 6.176 | 6.054–6.260 | 73.25 | equal | 18.54× | — | — |
| validate | 100 | published-trio | 2.216 | 2.153–2.873 | 72.18 | equal | 1.32× | — | — |
| validate | 100 | python-reference | 2.933 | 2.863–3.029 | 61.11 | reference | — | — | — |
| parse_turtle | 1000 | python-reference | 47.545 | 46.958–116.691 | 52.21 | reference | — | — | — |
| parse_turtle | 1000 | published-trio | 6.124 | 5.463–6.219 | 69.15 | equal | 7.76× | — | — |
| parse_nquads | 1000 | python-reference | 40.087 | 39.048–98.705 | 53.59 | reference | — | — | — |
| parse_nquads | 1000 | published-trio | 6.381 | 6.287–6.630 | 70.11 | equal | 6.28× | — | — |
| serialize_nt | 1000 | published-trio | 7.702 | 7.566–7.847 | 69.48 | equal | 0.85× | — | — |
| serialize_nt | 1000 | python-reference | 6.564 | 6.278–8.045 | 52.37 | reference | — | — | — |
| select | 1000 | published-trio | 2.824 | 2.766–2.914 | 71.68 | equal | 10.47× | — | — |
| select | 1000 | python-reference | 29.585 | 28.826–31.397 | 64.29 | reference | — | — | — |
| construct | 1000 | published-trio | 2.043 | 1.928–2.135 | 71.80 | equal | 5.69× | — | — |
| construct | 1000 | python-reference | 11.615 | 11.032–14.388 | 64.53 | reference | — | — | — |
| rdfs | 1000 | published-trio | 25.855 | 24.930–29.993 | 75.48 | equal | 18.29× | — | — |
| rdfs | 1000 | python-reference | 472.825 | 463.754–634.013 | 56.50 | reference | — | — | — |
| owlrl | 1000 | python-reference | 806.459 | 784.437–942.947 | 58.18 | reference | — | — | — |
| owlrl | 1000 | published-trio | 34.540 | 33.326–34.892 | 76.91 | equal | 23.35× | — | — |
| validate | 1000 | python-reference | 27.118 | 26.646–28.515 | 66.66 | reference | — | — | — |
| validate | 1000 | published-trio | 18.389 | 17.541–19.347 | 77.48 | equal | 1.47× | — | — |
| parse_turtle | 10000 | python-reference | 630.992 | 601.696–671.933 | 100.81 | reference | — | — | — |
| parse_turtle | 10000 | published-trio | 59.681 | 57.231–65.994 | 88.24 | equal | 10.57× | — | — |
| parse_nquads | 10000 | published-trio | 59.809 | 58.147–68.105 | 107.18 | equal | 12.14× | — | — |
| parse_nquads | 10000 | python-reference | 726.121 | 702.827–774.647 | 127.59 | reference | — | — | — |
| serialize_nt | 10000 | published-trio | 78.072 | 77.587–81.742 | 88.23 | equal | 1.10× | — | — |
| serialize_nt | 10000 | python-reference | 85.934 | 84.891–91.534 | 104.91 | reference | — | — | — |
| select | 10000 | python-reference | 276.464 | 268.805–286.249 | 114.60 | reference | — | — | — |
| select | 10000 | published-trio | 33.097 | 31.090–109.911 | 90.23 | equal | 8.35× | — | — |
| construct | 10000 | published-trio | 17.534 | 16.137–18.926 | 113.86 | equal | 6.40× | — | — |
| construct | 10000 | python-reference | 112.284 | 108.977–184.229 | 118.58 | reference | — | — | — |
| rdfs | 10000 | published-trio | 359.875 | 332.538–387.303 | 118.12 | equal | 34.21× | — | — |
| rdfs | 10000 | python-reference | 12311.761 | 12119.195–12630.513 | 156.46 | reference | — | — | — |
| owlrl | 10000 | published-trio | 368.042 | 340.333–426.460 | 120.00 | equal | 21.83× | — | — |
| owlrl | 10000 | python-reference | 8032.956 | 7760.821–8591.879 | 165.69 | reference | — | — | — |
| validate | 10000 | python-reference | 270.267 | 257.481–423.490 | 128.76 | reference | — | — | — |
| validate | 10000 | published-trio | 163.842 | 157.784–172.458 | 138.65 | equal | 1.65× | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.2, rdflib 7.6.0
- published-trio: owlrl-turbo 0.2.6, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.21

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
