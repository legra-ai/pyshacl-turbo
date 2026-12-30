# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-30T10:11:14.187402+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `fbed3b17a543aee15f6dd48f30193a8d495353df`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.852 | 7.436–7.964 | 83.81 | equal | 12.06× | — | — |
| pipeline_rdfs | 100 | python-reference | 94.716 | 94.236–99.400 | 55.47 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-17 | 24.956 | 24.849–28.360 | 79.84 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 11.166 | 10.819–11.805 | 84.37 | equal | 19.86× | — | — |
| pipeline_owlrl | 100 | python-reference | 221.727 | 219.371–222.976 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-17 | 43.084 | 40.340–44.183 | 82.84 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-17 | 206.615 | 201.516–286.138 | 95.04 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 995.050 | 991.246–1070.686 | 61.02 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 50.139 | 49.554–51.880 | 87.36 | equal | 19.85× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1534.473 | 1522.306–1632.485 | 61.96 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 61.812 | 60.892–63.128 | 88.18 | equal | 24.82× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-17 | 265.560 | 259.319–356.763 | 99.33 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-17 | 4.264 | 4.178–4.378 | 77.74 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 33.010 | 32.796–33.277 | 61.78 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.070 | 3.019–3.135 | 80.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.562 | 38.371–40.746 | 97.03 | reference | — | — | — |
| literal-type | 32 | candidate | 3.456 | 3.366–3.487 | 97.03 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-17 | 4.807 | 4.730–4.919 | 97.03 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-17 | 7.587 | 7.440–7.777 | 178.19 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 79.221 | 78.647–80.149 | 178.19 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 4.694 | 4.571–4.709 | 183.05 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-17 | 9.483 | 9.240–9.642 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 6.000 | 5.838–6.289 | 319.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 102.716 | 102.214–104.605 | 319.57 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 10.843 | 10.608–11.061 | 485.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-17 | 20.884 | 20.732–21.247 | 485.71 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 268.697 | 265.296–296.583 | 485.71 | reference | — | — | — |
| literal-type | 512 | python-reference | 343.951 | 342.159–371.970 | 971.35 | reference | — | — | — |
| literal-type | 512 | candidate | 15.782 | 15.454–15.917 | 971.35 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-17 | 28.797 | 28.425–29.053 | 971.35 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-17 | 38.573 | 37.821–39.993 | 1573.21 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 511.817 | 507.562–576.645 | 1573.21 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 18.612 | 18.169–18.975 | 1573.21 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-17 | 53.330 | 52.840–54.077 | 2470.57 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 662.292 | 659.372–669.191 | 2470.57 | reference | — | — | — |
| literal-type | 1000 | candidate | 28.134 | 27.713–28.576 | 2470.57 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-17: owlrl-turbo 0.2.5, pyshacl-turbo 0.10.34, rdflib-turbo 0.2.17
- candidate: owlrl-turbo 0.2.10, pyshacl-turbo 0.10.54, rdflib-turbo 0.2.65

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
