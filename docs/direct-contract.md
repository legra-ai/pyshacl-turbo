# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.24 with rdflib-turbo 0.2.0a71.
Measured: 2026-12-15T00:37:39.803998+00:00; installed shared native provider and pure Python facade.
Platform: macOS-27.0.1-arm64-arm-64bit-Mach-O. Python: 3.13.18.
Source fingerprint: `d31cb3be3f2d6ed87d10fe2e928aa9da1ae3b1750fb3ed4ce2c1c0acea4019eb`.

Each row calls the actual public package without the upstream test bridge.
RDF comparison preserves literal terms, graph scope and blank-node sharing;
generated blank-node labels are ignored. Report text and warning text are exact.
CLI RDF serialization is compared as RDF; usage banners compare their first error line.
Export presence checks measure availability only, not class behavior.

Timings are medians after an untimed warmup, excluding input construction and
observation encoding. Every timed repetition must match. Speedups are shown only
when all measured observations agree; they apply to these small fixtures only.
Reference errors/timeouts remain separate and never count as compatibility passes.

Outcomes: {'equal': 57, 'reference_error': 1, 'different': 3, 'reference_timeout': 1}. This catalogue is not universal compatibility coverage.
Every probe is first-party. Each non-equal case is an entry in the
[divergence ledger](../tests/divergences.toml); see ADR 0047.

| Case | Outcome | Differences | Ledger | Speedup |
| --- | --- | --- | --- | --- |
| validate/graph/violation | equal |  |  | 0.68× |
| validate/graph/conforming | equal |  |  | 0.76× |
| validate/dataset/violation | equal |  |  | 0.82× |
| validate/dataset/conforming | equal |  |  | 0.76× |
| validate/store/violation | equal |  |  | 0.84× |
| validate/store/conforming | equal |  |  | 0.98× |
| validate/text/violation | equal |  |  | 0.89× |
| validate/text/conforming | equal |  |  | 0.62× |
| validate/bytes/violation | equal |  |  | 0.50× |
| validate/bytes/conforming | equal |  |  | 0.61× |
| validate/list | equal |  |  | 0.78× |
| validate_each/list | equal |  |  | 0.80× |
| validate/tuple | equal |  |  | 0.92× |
| validate_each/tuple | equal |  |  | 0.80× |
| validate/user-list | equal |  |  | 0.83× |
| validate_each/user-list | equal |  |  | 0.77× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.58× |
| validate_each/legacy-positional | equal |  |  | 0.80× |
| shacl_rules/legacy-positional | equal |  |  | 0.41× |
| validate/rules-focus | equal |  |  | 0.74× |
| shacl_rules/rules-focus | equal |  |  | 0.53× |
| validate/rules-shape | equal |  |  | 0.60× |
| shacl_rules/rules-shape | equal |  |  | 0.51× |
| validate/rules-untargeted | equal |  |  | 0.41× |
| shacl_rules/rules-untargeted | equal |  |  | 0.26× |
| validate/rules-override-target | equal |  |  | 0.61× |
| shacl_rules/rules-override-target | equal |  |  | 0.84× |
| shacl_rules/serialize-trig | equal |  |  | 0.71× |
| shacl_rules/serialize-turtle | equal |  |  | 0.71× |
| shacl_rules/serialize-nt | equal |  |  | 0.63× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.55× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | equal |  |  | — |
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
