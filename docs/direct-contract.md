# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.12 with rdflib-turbo 0.2.0a53.
Measured: 2026-12-01T17:32:51.208425+00:00; installed shared native provider and pure Python facade.
Platform: macOS-27.0.1-arm64-arm-64bit-Mach-O. Python: 3.13.18.
Source fingerprint: `83b438c7cd95804c4673228ea9704ac9f65210d9487d41d2f35d8feda53b4099`.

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
| validate/graph/violation | equal |  |  | 0.92× |
| validate/graph/conforming | equal |  |  | 1.12× |
| validate/dataset/violation | equal |  |  | 0.14× |
| validate/dataset/conforming | equal |  |  | 0.82× |
| validate/store/violation | equal |  |  | 1.88× |
| validate/store/conforming | equal |  |  | 0.65× |
| validate/text/violation | equal |  |  | 0.77× |
| validate/text/conforming | equal |  |  | 0.89× |
| validate/bytes/violation | equal |  |  | 1.64× |
| validate/bytes/conforming | equal |  |  | 3.12× |
| validate/list | equal |  |  | 26.23× |
| validate_each/list | equal |  |  | 1.22× |
| validate/tuple | equal |  |  | 1.20× |
| validate_each/tuple | equal |  |  | 1.14× |
| validate/user-list | equal |  |  | 0.78× |
| validate_each/user-list | equal |  |  | 1.13× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 1.79× |
| validate_each/legacy-positional | equal |  |  | 1.04× |
| shacl_rules/legacy-positional | equal |  |  | 0.31× |
| validate/rules-focus | equal |  |  | 0.58× |
| shacl_rules/rules-focus | equal |  |  | 0.59× |
| validate/rules-shape | equal |  |  | 0.51× |
| shacl_rules/rules-shape | equal |  |  | 0.64× |
| validate/rules-untargeted | equal |  |  | 0.55× |
| shacl_rules/rules-untargeted | equal |  |  | 0.45× |
| validate/rules-override-target | equal |  |  | 0.50× |
| shacl_rules/rules-override-target | equal |  |  | 0.58× |
| shacl_rules/serialize-trig | equal |  |  | 0.85× |
| shacl_rules/serialize-turtle | equal |  |  | 1.53× |
| shacl_rules/serialize-nt | equal |  |  | 0.53× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.62× |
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
