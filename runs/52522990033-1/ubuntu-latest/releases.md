# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-29T13:16:58.524617+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `26499a8bb446ba95056f24b5130d984dca7a5057`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 6.348 | 5.952–6.532 | 83.63 | equal | 10.72× | — | — |
| pipeline_rdfs | 100 | python-reference | 68.031 | 67.619–70.389 | 55.42 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 18.902 | 18.831–21.904 | 78.15 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 9.216 | 9.036–9.500 | 84.22 | equal | 17.72× | — | — |
| pipeline_owlrl | 100 | python-reference | 163.288 | 162.318–163.769 | 55.70 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 34.625 | 30.999–35.167 | 80.52 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 179.439 | 158.598–242.466 | 93.52 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 712.066 | 708.527–789.721 | 60.91 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 42.172 | 40.844–43.240 | 87.18 | equal | 16.88× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1142.797 | 1127.041–1250.259 | 62.07 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 50.772 | 50.033–51.663 | 88.02 | equal | 22.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 208.183 | 206.418–316.351 | 97.02 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-stable-0-2-17 | 2340.190 | 2207.009–2439.242 | 249.55 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 19633.914 | 19506.769–19839.878 | 126.36 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 528.061 | 502.023–573.442 | 127.21 | equal | 37.18× | — | — |
| pipeline_owlrl | 10000 | python-reference | 11577.656 | 11467.221–11832.587 | 134.69 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 566.282 | 549.289–958.784 | 128.77 | equal | 20.45× | — | — |
| pipeline_owlrl | 10000 | turbo-stable-0-2-17 | 3026.204 | 2989.782–3197.986 | 259.00 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 3.558 | 3.473–3.648 | 180.08 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 24.323 | 24.214–24.995 | 180.08 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 2.504 | 2.482–2.641 | 180.08 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 3.966 | 3.878–4.126 | 229.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 2.837 | 2.799–2.943 | 229.45 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 28.027 | 27.341–28.364 | 229.45 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 3.993 | 3.792–4.054 | 287.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 6.247 | 6.111–6.362 | 287.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 58.948 | 57.775–60.298 | 287.51 | reference | — | — | — |
| literal-type | 128 | python-reference | 73.201 | 72.624–74.253 | 420.51 | reference | — | — | — |
| literal-type | 128 | candidate | 5.012 | 4.918–5.120 | 420.51 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 7.908 | 7.811–8.037 | 420.51 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 17.219 | 16.997–17.544 | 586.57 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 201.219 | 199.189–239.493 | 586.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 8.967 | 8.732–9.237 | 586.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 23.750 | 23.662–24.553 | 1054.82 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 263.396 | 258.946–299.650 | 1054.82 | reference | — | — | — |
| literal-type | 512 | candidate | 13.000 | 12.692–13.235 | 1054.82 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 15.371 | 14.818–16.226 | 1656.34 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 384.998 | 380.631–481.129 | 1656.34 | reference | — | — | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 31.780 | 31.242–32.057 | 1656.34 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 45.285 | 44.387–46.483 | 2550.76 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | candidate | 23.296 | 22.606–23.448 | 2550.76 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 506.074 | 498.541–513.946 | 2550.76 | reference | — | — | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.49, rdflib-turbo 0.2.61

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
