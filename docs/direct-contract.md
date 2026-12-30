# Direct pySHACL comparison

Reference: pySHACL 0.40.2. Turbo: 0.10.54 with rdflib-turbo 0.2.65.
Measured: 2026-12-30T10:41:09.484104+00:00; installed shared native provider and pure Python facade.
Platform: Linux-7.0.0-1024-azure-x86_64-with-glibc2.43. Python: 3.13.18.
Source fingerprint: `f3cb51dd6f8ed37786087dbc93d85c62043186da6d7535b89d2a12c7d486cfb4`.
Package code fingerprint: `cbbe9903d3b26c80b3683478cae2195037d6f4b3924e5f9e84b0d2f5b0e4e59f`.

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
| validate/graph/violation | equal |  |  | 0.73× |
| validate/graph/conforming | equal |  |  | 0.66× |
| validate/dataset/violation | equal |  |  | 0.72× |
| validate/dataset/conforming | equal |  |  | 0.61× |
| validate/store/violation | equal |  |  | 0.70× |
| validate/store/conforming | equal |  |  | 0.72× |
| validate/text/violation | equal |  |  | 0.76× |
| validate/text/conforming | equal |  |  | 0.58× |
| validate/bytes/violation | equal |  |  | 0.72× |
| validate/bytes/conforming | equal |  |  | 0.61× |
| validate/list | equal |  |  | 0.61× |
| validate_each/list | equal |  |  | 0.66× |
| validate/tuple | equal |  |  | 0.61× |
| validate_each/tuple | equal |  |  | 0.64× |
| validate/user-list | equal |  |  | 0.61× |
| validate_each/user-list | equal |  |  | 0.65× |
| validate_each/reject-empty-list | equal |  |  | — |
| validate_each/reject-graph | equal |  |  | — |
| validate_each/reject-text | equal |  |  | — |
| validate/legacy-positional | equal |  |  | 0.73× |
| validate_each/legacy-positional | equal |  |  | 0.64× |
| shacl_rules/legacy-positional | equal |  |  | 0.42× |
| validate/rules-focus | equal |  |  | 0.69× |
| shacl_rules/rules-focus | equal |  |  | 0.50× |
| validate/rules-shape | equal |  |  | 0.63× |
| shacl_rules/rules-shape | equal |  |  | 0.46× |
| validate/rules-untargeted | equal |  |  | 0.53× |
| shacl_rules/rules-untargeted | equal |  |  | 0.41× |
| validate/rules-override-target | equal |  |  | 0.56× |
| shacl_rules/rules-override-target | equal |  |  | 0.41× |
| shacl_rules/serialize-trig | equal |  |  | 0.73× |
| shacl_rules/serialize-turtle | equal |  |  | 0.64× |
| shacl_rules/serialize-nt | equal |  |  | 0.58× |
| shacl_rules/serialize-json-ld | equal |  |  | 0.63× |
| shacl_rules/serialize-xml | reference_error |  | intentional | — |
| inference/rdfs/complete-closure | different | mutation | intentional | — |
| inference/owlrl/complete-closure | different | mutation | intentional | — |
| inference/both/complete-closure | different | mutation | intentional | — |
| errors/shape-load | equal |  |  | — |
| errors/constraint-load | equal |  |  | — |
| errors/rule-load | equal |  |  | — |
| reference/empty-document-autodetection | reference_timeout |  | intentional | — |
| report-text/typed-literal-values | equal |  |  | 0.85× |
| report-text/logical-and-membership-messages | equal |  |  | 1.63× |
| report-text/invalid-html-literal | equal |  |  | 0.38× |
| report-text/several-logical-lists | equal |  |  | 1.28× |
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
