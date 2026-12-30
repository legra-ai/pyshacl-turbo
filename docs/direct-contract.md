# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.52 with rdflib-turbo 0.2.65.
Measured: 2026-12-30T01:59:26.611039+00:00; installed shared native provider and pure Python facade.
Platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43. Python: 3.13.18.
Source fingerprint: `54e2663df98fe6c43688cf6f39cf08ae5c21025250b07b0fd1e3640f275b464c`.
Package code fingerprint: `4b9ff8c7cb490febe19dcd5207b8b32d86dbbe9c2900a8825647c3fe625f7121`.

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
| validate/graph/violation | equal |  |  | 0.96× |
| validate/graph/conforming | equal |  |  | 0.61× |
| validate/dataset/violation | equal |  |  | 0.72× |
| validate/dataset/conforming | equal |  |  | 0.63× |
| validate/store/violation | equal |  |  | 0.75× |
| validate/store/conforming | equal |  |  | 0.56× |
| validate/text/violation | equal |  |  | 0.68× |
| validate/text/conforming | equal |  |  | 0.69× |
| validate/bytes/violation | equal |  |  | 0.67× |
| validate/bytes/conforming | equal |  |  | 0.72× |
| validate/list | equal |  |  | 0.62× |
| validate_each/list | equal |  |  | 0.64× |
| validate/tuple | equal |  |  | 0.63× |
| validate_each/tuple | equal |  |  | 0.68× |
| validate/user-list | equal |  |  | 0.59× |
| validate_each/user-list | equal |  |  | 0.70× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.58× |
| validate_each/legacy-positional | equal |  |  | 0.69× |
| shacl_rules/legacy-positional | equal |  |  | 0.53× |
| validate/rules-focus | equal |  |  | 0.74× |
| shacl_rules/rules-focus | equal |  |  | 0.51× |
| validate/rules-shape | equal |  |  | 0.63× |
| shacl_rules/rules-shape | equal |  |  | 0.52× |
| validate/rules-untargeted | equal |  |  | 0.58× |
| shacl_rules/rules-untargeted | equal |  |  | 0.53× |
| validate/rules-override-target | equal |  |  | 0.59× |
| shacl_rules/rules-override-target | equal |  |  | 0.44× |
| shacl_rules/serialize-trig | equal |  |  | 0.65× |
| shacl_rules/serialize-turtle | equal |  |  | 0.58× |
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
| report-text/typed-literal-values | equal |  |  | 0.88× |
| report-text/logical-and-membership-messages | equal |  |  | 1.69× |
| report-text/invalid-html-literal | equal |  |  | 0.37× |
| report-text/several-logical-lists | equal |  |  | 1.18× |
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
