# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.58 with rdflib-turbo 0.2.87.
Measured: 2026-12-31T18:34:04.257485+00:00; installed shared native provider and pure Python facade.
Platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43. Python: 3.13.18.
Source fingerprint: `8a4b319c6210998e0d94ec682ad9908b52c27c331eb2182bc3dcd1841c9bbb92`.
Package code fingerprint: `ab9b2ab4e852d4328f1c14c99d8d268aaa6b3d67caa321181c9b0f1a46cb2777`.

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
| validate/graph/violation | equal |  |  | 0.56× |
| validate/graph/conforming | equal |  |  | 0.65× |
| validate/dataset/violation | equal |  |  | 0.54× |
| validate/dataset/conforming | equal |  |  | 0.57× |
| validate/store/violation | equal |  |  | 0.68× |
| validate/store/conforming | equal |  |  | 0.72× |
| validate/text/violation | equal |  |  | 0.64× |
| validate/text/conforming | equal |  |  | 0.64× |
| validate/bytes/violation | equal |  |  | 0.64× |
| validate/bytes/conforming | equal |  |  | 0.72× |
| validate/list | equal |  |  | 0.49× |
| validate_each/list | equal |  |  | 0.62× |
| validate/tuple | equal |  |  | 0.61× |
| validate_each/tuple | equal |  |  | 0.61× |
| validate/user-list | equal |  |  | 0.61× |
| validate_each/user-list | equal |  |  | 0.62× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.56× |
| validate_each/legacy-positional | equal |  |  | 0.61× |
| shacl_rules/legacy-positional | equal |  |  | 0.48× |
| validate/rules-focus | equal |  |  | 0.66× |
| shacl_rules/rules-focus | equal |  |  | 0.49× |
| validate/rules-shape | equal |  |  | 0.59× |
| shacl_rules/rules-shape | equal |  |  | 0.43× |
| validate/rules-untargeted | equal |  |  | 0.52× |
| shacl_rules/rules-untargeted | equal |  |  | 0.40× |
| validate/rules-override-target | equal |  |  | 0.51× |
| shacl_rules/rules-override-target | equal |  |  | 0.40× |
| shacl_rules/serialize-trig | equal |  |  | 0.61× |
| shacl_rules/serialize-turtle | equal |  |  | 0.54× |
| shacl_rules/serialize-nt | equal |  |  | 0.50× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.62× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | equal |  |  | — |
| reference/empty-document-autodetection | reference_timeout |  | intentional | — |
| report-text/typed-literal-values | equal |  |  | 0.82× |
| report-text/logical-and-membership-messages | equal |  |  | 1.48× |
| report-text/invalid-html-literal | equal |  |  | 0.37× |
| report-text/several-logical-lists | equal |  |  | 1.09× |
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
