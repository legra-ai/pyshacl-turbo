# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-14T16:13:18.653509+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `4055fd3cbd520ae8aa8563862a315380e8feaa58`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.854 | 9.314–10.016 | 79.72 | equal | 9.46× | — | — |
| pipeline_rdfs | 100 | python-reference | 93.209 | 92.260–98.625 | 55.52 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.284 | 26.881–32.513 | 54.24 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 22.667 | 22.469–22.965 | 80.36 | equal | 9.52× | — | — |
| pipeline_owlrl | 100 | python-reference | 215.823 | 213.127–218.987 | 55.64 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 41.250 | 40.808–44.915 | 54.27 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 274.788 | 271.278–365.784 | 82.39 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 948.407 | 936.969–1031.829 | 61.06 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 67.643 | 66.972–68.698 | 83.69 | equal | 14.02× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1497.840 | 1485.703–1607.365 | 62.04 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 143.994 | 142.307–149.730 | 84.26 | equal | 10.40× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 369.244 | 364.723–444.431 | 89.00 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 31.452 | 31.187–32.105 | 52.36 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 5.432 | 5.356–5.606 | 77.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 37.867 | 36.735–38.245 | 86.36 | reference | — | — | — |
| literal-type | 32 | candidate | 6.162 | 6.085–6.925 | 95.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.513 | 79.554–82.334 | 120.74 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.946 | 8.815–9.095 | 136.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 11.149 | 10.988–11.304 | 231.66 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 97.828 | 96.341–100.019 | 231.66 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 23.205 | 22.838–23.441 | 342.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 263.414 | 261.434–300.862 | 342.46 | reference | — | — | — |
| literal-type | 512 | python-reference | 338.711 | 336.964–378.250 | 656.54 | reference | — | — | — |
| literal-type | 512 | candidate | 31.648 | 31.216–32.223 | 656.54 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 508.450 | 499.471–583.008 | 1064.86 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 42.120 | 41.458–43.113 | 1064.86 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 647.643 | 638.254–662.532 | 1661.25 | reference | — | — | — |
| literal-type | 1000 | candidate | 58.770 | 58.406–59.367 | 1661.25 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 32 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 128 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 512 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-reflexivity | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |
| literal-type | 1000 | turbo-historical | — | — | — | not measured: Published a2 Dataset.namespaces() public API is absent; inference is not classified as failed | — | not measured | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-historical: owlrl-turbo 0.1.0a2, pyshacl-turbo 0.2.4, rdflib-turbo 0.1.0a2
- candidate: owlrl-turbo 0.2.0a13, pyshacl-turbo 0.10.24, rdflib-turbo 0.2.0a69

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
