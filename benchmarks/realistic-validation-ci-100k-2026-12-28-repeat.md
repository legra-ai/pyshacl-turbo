Median CPU milliseconds per call (headline):

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 1,332.9 | — | 1,379.1 | — | 1,276.9 | — |
| core | 100,000 | violating | 10,000 | — | 2,406.4 | — | 2,410.2 | — | 2,400.8 | — |
| nested | 100,000 | conforming | 0 | — | 1,643.5 | — | 1,950.5 | — | 1,592.5 | — |
| nested | 100,000 | violating | 16,000 | — | 3,876.2 | — | 4,332.8 | — | 3,798.9 | — |
| paths | 100,000 | conforming | 0 | — | 1,660.5 | — | 1,909.9 | — | 1,586.2 | — |
| paths | 100,000 | violating | 33,996 | — | 6,150.6 | — | 8,801.9 | — | 5,880.7 | — |

Median wall milliseconds per call:

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 1,333.4 | — | 1,379.2 | — | 1,277.1 | — |
| core | 100,000 | violating | 10,000 | — | 2,406.5 | — | 2,418.7 | — | 2,400.9 | — |
| nested | 100,000 | conforming | 0 | — | 1,643.6 | — | 1,950.5 | — | 1,592.6 | — |
| nested | 100,000 | violating | 16,000 | — | 3,881.0 | — | 4,365.6 | — | 3,799.1 | — |
| paths | 100,000 | conforming | 0 | — | 1,660.6 | — | 1,910.1 | — | 1,586.3 | — |
| paths | 100,000 | violating | 33,996 | — | 6,168.1 | — | 8,829.6 | — | 5,888.2 | — |

Repeated calls, median CPU milliseconds per call:

| Workload | Nodes | Data | drop-in ms | RDFLib first call ms | × drop-in | RDFLib repeated call ms | × drop-in | RDFLib changed graph ms | × drop-in | Reports identical |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 1,332.9 | 3,832.4 | 2.88 | 1,379.1 | 1.03 | 4,382.3 | 3.29 | yes |
| core | 100,000 | violating | 2,406.4 | 5,118.7 | 2.13 | 2,410.2 | 1.00 | 5,530.6 | 2.30 | yes |
| nested | 100,000 | conforming | 1,643.5 | 5,387.2 | 3.28 | 1,950.5 | 1.19 | 6,131.4 | 3.73 | yes |
| nested | 100,000 | violating | 3,876.2 | 7,820.8 | 2.02 | 4,332.8 | 1.12 | 8,667.6 | 2.24 | yes |
| paths | 100,000 | conforming | 1,660.5 | 4,127.7 | 2.49 | 1,909.9 | 1.15 | 4,534.3 | 2.73 | yes |
| paths | 100,000 | violating | 6,150.6 | 10,832.8 | 1.76 | 8,801.9 | 1.43 | 11,946.4 | 1.94 | yes |

**No parity check against pySHACL** in this run for: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating. pySHACL was not run there, so those cells have no speedup.

Turbo arms' reports compared with one another: complete report graphs equal: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating.
