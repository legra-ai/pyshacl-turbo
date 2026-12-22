# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-22T09:45:07.911955+00:00; platform: macOS-26.7.3-arm64-arm-64bit-Mach-O.
Harness revision: `7ec4ddb91d031987656992f430eddbaac6d95f86`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 12.260 | 10.381–13.983 | 59.58 | equal | 4.41× | — | — |
| pipeline_rdfs | 100 | python-reference | 54.099 | 53.805–55.994 | 59.38 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 15.575 | 15.069–18.555 | 60.56 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 13.221 | 13.096–17.097 | 60.03 | equal | 10.32× | — | — |
| pipeline_owlrl | 100 | python-reference | 136.377 | 132.371–145.767 | 59.61 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 28.139 | 26.088–32.434 | 61.89 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 135.986 | 123.774–183.668 | 77.19 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 727.829 | 607.738–774.582 | 64.89 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 40.416 | 37.986–43.555 | 65.09 | equal | 18.01× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1041.394 | 973.882–1171.572 | 65.97 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 92.908 | 82.897–103.993 | 64.75 | equal | 11.21× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 180.837 | 172.061–257.985 | 78.16 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.385 | 4.096–5.660 | 56.36 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 20.275 | 19.657–21.639 | 47.53 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.752 | 3.620–4.174 | 56.50 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 25.964 | 24.104–28.466 | 47.23 | reference | — | — | — |
| literal-type | 32 | candidate | 3.544 | 3.520–3.872 | 56.38 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 4.986 | 4.532–5.851 | 56.41 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 7.028 | 6.800–7.839 | 56.70 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 53.265 | 49.412–70.236 | 47.52 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 5.784 | 5.740–5.824 | 56.94 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 7.945 | 7.856–8.582 | 56.84 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 7.629 | 7.223–8.226 | 56.89 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 64.539 | 64.027–65.621 | 47.48 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 16.882 | 15.251–19.161 | 59.47 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 18.254 | 16.091–20.649 | 59.33 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 264.910 | 192.783–290.191 | 49.08 | reference | — | — | — |
| literal-type | 512 | python-reference | 420.855 | 331.678–524.303 | 49.38 | reference | — | — | — |
| literal-type | 512 | candidate | 44.046 | 31.783–70.814 | 59.83 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 33.484 | 26.157–66.863 | 59.66 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 45.303 | 38.156–57.181 | 62.59 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 455.801 | 362.002–533.808 | 51.38 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 26.637 | 25.359–27.948 | 62.72 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 46.775 | 40.554–52.792 | 63.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 505.745 | 471.506–559.473 | 51.92 | reference | — | — | — |
| literal-type | 1000 | candidate | 46.233 | 39.195–56.283 | 63.34 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.35, rdflib-turbo 0.2.17

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
