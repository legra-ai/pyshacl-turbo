Median CPU milliseconds per call (headline):

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 952.8 | — | 1,156.0 | — | 939.6 | — |
| core | 100,000 | violating | 10,000 | — | 1,840.2 | — | 2,066.7 | — | 1,862.3 | — |
| nested | 100,000 | conforming | 0 | — | 1,316.8 | — | 1,913.8 | — | 1,277.3 | — |
| nested | 100,000 | violating | 16,000 | — | 3,184.9 | — | 4,095.8 | — | 3,201.3 | — |
| paths | 100,000 | conforming | 0 | — | 1,698.9 | — | 2,024.0 | — | 1,626.6 | — |
| paths | 100,000 | violating | 33,996 | — | 6,054.0 | — | 9,501.4 | — | 5,980.8 | — |

Median wall milliseconds per call:

| Workload | Nodes | Data | Results | pySHACL ms | drop-in ms | × | RDFLib Graph ms | × | native Dataset ms | × |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 0 | — | 953.0 | — | 1,156.1 | — | 939.7 | — |
| core | 100,000 | violating | 10,000 | — | 1,840.4 | — | 2,071.7 | — | 1,862.6 | — |
| nested | 100,000 | conforming | 0 | — | 1,317.0 | — | 1,914.0 | — | 1,277.5 | — |
| nested | 100,000 | violating | 16,000 | — | 3,185.1 | — | 4,102.5 | — | 3,202.7 | — |
| paths | 100,000 | conforming | 0 | — | 1,698.9 | — | 2,024.1 | — | 1,626.7 | — |
| paths | 100,000 | violating | 33,996 | — | 6,055.9 | — | 9,506.6 | — | 5,981.4 | — |

Repeated calls, median CPU milliseconds per call:

| Workload | Nodes | Data | drop-in ms | RDFLib first call ms | × drop-in | RDFLib repeated call ms | × drop-in | RDFLib changed graph ms | × drop-in | Reports identical |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 100,000 | conforming | 952.8 | 4,290.6 | 4.50 | 1,156.0 | 1.21 | 4,695.0 | 4.93 | yes |
| core | 100,000 | violating | 1,840.2 | 5,335.2 | 2.90 | 2,066.7 | 1.12 | 6,079.8 | 3.30 | yes |
| nested | 100,000 | conforming | 1,316.8 | 5,402.6 | 4.10 | 1,913.8 | 1.45 | 5,736.6 | 4.36 | yes |
| nested | 100,000 | violating | 3,184.9 | 7,613.3 | 2.39 | 4,095.8 | 1.29 | 8,425.9 | 2.65 | yes |
| paths | 100,000 | conforming | 1,698.9 | 4,431.5 | 2.61 | 2,024.0 | 1.19 | 5,053.4 | 2.97 | yes |
| paths | 100,000 | violating | 6,054.0 | 11,160.1 | 1.84 | 9,501.4 | 1.57 | 12,413.0 | 2.05 | yes |

**No parity check against pySHACL** in this run for: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating. pySHACL was not run there, so those cells have no speedup.

Turbo arms' reports compared with one another: complete report graphs equal: core 100,000 conforming, core 100,000 violating, nested 100,000 conforming, nested 100,000 violating, paths 100,000 conforming, paths 100,000 violating.
