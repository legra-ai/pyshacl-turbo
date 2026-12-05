# Versioned shared-dataset pipeline benchmarks

Serial isolated wheel environments; parse → in-place inference → validation, including shape compilation and full public report output. Shapes are parsed before timing. Python uses the original three libraries; shared Turbo retains one native dataset; historical Turbo includes RDFLib conversion. One warmup precedes retained timing samples. Independent cold processes measure whole-process peak RSS before observation encoding. Full-output speedups require stable, completely equal outputs. Generalized RDF differences remain visible. No timing threshold on shared CI runners. Closed literal fanout profiles separately measure only the public in-place OWL-RL invocation through a call-local owner; capture setup/cleanup and all observation encoding are outside timers. Raw full-API comparison remains unchanged. A separate logical_inplace_owlrl result excludes only independently validated container/return route fields; complete raw namespace order, caches, effects and context still must match, with full raw warm/cold stability.

Measured: 2026-12-05T13:48:08.124006+00:00; platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
Harness revision: `591fd9ef475a2c85ddd01bf0c686563dd428dda8`; dirty source tree: `False`. Candidate wheel source revisions and hashes are retained in the raw evidence.

| Operation/profile | Nodes | Environment | Median ms | Min–max ms | Peak MiB | Full-output parity | Speedup vs Python | Logical in-place OWL-RL status | Logical in-place ratio vs Python |
|---|---:|---|---:|---:|---:|---|---:|---|---:|
| pipeline_rdfs | 100 | candidate | 9.175 | 8.795–9.311 | 79.77 | equal | 10.43× | — | — |
| pipeline_rdfs | 100 | python-reference | 95.670 | 95.069–98.481 | 55.55 | reference | — | — | — |
| pipeline_rdfs | 100 | turbo-historical | 27.286 | 26.851–31.851 | 53.65 | different | — | — | — |
| pipeline_owlrl | 100 | candidate | 20.151 | 19.819–20.670 | 80.42 | equal | 10.94× | — | — |
| pipeline_owlrl | 100 | python-reference | 220.505 | 219.215–225.758 | 55.77 | reference | — | — | — |
| pipeline_owlrl | 100 | turbo-historical | 42.649 | 41.197–45.320 | 53.70 | different | — | — | — |
| pipeline_rdfs | 1000 | turbo-historical | 271.017 | 266.151–361.129 | 82.14 | different | — | — | — |
| pipeline_rdfs | 1000 | python-reference | 999.540 | 997.208–1122.467 | 61.01 | reference | — | — | — |
| pipeline_rdfs | 1000 | candidate | 65.845 | 64.353–66.566 | 83.82 | equal | 15.18× | — | — |
| pipeline_owlrl | 1000 | python-reference | 1529.217 | 1507.027–1622.937 | 62.06 | reference | — | — | — |
| pipeline_owlrl | 1000 | candidate | 125.411 | 123.897–126.128 | 84.42 | equal | 12.19× | — | — |
| pipeline_owlrl | 1000 | turbo-historical | 361.908 | 353.575–439.128 | 88.50 | different | — | — | — |
| pipeline_rdfs | 10000 | turbo-historical | 4046.866 | 3911.392–4341.457 | 400.44 | different | — | — | — |
| pipeline_rdfs | 10000 | python-reference | 27442.891 | 27338.167–27514.745 | 127.03 | reference | — | — | — |
| pipeline_rdfs | 10000 | candidate | 839.698 | 832.068–862.133 | 127.29 | equal | 32.68× | — | — |
| pipeline_owlrl | 10000 | python-reference | 15668.430 | 15614.798–15787.887 | 135.24 | reference | — | — | — |
| pipeline_owlrl | 10000 | candidate | 1593.990 | 1543.623–2099.112 | 128.02 | equal | 9.83× | — | — |
| pipeline_owlrl | 10000 | turbo-historical | 5965.523 | 5893.006–6002.905 | 457.96 | different | — | — | — |
| literal-reflexivity | 32 | python-reference | 32.712 | 32.595–33.205 | 169.33 | reference | — | — | — |
| literal-reflexivity | 32 | candidate | 4.987 | 4.902–5.105 | 169.33 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | candidate | 5.663 | 5.520–5.690 | 202.19 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 32 | python-reference | 38.095 | 37.927–38.624 | 202.19 | reference | — | — | — |
| literal-reflexivity | 128 | candidate | 8.455 | 8.192–8.553 | 240.84 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 128 | python-reference | 80.044 | 79.469–80.873 | 240.84 | reference | — | — | — |
| literal-type | 128 | python-reference | 100.893 | 100.391–101.590 | 329.46 | reference | — | — | — |
| literal-type | 128 | candidate | 10.415 | 10.203–10.611 | 329.46 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 512 | python-reference | 274.857 | 273.106–319.340 | 440.29 | reference | — | — | — |
| literal-reflexivity | 512 | candidate | 21.846 | 21.306–21.940 | 440.29 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 512 | python-reference | 354.241 | 351.395–395.776 | 753.79 | reference | — | — | — |
| literal-type | 512 | candidate | 29.142 | 28.846–30.426 | 753.79 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | candidate | 38.885 | 38.182–40.077 | 1159.58 | different | — | logical_inplace_owlrl_different | — |
| literal-reflexivity | 1000 | python-reference | 524.540 | 517.633–617.863 | 1159.58 | reference | — | — | — |
| literal-type | 1000 | candidate | 52.652 | 52.019–53.854 | 1753.97 | different | — | logical_inplace_owlrl_different | — |
| literal-type | 1000 | python-reference | 674.643 | 669.524–692.112 | 1753.97 | reference | — | — | — |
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
- candidate: owlrl-turbo 0.2.0a2, pyshacl-turbo 0.10.16, rdflib-turbo 0.2.0a55

Raw observations, every timing/RSS sample, wheel/native hashes and dependency locks accompany this report.
Whole-process peak RSS includes imports and retained output. Small synthetic workloads do not establish universal speedups.
