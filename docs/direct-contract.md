# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.49 with rdflib-turbo 0.2.65.
Measured: 2026-12-29T14:05:46.284987+00:00; installed shared native provider and pure Python facade.
Platform: macOS-27.0.1-arm64-arm-64bit-Mach-O. Python: 3.13.18.
Source fingerprint: `874d4bbb0083ca50d75acab01ee06d08d9795ef1ed98be0ff51111e5d51f3e38`.
Package code fingerprint: `0c566476a0944d0140a50c1a5767f379d02d835be0ca43b61863d68d73506ff0`.

Each row calls the actual public package without the upstream test bridge.
RDF comparison preserves literal terms, graph scope and blank-node sharing;
generated blank-node labels are ignored. Report text and warning text are exact.
CLI RDF serialization is compared as RDF; usage banners compare their first error line.
Export presence checks measure availability only, not class behavior.

Timings are medians after an untimed warmup, excluding input construction and
observation encoding. Every timed repetition must match. Speedups are shown only
when all measured observations agree; they apply to these small fixtures only.
Reference errors/timeouts remain separate and never count as compatibility passes.

Outcomes: {'equal': 61, 'reference_error': 1, 'different': 3, 'reference_timeout': 1}. This catalogue is not universal compatibility coverage.
Every probe is first-party. Each non-equal case is an entry in the
[divergence ledger](../tests/divergences.toml); see ADR 0047.

| Case | Outcome | Differences | Ledger | Speedup |
| --- | --- | --- | --- | --- |
| validate/graph/violation | equal |  |  | 1.13× |
| validate/graph/conforming | equal |  |  | 0.10× |
| validate/dataset/violation | equal |  |  | 0.76× |
| validate/dataset/conforming | equal |  |  | 0.59× |
| validate/store/violation | equal |  |  | 3.13× |
| validate/store/conforming | equal |  |  | 0.75× |
| validate/text/violation | equal |  |  | 0.71× |
| validate/text/conforming | equal |  |  | 0.74× |
| validate/bytes/violation | equal |  |  | 0.74× |
| validate/bytes/conforming | equal |  |  | 0.77× |
| validate/list | equal |  |  | 0.63× |
| validate_each/list | equal |  |  | 0.57× |
| validate/tuple | equal |  |  | 0.49× |
| validate_each/tuple | equal |  |  | 0.73× |
| validate/user-list | equal |  |  | 0.46× |
| validate_each/user-list | equal |  |  | 0.55× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.69× |
| validate_each/legacy-positional | equal |  |  | 0.48× |
| shacl_rules/legacy-positional | equal |  |  | 0.65× |
| validate/rules-focus | equal |  |  | 0.67× |
| shacl_rules/rules-focus | equal |  |  | 0.53× |
| validate/rules-shape | equal |  |  | 0.52× |
| shacl_rules/rules-shape | equal |  |  | 0.24× |
| validate/rules-untargeted | equal |  |  | 0.61× |
| shacl_rules/rules-untargeted | equal |  |  | 0.40× |
| validate/rules-override-target | equal |  |  | 0.56× |
| shacl_rules/rules-override-target | equal |  |  | 0.51× |
| shacl_rules/serialize-trig | equal |  |  | 0.64× |
| shacl_rules/serialize-turtle | equal |  |  | 0.67× |
| shacl_rules/serialize-nt | equal |  |  | 0.56× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.12× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | equal |  |  | — |
| reference/empty-document-autodetection | reference_timeout |  | intentional | — |
| report-text/typed-literal-values | equal |  |  | 0.82× |
| report-text/logical-and-membership-messages | equal |  |  | 1.35× |
| report-text/invalid-html-literal | equal |  |  | 0.30× |
| report-text/several-logical-lists | equal |  |  | 0.97× |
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
