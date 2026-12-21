# Companion turbo project benchmarks

Serial isolated workers. One warmup then retained timing samples; inputs rebuilt outside timers. Pipeline includes data parsing, inference, RDFLib conversion and complete validation output; shapes prepared outside timer. Separate cold workers measure whole-process peak RSS immediately after one operation, before observation encoding, including interpreter, backend imports, fixtures and retained output. Setup high-water marks are recorded, not subtracted. No process startup, file I/O or correctness hashing in timings. Generalized reference triples remain visible; full-output speedups require every observation to agree. Phase times are independent and must not be summed. Conversions are unpaired diagnostics. No timing thresholds.

Measured 2026-12-21T09:49:37.705917+00:00; macOS-27.0.1-arm64-arm-64bit-Mach-O.

The machine ran many unrelated builds at the same time (load average above 400), so the
timings and ratios below are not performance evidence. The run records correctness.

| Operation | Nodes | Reference ms | Turbo ms | Full-output speedup | Parity | Reference peak MiB | Turbo peak MiB |
|---|---:|---:|---:|---:|---|---:|---:|
| parse_turtle | 100 | 5.478 | 30.645 | 0.18× | equal | 48.734 | 53.719 |
| parse_nquads | 100 | 3.943 | 13.247 | 0.30× | equal | 47.312 | 54.531 |
| serialize_nt | 100 | 0.643 | 0.839 | 0.77× | equal | 48.281 | 53.703 |
| serialize_nquads | 100 | 0.839 | 3.213 | 0.26× | equal | 48.859 | 54.688 |
| select | 100 | 7.593 | 0.940 | 8.08× | equal | 61.484 | 56.688 |
| select_named | 100 | 5.464 | 1.064 | 5.14× | equal | 60.609 | 56.578 |
| ask | 100 | 0.957 | 0.179 | 5.35× | equal | 60.000 | 56.703 |
| construct | 100 | 2.091 | 0.619 | 3.38× | equal | 61.312 | 57.047 |
| rdfs | 100 | 255.133 | 47.486 | 5.37× | equal | 50.469 | 57.578 |
| owlrl | 100 | 323.179 | 15.700 | 20.58× | equal | 49.797 | 57.703 |
| from_rdflib | 100 | — | 23.149 | — | diagnostic | — | 54.984 |
| to_rdflib | 100 | — | 4.300 | — | diagnostic | — | 55.266 |
| roundtrip | 100 | — | 14.697 | — | diagnostic | — | 55.922 |
| validate | 100 | 2.990 | 2.385 | 1.25× | equal | 61.875 | 57.672 |
| pipeline_rdfs | 100 | 486.585 | 94.547 | — | different | 61.906 | 62.172 |
| pipeline_owlrl | 100 | 195.112 | 101.589 | — | different | 62.500 | 63.875 |
| parse_turtle | 1000 | 195.888 | 7.135 | 27.45× | equal | 51.031 | 55.594 |
| parse_nquads | 1000 | 73.911 | 63.968 | 1.16× | equal | 54.625 | 57.516 |
| serialize_nt | 1000 | 20.849 | 45.836 | 0.45× | equal | 52.500 | 57.281 |
| serialize_nquads | 1000 | 79.131 | 13.707 | 5.77× | equal | 54.406 | 56.766 |
| select | 1000 | 140.943 | 2.668 | 52.83× | equal | 66.297 | 57.875 |
| select_named | 1000 | 84.146 | 4.188 | 20.09× | equal | 66.031 | 58.812 |
| ask | 1000 | 0.865 | 0.219 | 3.95× | equal | 64.750 | 57.234 |
| construct | 1000 | 12.421 | 13.447 | 0.92× | equal | 65.062 | 58.984 |
| rdfs | 1000 | 1783.570 | 84.768 | 21.04× | equal | 58.812 | 64.578 |
| owlrl | 1000 | 3337.574 | 89.216 | 37.41× | equal | 59.234 | 63.750 |
| from_rdflib | 1000 | — | 192.895 | — | diagnostic | — | 60.625 |
| to_rdflib | 1000 | — | 24.346 | — | diagnostic | — | 64.562 |
| roundtrip | 1000 | — | 201.239 | — | diagnostic | — | 66.484 |
| validate | 1000 | 58.217 | 103.580 | 0.56× | equal | 66.391 | 63.125 |
| pipeline_rdfs | 1000 | 2095.328 | 264.279 | — | different | 67.188 | 79.609 |
| pipeline_owlrl | 1000 | 4053.535 | 638.806 | — | different | 68.141 | 80.875 |

Raw samples, complete observations, package versions and source hashes are in the adjacent JSON file.
These deterministic synthetic workloads do not establish complete compatibility or predict application performance.

Raw evidence: [compressed JSON](companions-stable-run.json.gz).
