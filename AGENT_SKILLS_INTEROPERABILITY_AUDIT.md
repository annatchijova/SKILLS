# Agent Skills Interoperability Audit — General Collection

## Scope and specification

This audit covers the 93 general skills enumerated in the root `README.md`. The `red-team/` collection was excluded from discovery, analysis, and modification. The format baseline is the official Agent Skills specification: <https://agentskills.io/specification> (retrieved and verified on 2026-12-01).

The official requirements applied were: YAML frontmatter followed by Markdown; required string fields `name` and `description`; `name` 1–64 characters, lowercase letters/digits and single hyphens, no leading/trailing hyphen, matching the parent directory; `description` 1–1024 Unicode characters; optional `license` and `compatibility` strings, `compatibility` 1–500 characters; optional string-to-string `metadata`; optional space-delimited string `allowed-tools`. The body has no format restrictions. Unknown top-level fields are not portable specification fields and should be moved under `metadata` unless a client-specific contract demonstrates otherwise.

## Baseline

- Skills audited: 93.
- Valid before remediation: 51.
- Invalid before remediation: 42.
- YAML syntax failures: 39. The common demonstrated cause was an unquoted `:` inside a plain scalar description.
- Description-length violations: 14 (11 overlapped the YAML failures; 3 parsed before remediation).
- BOM/UTF-8, name/directory, required-field, type, duplicate-key, and missing-local-reference violations: none observed in the baseline after parsing was made possible.
- Existing frontmatter used only `name` and `description`; no unsupported top-level metadata was observed.

## Modified files and exact description lengths

| File | Before | After | Reason |
|---|---:|---:|---|
| `acquisition-order-of-volatility/SKILL.md` | 944 | 944 | invalid YAML scalar syntax |
| `agent-trust-boundaries/SKILL.md` | 972 | 972 | invalid YAML scalar syntax |
| `alert-triage-economics/SKILL.md` | 982 | 982 | invalid YAML scalar syntax |
| `beyond-the-fix/SKILL.md` | 956 | 956 | invalid YAML scalar syntax |
| `claim-provenance-discipline/SKILL.md` | 760 | 760 | invalid YAML scalar syntax |
| `client-side-trust-boundary/SKILL.md` | 1142 | 559 | invalid YAML scalar syntax; description >1024 |
| `cloud-control-plane-reasoning/SKILL.md` | 1251 | 569 | invalid YAML scalar syntax; description >1024 |
| `concurrency-reasoning/SKILL.md` | 987 | 987 | invalid YAML scalar syntax |
| `container-trust-boundary/SKILL.md` | 1091 | 568 | invalid YAML scalar syntax; description >1024 |
| `containment-under-uncertainty/SKILL.md` | 923 | 923 | invalid YAML scalar syntax |
| `control-effectiveness-vs-existence/SKILL.md` | 977 | 977 | invalid YAML scalar syntax |
| `credential-material-triage/SKILL.md` | 1133 | 566 | invalid YAML scalar syntax; description >1024 |
| `crypto-misuse-reasoning/SKILL.md` | 950 | 950 | invalid YAML scalar syntax |
| `data-leakage-hunting/SKILL.md` | 1025 | 596 | invalid YAML scalar syntax; description >1024 |
| `data-provenance-mapping/SKILL.md` | 1165 | 520 | invalid YAML scalar syntax; description >1024 |
| `deception-signal-quality/SKILL.md` | 994 | 994 | invalid YAML scalar syntax |
| `decision-record-discipline/SKILL.md` | 899 | 899 | invalid YAML scalar syntax |
| `dependency-provenance/SKILL.md` | 936 | 936 | invalid YAML scalar syntax |
| `destination-driven-construction/SKILL.md` | 1029 | 758 | description >1024 |
| `diagnosing-bugs/SKILL.md` | 960 | 960 | invalid YAML scalar syntax |
| `dual-use-behavior-adjudication/SKILL.md` | 1201 | 470 | invalid YAML scalar syntax; description >1024 |
| `exploitability-triage/SKILL.md` | 925 | 925 | invalid YAML scalar syntax |
| `falsifiable-testing/SKILL.md` | 857 | 857 | invalid YAML scalar syntax |
| `forensic-logging-design/SKILL.md` | 958 | 958 | invalid YAML scalar syntax |
| `hypothesis-driven-hunting/SKILL.md` | 902 | 902 | invalid YAML scalar syntax |
| `incident-timeline-reconstruction/SKILL.md` | 876 | 876 | invalid YAML scalar syntax |
| `intel-source-evaluation/SKILL.md` | 972 | 972 | invalid YAML scalar syntax |
| `irreversible-action-gate/SKILL.md` | 985 | 985 | invalid YAML scalar syntax |
| `known-defect-disposition/SKILL.md` | 1208 | 708 | description >1024 |
| `ot-safety-first-threat-model/SKILL.md` | 1014 | 1014 | invalid YAML scalar syntax |
| `pipeline-trust/SKILL.md` | 1015 | 1015 | invalid YAML scalar syntax |
| `recovery-integrity/SKILL.md` | 904 | 904 | invalid YAML scalar syntax |
| `remediation-driven-reporting/SKILL.md` | 1010 | 1010 | invalid YAML scalar syntax |
| `root-of-trust-reasoning/SKILL.md` | 1039 | 521 | invalid YAML scalar syntax; description >1024 |
| `secret-lifecycle-discipline/SKILL.md` | 904 | 904 | invalid YAML scalar syntax |
| `social-engineering-plausibility/SKILL.md` | 1000 | 1000 | invalid YAML scalar syntax |
| `threat-attribution-restraint/SKILL.md` | 1071 | 507 | invalid YAML scalar syntax; description >1024 |
| `traffic-as-evidence/SKILL.md` | 971 | 971 | invalid YAML scalar syntax |
| `training-serving-parity/SKILL.md` | 1013 | 1013 | invalid YAML scalar syntax |
| `untrusted-sample-handling/SKILL.md` | 1055 | 567 | invalid YAML scalar syntax; description >1024 |
| `working-on-main/SKILL.md` | 1239 | 594 | description >1024 |
| `zero-trust-as-a-claim/SKILL.md` | 1094 | 494 | invalid YAML scalar syntax; description >1024 |

For YAML-invalid files, the “before” length is the Unicode length of the literal description line, because a conforming YAML parser could not construct the field. After quoting, the parsed field length is reported. No skill body was rewritten.

## Validation and tests

- `python3 tools/validate_skills.py`: `SUMMARY skills=93 warnings=0 errors=0`, exit status 0.
- `python3 -m unittest discover -s tests -v`: 6 tests passed.
- Tests include valid, duplicate-key, invalid-YAML, invalid-name, over-limit, and missing-local-reference negative controls.
- `.github/workflows/validate-skills.yml` installs PyYAML, runs the tests, then runs the deterministic validator on pushes and pull requests touching the general collection or validator.
- Output is sorted by path/field and the validator never writes files; any error returns nonzero.

## Integrity checks

- Compared the Markdown body after the closing frontmatter delimiter for all 93 general skills against `HEAD`: zero mismatches.
- `git diff -- red-team/`: empty. The excluded collection was not modified.
- No runtime integration test was run for JetBrains, Claude Code, Codex, or another external agent. This audit therefore claims format/specification compliance only, not runtime interoperability.

## Remaining uncertainties

- The official specification defines the file format and metadata contract; it does not standardize activation quality, body semantics, tool execution policy, sandboxing, progressive-disclosure behavior, or client-specific discovery paths.
- `allowed-tools` is experimental and client support may vary; this collection does not currently use it.
- Actual interoperability still requires integration tests against each target agent implementation. None is claimed here.

## Method and provenance

The audit used live-file verification, a real PyYAML parser with duplicate-key rejection, exact Unicode code-point lengths, deterministic sorted diagnostics, explicit exclusion of `red-team/`, anchored frontmatter-only edits with backups in `/tmp`, and byte-level body comparisons. The official specification is the source for format claims; command output above is the evidence for repository claims.
