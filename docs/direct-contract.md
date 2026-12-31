# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.57 with rdflib-turbo 0.2.85.
Measured: 2026-12-31T12:53:19.170292+00:00; installed shared native provider and pure Python facade.
Platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43. Python: 3.13.18.
Source fingerprint: `9baad0263e49bad9c867f5092caac544c6086527c9def26a8c94e7304d47b4f0`.
Package code fingerprint: `83ba4775e3b4a82b0e089eee05b0614eabbb7d8927aa4eadeebffde06a6bf797`.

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
| validate/graph/violation | equal |  |  | 0.58× |
| validate/graph/conforming | equal |  |  | 0.60× |
| validate/dataset/violation | equal |  |  | 0.54× |
| validate/dataset/conforming | equal |  |  | 0.60× |
| validate/store/violation | equal |  |  | 0.59× |
| validate/store/conforming | equal |  |  | 0.64× |
| validate/text/violation | equal |  |  | 0.72× |
| validate/text/conforming | equal |  |  | 0.65× |
| validate/bytes/violation | equal |  |  | 0.66× |
| validate/bytes/conforming | equal |  |  | 0.63× |
| validate/list | equal |  |  | 0.66× |
| validate_each/list | equal |  |  | 0.70× |
| validate/tuple | equal |  |  | 0.54× |
| validate_each/tuple | equal |  |  | 0.62× |
| validate/user-list | equal |  |  | 0.61× |
| validate_each/user-list | equal |  |  | 0.67× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.59× |
| validate_each/legacy-positional | equal |  |  | 0.60× |
| shacl_rules/legacy-positional | equal |  |  | 0.46× |
| validate/rules-focus | equal |  |  | 0.65× |
| shacl_rules/rules-focus | equal |  |  | 0.48× |
| validate/rules-shape | equal |  |  | 0.60× |
| shacl_rules/rules-shape | equal |  |  | 0.40× |
| validate/rules-untargeted | equal |  |  | 0.55× |
| shacl_rules/rules-untargeted | equal |  |  | 0.40× |
| validate/rules-override-target | equal |  |  | 0.53× |
| shacl_rules/rules-override-target | equal |  |  | 0.40× |
| shacl_rules/serialize-trig | equal |  |  | 0.62× |
| shacl_rules/serialize-turtle | equal |  |  | 0.61× |
| shacl_rules/serialize-nt | equal |  |  | 0.59× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.62× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | equal |  |  | — |
| reference/empty-document-autodetection | reference_timeout |  | intentional | — |
| report-text/typed-literal-values | equal |  |  | 0.87× |
| report-text/logical-and-membership-messages | equal |  |  | 1.60× |
| report-text/invalid-html-literal | equal |  |  | 0.36× |
| report-text/several-logical-lists | equal |  |  | 1.08× |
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
