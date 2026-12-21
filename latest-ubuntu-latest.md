# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-21T19:18:26.691470+00:00; platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43.
Harness revision: `af18b162cffd93500457826c1215dc073d552a02`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 7.478 | 7.259–7.607 | 79.98 | equal | 10.21× | — | — |
| pipeline_rdfs | 100 | python-reference | 76.371 | 76.174–80.255 | 55.43 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-stable-0-2-1 | 22.561 | 22.098–26.212 | 78.75 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 18.182 | 17.860–21.441 | 80.68 | equal | 10.11× | — | — |
| pipeline_owlrl | 100 | python-reference | 183.887 | 181.087–195.772 | 55.76 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-stable-0-2-1 | 40.207 | 36.949–41.186 | 81.92 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-stable-0-2-1 | 185.948 | 183.321–257.382 | 94.87 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 796.686 | 785.260–865.808 | 60.95 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 52.866 | 51.526–53.840 | 83.43 | equal | 15.07× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1270.459 | 1245.376–1339.321 | 61.98 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 120.866 | 118.508–127.024 | 84.72 | equal | 10.51× | — | — |
| pipeline_owlrl | 1000 | turbo-stable-0-2-1 | 246.436 | 241.359–336.612 | 98.39 | different | — | — | — |
| literal-reflexivity | 32 | turbo-stable-0-2-1 | 4.629 | 4.512–4.891 | 77.38 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 32 | python-reference | 26.599 | 26.217–26.961 | 61.43 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 3.845 | 3.795–3.968 | 77.43 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 30.563 | 29.910–30.831 | 110.55 | reference | — | — | — |
| literal-type | 32 | candidate | 4.328 | 4.244–4.431 | 110.55 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | turbo-stable-0-2-1 | 5.115 | 5.070–5.207 | 110.55 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | turbo-stable-0-2-1 | 7.619 | 7.502–7.653 | 171.49 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 65.212 | 64.015–66.086 | 171.49 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 6.916 | 6.821–7.059 | 182.73 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | turbo-stable-0-2-1 | 9.506 | 9.366–12.170 | 319.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | candidate | 8.654 | 8.578–8.829 | 319.06 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 128 | python-reference | 80.713 | 79.667–86.635 | 319.06 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 19.128 | 18.910–19.555 | 485.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | turbo-stable-0-2-1 | 19.820 | 19.640–20.275 | 485.26 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 218.202 | 214.224–259.630 | 485.26 | reference | — | — | — |
| literal-type | 512 | python-reference | 289.791 | 284.592–325.493 | 953.28 | reference | — | — | — |
| literal-type | 512 | candidate | 26.257 | 26.037–26.722 | 953.28 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | turbo-stable-0-2-1 | 27.224 | 26.820–27.663 | 953.28 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | turbo-stable-0-2-1 | 36.153 | 35.619–37.409 | 1558.16 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 424.457 | 421.588–495.212 | 1558.16 | reference | — | — | — |
| literal-reflexivity | 1000 | candidate | 35.563 | 35.364–36.413 | 1558.16 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | turbo-stable-0-2-1 | 51.457 | 50.651–53.519 | 2470.15 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 543.480 | 537.254–554.476 | 2470.15 | reference | — | — | — |
| literal-type | 1000 | candidate | 50.421 | 49.346–55.170 | 2470.15 | different | — | logical_inplace_owlrl_different | — |

## Exact product versions

- python-reference: owlrl 7.6.2, pyshacl 0.40.1, rdflib 7.6.0
- turbo-stable-0-2-1: owlrl-turbo 0.2.1, pyshacl-turbo 0.10.27, rdflib-turbo 0.2.1
- candidate: owlrl-turbo 0.2.2, pyshacl-turbo 0.10.33, rdflib-turbo 0.2.14

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
