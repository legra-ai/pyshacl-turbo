Median CPU milliseconds per call (headline):

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 993.8 | — | 1,091.0 | — | 991.8 | — |
| core | 100,000 | violating | 10,000 | — | 1,952.0 | — | 2,122.1 | — | 1,889.1 | — |
| nested | 100,000 | conforming | 0 | — | 1,504.5 | — | 2,275.9 | — | 1,534.7 | — |
| nested | 100,000 | violating | 16,000 | — | 3,731.3 | — | 4,508.8 | — | 3,434.8 | — |
| paths | 100,000 | conforming | 0 | — | 1,224.0 | — | 1,442.1 | — | 1,205.3 | — |
| paths | 100,000 | violating | 33,996 | — | 4,550.8 | — | 7,794.5 | — | 4,312.0 | — |
| logical | 100,000 | conforming | 0 | — | 996.3 | — | 1,039.1 | — | 956.1 | — |
| logical | 100,000 | violating | 10,000 | — | 2,081.3 | — | 2,079.8 | — | 2,027.4 | — |
| sparql | 100,000 | conforming | 0 | — | 1,216.1 | — | 1,185.8 | — | 1,183.1 | — |
| sparql | 100,000 | violating | 10,000 | — | 2,052.1 | — | 2,015.0 | — | 2,169.9 | — |
| dcat-ap | 100,000 | conforming | 0 | — | 7,207.0 | — | 7,787.4 | — | 7,162.4 | — |
| dcat-ap | 100,000 | violating | 12,000 | — | 8,638.0 | — | 9,469.4 | — | 8,492.4 | — |

Median wall milliseconds per call:

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 994.0 | — | 1,091.0 | — | 992.0 | — |
| core | 100,000 | violating | 10,000 | — | 1,952.2 | — | 2,131.9 | — | 1,889.2 | — |
| nested | 100,000 | conforming | 0 | — | 1,504.6 | — | 2,276.3 | — | 1,535.0 | — |
| nested | 100,000 | violating | 16,000 | — | 3,731.7 | — | 4,514.8 | — | 3,435.1 | — |
| paths | 100,000 | conforming | 0 | — | 1,224.1 | — | 1,442.2 | — | 1,205.4 | — |
| paths | 100,000 | violating | 33,996 | — | 4,563.2 | — | 7,795.2 | — | 4,319.3 | — |
| logical | 100,000 | conforming | 0 | — | 996.4 | — | 1,039.2 | — | 956.2 | — |
| logical | 100,000 | violating | 10,000 | — | 2,082.5 | — | 2,091.1 | — | 2,027.6 | — |
| sparql | 100,000 | conforming | 0 | — | 1,216.2 | — | 1,185.9 | — | 1,183.2 | — |
| sparql | 100,000 | violating | 10,000 | — | 2,052.4 | — | 2,015.2 | — | 2,170.1 | — |
| dcat-ap | 100,000 | conforming | 0 | — | 7,207.6 | — | 7,787.9 | — | 7,163.1 | — |
| dcat-ap | 100,000 | violating | 12,000 | — | 8,639.1 | — | 9,502.9 | — | 8,496.0 | — |

Repeated calls, median CPU milliseconds per call:

| Workload | Nodes | Data | drop-in ms | RDFLib first call ms | × drop-in | RDFLib repeated call ms | × drop-in | RDFLib changed graph ms | × drop-in | Reports identical |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 993.8 | 3,267.1 | 3.29 | 1,091.0 | 1.10 | 3,702.7 | 3.73 | yes |
| core | 100,000 | violating | 1,952.0 | 4,153.8 | 2.13 | 2,122.1 | 1.09 | 4,711.3 | 2.41 | yes |
| nested | 100,000 | conforming | 1,504.5 | 5,854.8 | 3.89 | 2,275.9 | 1.51 | 7,291.5 | 4.85 | yes |
| nested | 100,000 | violating | 3,731.3 | 8,333.4 | 2.23 | 4,508.8 | 1.21 | 8,838.9 | 2.37 | yes |
| paths | 100,000 | conforming | 1,224.0 | 3,116.4 | 2.55 | 1,442.1 | 1.18 | 3,424.5 | 2.80 | yes |
| paths | 100,000 | violating | 4,550.8 | 8,524.5 | 1.87 | 7,794.5 | 1.71 | 9,595.3 | 2.11 | yes |
| logical | 100,000 | conforming | 996.3 | 2,656.1 | 2.67 | 1,039.1 | 1.04 | 3,237.2 | 3.25 | yes |
| logical | 100,000 | violating | 2,081.3 | 3,721.6 | 1.79 | 2,079.8 | 1.00 | 4,219.8 | 2.03 | yes |
| sparql | 100,000 | conforming | 1,216.1 | 2,380.2 | 1.96 | 1,185.8 | 0.98 | 2,618.9 | 2.15 | yes |
| sparql | 100,000 | violating | 2,052.1 | 3,102.8 | 1.51 | 2,015.0 | 0.98 | 3,553.5 | 1.73 | yes |
| dcat-ap | 100,000 | conforming | 7,207.0 | 12,829.5 | 1.78 | 7,787.4 | 1.08 | 14,538.2 | 2.02 | yes |
| dcat-ap | 100,000 | violating | 8,638.0 | 14,176.5 | 1.64 | 9,469.4 | 1.10 | 15,839.2 | 1.83 | yes |

**No parity check against pySHACL** in this run for: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating, logical 100,000 conforming, logical 100,000 violating, sparql 100,000 conforming, sparql 100,000 violating, dcat-ap 100,000 conforming, dcat-ap 100,000 violating. pySHACL was not run there, so those cells have no speedup.

Turbo arms' reports compared with one another: complete report graphs equal: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating, logical 100,000 conforming, logical 100,000 violating, sparql 100,000 conforming, sparql 100,000 violating, dcat-ap 100,000 conforming, dcat-ap 100,000 violating.
