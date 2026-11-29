# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.11 with rdflib-turbo 0.2.0a49.
Measured: 2026-11-29T01:46:04.093761+00:00; installed shared native provider and pure Python facade.
Platform: macOS-27.0.1-arm64-arm-64bit-Mach-O. Python: 3.13.18.
Source fingerprint: `eb7e95203a7ca668669154503bbbcf7413535db1e917157618806afe9b19a95e`.

Each row calls the actual public package without the upstream test bridge.
RDF comparison preserves literal terms, graph scope and blank-node sharing;
generated blank-node labels are ignored. Report text and warning text are exact.
CLI RDF serialization is compared as RDF; usage banners compare their first error line.
Export presence checks measure availability only, not class behavior.

Timings are medians after an untimed warmup, excluding input construction and
observation encoding. Every timed repetition must match. Speedups are shown only
when all measured observations agree; they apply to these small fixtures only.
Reference errors/timeouts remain separate and never count as compatibility passes.

Outcomes: {'equal': 56, 'reference_error': 1, 'different': 4, 'reference_timeout': 1}. This catalogue is not universal compatibility coverage.
Every probe is first-party. Each non-equal case is an entry in the
[divergence ledger](../tests/divergences.toml); see ADR 0047.

| Case | Outcome | Differences | Ledger | Speedup |
| --- | --- | --- | --- | --- |
| validate/graph/violation | equal |  |  | 1.01× |
| validate/graph/conforming | equal |  |  | 0.82× |
| validate/dataset/violation | equal |  |  | 1.04× |
| validate/dataset/conforming | equal |  |  | 0.82× |
| validate/store/violation | equal |  |  | 0.83× |
| validate/store/conforming | equal |  |  | 1.31× |
| validate/text/violation | equal |  |  | 1.23× |
| validate/text/conforming | equal |  |  | 0.87× |
| validate/bytes/violation | equal |  |  | 1.16× |
| validate/bytes/conforming | equal |  |  | 0.65× |
| validate/list | equal |  |  | 0.94× |
| validate_each/list | equal |  |  | 0.81× |
| validate/tuple | equal |  |  | 0.92× |
| validate_each/tuple | equal |  |  | 0.75× |
| validate/user-list | equal |  |  | 2.20× |
| validate_each/user-list | equal |  |  | 0.91× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.95× |
| validate_each/legacy-positional | equal |  |  | 0.83× |
| shacl_rules/legacy-positional | equal |  |  | 0.65× |
| validate/rules-focus | equal |  |  | 0.75× |
| shacl_rules/rules-focus | equal |  |  | 0.60× |
| validate/rules-shape | equal |  |  | 0.72× |
| shacl_rules/rules-shape | equal |  |  | 1.18× |
| validate/rules-untargeted | equal |  |  | 0.63× |
| shacl_rules/rules-untargeted | equal |  |  | 0.48× |
| validate/rules-override-target | equal |  |  | 0.68× |
| shacl_rules/rules-override-target | equal |  |  | 0.53× |
| shacl_rules/serialize-trig | equal |  |  | 0.86× |
| shacl_rules/serialize-turtle | equal |  |  | 0.68× |
| shacl_rules/serialize-nt | equal |  |  | 0.71× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.52× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | different | error | gap | — |
| reference/empty-document-autodetection | reference_timeout |  | intentional | — |
| exports/validate | equal |  |  | — |
| exports/validate_each | equal |  |  | — |
| exports/shacl_rules | equal |  |  | — |
| exports/Validator | equal |  |  | — |
| exports/RuleExpandRunner | equal |  |  | — |
| exports/Shape | equal |  |  | — |
| exports/ShapesGraph | equal |  |  | — |
| exports/__version__ | equal |  |  | — |
| cli/shapes-alias | equal |  |  | — |
| cli/allow-infos-alias | equal |  |  | — |
| cli/allow-warnings-alias | equal |  |  | — |
| cli/warning-short | equal |  |  | — |
| cli/max-depth | equal |  |  | — |
| cli/automatic-format | equal |  |  | — |
| cli/focus-whitespace | equal |  |  | — |
| cli/shape-whitespace | equal |  |  | — |
| cli/validate-each | equal |  |  | — |
| cli/rules-selection | equal |  |  | — |
| cli/no-input | equal |  |  | — |
| cli/missing-input | equal |  |  | — |
