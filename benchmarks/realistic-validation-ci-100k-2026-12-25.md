Median CPU milliseconds per call (headline):

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 1,258.9 | — | 1,496.7 | — | 1,221.4 | — |
| core | 100,000 | violating | 10,000 | — | 2,272.4 | — | 2,482.1 | — | 2,236.2 | — |
| nested | 100,000 | conforming | 0 | — | 1,616.7 | — | 2,028.9 | — | 1,535.0 | — |
| nested | 100,000 | violating | 16,000 | — | 3,864.8 | — | 4,413.8 | — | 3,765.9 | — |
| paths | 100,000 | conforming | 0 | — | 1,346.1 | — | 1,763.4 | — | 1,318.1 | — |
| paths | 100,000 | violating | 33,996 | — | 4,674.2 | — | 7,739.7 | — | 4,782.5 | — |
| logical | 100,000 | conforming | 0 | — | 940.9 | — | 1,066.5 | — | 912.6 | — |
| logical | 100,000 | violating | 10,000 | — | 2,057.5 | — | 2,120.9 | — | 2,041.0 | — |
| sparql | 100,000 | conforming | 0 | — | 1,497.5 | — | 1,497.9 | — | 1,460.8 | — |
| sparql | 100,000 | violating | 10,000 | — | 2,405.6 | — | 2,330.2 | — | 2,358.7 | — |
| dcat-ap | 100,000 | conforming | 0 | — | 6,253.4 | — | 6,870.5 | — | 6,088.4 | — |
| dcat-ap | 100,000 | violating | 12,000 | — | 7,379.6 | — | 8,541.3 | — | 7,164.5 | — |

Median wall milliseconds per call:

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 1,259.0 | — | 1,496.8 | — | 1,221.6 | — |
| core | 100,000 | violating | 10,000 | — | 2,272.6 | — | 2,489.2 | — | 2,236.5 | — |
| nested | 100,000 | conforming | 0 | — | 1,617.2 | — | 2,029.0 | — | 1,535.1 | — |
| nested | 100,000 | violating | 16,000 | — | 3,868.1 | — | 4,442.1 | — | 3,775.8 | — |
| paths | 100,000 | conforming | 0 | — | 1,346.2 | — | 1,763.5 | — | 1,318.2 | — |
| paths | 100,000 | violating | 33,996 | — | 4,681.9 | — | 7,751.0 | — | 4,786.6 | — |
| logical | 100,000 | conforming | 0 | — | 940.9 | — | 1,066.5 | — | 912.6 | — |
| logical | 100,000 | violating | 10,000 | — | 2,057.7 | — | 2,121.1 | — | 2,041.7 | — |
| sparql | 100,000 | conforming | 0 | — | 1,497.6 | — | 1,498.0 | — | 1,461.0 | — |
| sparql | 100,000 | violating | 10,000 | — | 2,405.9 | — | 2,330.4 | — | 2,359.0 | — |
| dcat-ap | 100,000 | conforming | 0 | — | 6,253.9 | — | 6,870.8 | — | 6,088.9 | — |
| dcat-ap | 100,000 | violating | 12,000 | — | 7,384.6 | — | 8,542.2 | — | 7,164.9 | — |

Repeated calls, median CPU milliseconds per call:

| Workload | Nodes | Data | drop-in ms | RDFLib first call ms | × drop-in | RDFLib repeated call ms | × drop-in | RDFLib changed graph ms | × drop-in | Reports identical |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 1,258.9 | 4,437.1 | 3.52 | 1,496.7 | 1.19 | 5,126.9 | 4.07 | yes |
| core | 100,000 | violating | 2,272.4 | 5,480.5 | 2.41 | 2,482.1 | 1.09 | 6,385.4 | 2.81 | yes |
| nested | 100,000 | conforming | 1,616.7 | 6,105.1 | 3.78 | 2,028.9 | 1.25 | 6,872.4 | 4.25 | yes |
| nested | 100,000 | violating | 3,864.8 | 8,711.8 | 2.25 | 4,413.8 | 1.14 | 9,617.8 | 2.49 | yes |
| paths | 100,000 | conforming | 1,346.1 | 3,560.8 | 2.65 | 1,763.4 | 1.31 | 4,156.5 | 3.09 | yes |
| paths | 100,000 | violating | 4,674.2 | 8,865.0 | 1.90 | 7,739.7 | 1.66 | 9,786.1 | 2.09 | yes |
| logical | 100,000 | conforming | 940.9 | 3,024.2 | 3.21 | 1,066.5 | 1.13 | 3,307.7 | 3.52 | yes |
| logical | 100,000 | violating | 2,057.5 | 4,161.7 | 2.02 | 2,120.9 | 1.03 | 4,627.6 | 2.25 | yes |
| sparql | 100,000 | conforming | 1,497.5 | 2,946.1 | 1.97 | 1,497.9 | 1.00 | 3,139.7 | 2.10 | yes |
| sparql | 100,000 | violating | 2,405.6 | 3,827.2 | 1.59 | 2,330.2 | 0.97 | 4,097.9 | 1.70 | yes |
| dcat-ap | 100,000 | conforming | 6,253.4 | 11,514.8 | 1.84 | 6,870.5 | 1.10 | 12,544.2 | 2.01 | yes |
| dcat-ap | 100,000 | violating | 7,379.6 | 13,350.7 | 1.81 | 8,541.3 | 1.16 | 14,542.8 | 1.97 | yes |

**No parity check against pySHACL** in this run for: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating, logical 100,000 conforming, logical 100,000 violating, sparql 100,000 conforming, sparql 100,000 violating, dcat-ap 100,000 conforming, dcat-ap 100,000 violating. pySHACL was not run there, so those cells have no speedup.

Turbo arms' reports compared with one another: complete report graphs equal: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating, logical 100,000 conforming, logical 100,000 violating, sparql 100,000 conforming, sparql 100,000 violating, dcat-ap 100,000 conforming, dcat-ap 100,000 violating.
