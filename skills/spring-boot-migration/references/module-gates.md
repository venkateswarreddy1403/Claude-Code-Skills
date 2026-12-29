# Mandatory Module Migration Gates

## Order of work

For Maven:
1. Root/parent/aggregator POM.
2. Child modules in dependency-aware order.
3. Full reactor validation.

For Gradle:
1. Root settings/build logic, plugins, version catalogs and shared conventions.
2. Subprojects in dependency-aware order.
3. Full multi-project validation.

## Per-component state machine

NOT_STARTED → ANALYZED → CHANGED → REVIEWED → VALIDATED → STABILIZED

A component cannot advance when a required gate fails. The next component remains blocked until the current component is STABILIZED.

## Required gate record

For each parent or module, record:

| Field | Required content |
|---|---|
| Component | Path, artifact/project name |
| Version stage | Exact source → target |
| Dependencies | Direct, managed, transitive, sibling |
| Analysis | Relevant source/config/build findings |
| Changes | Files changed and reason |
| Review | Findings, severity, resolution |
| Build | Exact command, exit code, result |
| Tests | Exact command, counts and result |
| Deprecations | Scan method and remaining findings |
| Exceptions | Third-party limitation, baseline failure, approval |
| Gate decision | PASS / BLOCKED |
| Next component | Must remain unset unless PASS |

## Review criteria

- Every change is required and tied to a documented migration fact or verified compatibility issue.
- Removed APIs are replaced correctly, not merely renamed without semantic review.
- Deprecated APIs/properties are removed where a supported replacement exists.
- No unsupported or stale dependency/plugin remains without an explicit exception.
- No test is deleted, skipped or weakened to make the build green.
- Security, transaction, serialization, database and external API behavior are preserved.
- No secrets, generated noise or unrelated refactoring enter the diff.

## Definition of stable

A component is stable when:
- Required compile/build checks pass.
- Required tests pass, or failures are demonstrated to be pre-existing and unrelated.
- Review findings are resolved.
- Migration-related deprecations are eliminated where replacements exist.
- Dependency and configuration compatibility is established.
- A gate record is complete.

A warning-free build is desirable, but do not promise zero warnings from unrelated compiler/tooling or third-party sources. Report the exact scope of the deprecation scan.

## Failure protocol

If a review or validation fails:
1. Keep the current component as active.
2. Explain the failure and evidence.
3. Fix only within the current scope.
4. Re-review the correction.
5. Re-run the failed and impacted checks.
6. Repeat until stable or blocked.
7. Never continue to the next module merely because time is limited.

If a blocker requires a product, architecture, API or data decision, stop and ask the user. Do not invent approval.
