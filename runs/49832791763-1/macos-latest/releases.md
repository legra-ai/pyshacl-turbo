# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-16T16:06:53.137321+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `612fcc321e95d0527474da79c6cca95fdf6324f2`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 14.728 | 10.502–19.301 | 59.11 | equal | 8.86× | — | — |
| pipeline_rdfs | 100 | python-reference | 130.535 | 101.786–148.100 | 59.27 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 39.123 | 27.627–55.442 | 54.56 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 30.740 | 19.886–33.326 | 59.50 | equal | 8.77× | — | — |
| pipeline_owlrl | 100 | python-reference | 269.633 | 236.647–384.827 | 59.61 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 53.518 | 38.068–69.210 | 56.94 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 332.883 | 255.514–364.320 | 109.75 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 962.419 | 781.182–1015.130 | 64.84 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 59.421 | 47.469–98.379 | 64.56 | equal | 16.20× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1241.067 | 1026.844–1546.813 | 65.94 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 101.396 | 85.792–118.884 | 63.88 | equal | 12.24× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 284.971 | 273.737–404.349 | 118.30 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 3345.772 | 2907.400–4212.697 | 679.16 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 22217.477 | 20237.892–25613.896 | 140.59 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 549.422 | 469.323–739.643 | 128.73 | equal | 40.44× | — | — |
| pipeline_owlrl | 10000 | python-reference | 12410.879 | 11962.873–15115.003 | 149.47 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1536.555 | 1028.778–1830.839 | 123.06 | equal | 8.08× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5393.354 | 4510.493–6771.433 | 774.22 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 37.076 | 27.626–64.777 | 47.50 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.510 | 4.242–5.025 | 56.52 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 4.734 | 4.595–5.316 | 56.48 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.838 | 24.950–29.114 | 47.50 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 7.559 | 6.798–8.576 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 57.004 | 53.769–57.440 | 47.48 | reference | — | — | — |
| literal-type | 128 | python-reference | 76.564 | 69.674–109.662 | 47.41 | reference | — | — | — |
| literal-type | 128 | candidate | 9.652 | 8.534–10.056 | 56.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 195.568 | 188.240–224.260 | 49.12 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.405 | 16.970–25.398 | 59.61 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 262.969 | 250.560–290.121 | 49.36 | reference | — | — | — |
| literal-type | 512 | candidate | 30.149 | 21.572–34.620 | 59.86 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 34.320 | 32.728–38.119 | 62.92 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 373.506 | 346.869–421.488 | 51.38 | reference | — | — | — |
| literal-type | 1000 | candidate | 41.687 | 36.230–51.277 | 63.39 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 488.664 | 451.762–552.989 | 51.88 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a14, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
