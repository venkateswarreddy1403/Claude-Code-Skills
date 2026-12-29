# Independent technical review checklist

**Purpose:** provide a repeatable, adversarial second-person review for the Spring Boot 3.5.16 → 4.2.1 migration knowledge base. This checklist is a review instrument, not evidence that a review has already occurred.

## Review identity and scope

- Repository: `venkateswarreddy1403/Claude-Code-Skills`
- Route: Spring Boot 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1
- Primary audit: `coverage-audit-3-5-16-to-4-2-1.md`
- API inventory: `api-and-behavior-migration-4x.md`
- Review must be performed by a technically competent person other than the author of the documentation changes.
- Review the exact commit SHA and do not approve a moving branch without recording the SHA.

## Reviewer record — complete only after review

| Field | Value |
|---|---|
| Reviewer name / GitHub handle | NOT-YET-RECORDED |
| Reviewer role / relevant experience | NOT-YET-RECORDED |
| Commit SHA reviewed | NOT-YET-RECORDED |
| Review date (UTC) | NOT-YET-RECORDED |
| Overall outcome | NOT-YET-REVIEWED |
| Review evidence / PR / issue URL | NOT-YET-RECORDED |

## A. Audit arithmetic and denominator integrity

- [ ] Recalculate every category numerator, denominator and weighted contribution.
- [ ] Verify the total review-unit denominator equals the sum of the category denominators (currently 2,740).
- [ ] Verify the API count independently from the 21 Markdown tables (currently 258 data rows, excluding headers and separators).
- [ ] Verify the six CI fixture units are supported by the linked historical run and are not represented as a current rerunnable workflow.
- [ ] Confirm NOT-APPLICABLE vendor units have explicit, narrow rationale and become applicable for a real project dependency graph.
- [ ] Check for duplicated facts counted more than once across categories or documents.
- [ ] Confirm that changing the document count, row count or category weight has not been used to inflate the score.

## B. Source accuracy and provenance

- [ ] Open each official source referenced by the audit and verify it covers the stated release/version.
- [ ] Verify exact source and target patch versions for all three BOM comparisons.
- [ ] Spot-check source URLs, titles, release dates and checked dates.
- [ ] Confirm each material migration claim has a version-specific official source.
- [ ] Check that inferred consequences are labelled as such and are not presented as official statements.
- [ ] Confirm no release-note summary is described as a complete Javadoc/signature diff.
- [ ] Verify versioned documentation is not being generalized to unsupported patch versions.

## C. Mandatory migration changes

- [ ] Boot 3.5 → 4.0: review Jakarta/Servlet baseline, removed Boot 3.x deprecated APIs, package moves, starter/module changes and build-plugin changes.
- [ ] Boot 4.0 → 4.1: review Boot 4.0 deprecation removals, Framework 7.0/7.1 differences, build and AOT behavior.
- [ ] Boot 4.1 → 4.2: review RestTemplate/TestRestTemplate deprecation, forwarded-header configuration, AMQP starter split, Tomcat property moves/defaults and other Boot 4.2 behavior changes.
- [ ] Review Spring Security 7.1/7.2 authorization, OAuth2, firewall, MFA and authentication changes.
- [ ] Review Spring Data 2026.0/2026.1 API and runtime behavior changes.
- [ ] Review Spring AMQP 4.1/4.2, Spring Kafka 4.1/4.2, Spring Batch 6.1 and Spring Integration 7.1/7.2.
- [ ] Verify exact dependency versions against the published source/target BOMs, not release-train names alone.
- [ ] Confirm all changed properties and defaults are backed by the exact changelog/appendix source versions.

## D. Security and patch review

- [ ] Verify the four Boot CVE advisories, affected ranges, fixed versions and exploit preconditions.
- [ ] Verify the eight Spring Cloud advisories and distinguish Cloud component fixes from Boot version fixes.
- [ ] Verify the Spring Kafka advisory and exact affected/fixed component versions.
- [ ] Confirm OSS fixes are not conflated with enterprise-only backports.
- [ ] Check that patch-release indexes are not described as exhaustive issue-by-issue review.
- [ ] Confirm security recommendations do not introduce unsupported overrides or weaken application controls.

## E. Build and validation evidence

- [ ] Confirm Maven and Gradle examples are treated as separate validation paths.
- [ ] Verify the recorded CI run's commit, jobs, conclusion and commands.
- [ ] Confirm Maven multi-module, Maven AOT processing, Gradle single-project, Gradle multi-project/version-catalog and runtime integration evidence is described within its actual scope.
- [ ] Confirm Maven AOT processing is not mislabelled as GraalVM native-image compilation.
- [ ] Confirm no production application, third-party vendor graph or native executable is claimed as tested.
- [ ] If executable fixtures are reintroduced, require a new successful run on the reviewed commit.

## F. Migration usefulness and clarity

- [ ] For each critical change, verify the record explains who is affected, how to detect it, what action to take and how to validate it.
- [ ] Check that no replacement API/property has been invented where the official source states none.
- [ ] Confirm examples are minimal, version-correct and do not silently omit required dependencies/configuration.
- [ ] Confirm ambiguous, unknown or unsupported behavior is marked UNKNOWN/NOT-YET-VERIFIED.
- [ ] Check links between SKILL.md, release status, source register, route audit and transition references.

## Findings log

Record each finding with a stable ID. Do not silently edit the score to resolve a finding; first fix the source document, then re-run the relevant checks.

| ID | Severity (BLOCKER / HIGH / MEDIUM / LOW) | File and section | Finding / evidence | Required correction | Status |
|---|---|---|---|---|---|
| — | — | — | No independent findings recorded yet | Await independent review | OPEN |

## Sign-off criteria

The reviewer may recommend **ACCEPT** only when:
1. All BLOCKER and HIGH findings are fixed or explicitly accepted by the project owner with rationale.
2. The audit arithmetic and source provenance are independently verified.
3. Mandatory breaking changes and security advisories have no material omissions.
4. The scope limits and NOT-APPLICABLE decisions are sound.
5. The reviewed commit SHA and final findings are recorded.

Possible outcomes: **ACCEPT**, **ACCEPT WITH ACTIONS**, or **REJECT / REWORK REQUIRED**.

Do not mark the independent-review unit complete based on self-review, an automated check, or this checklist's existence. The reviewer must be a separate person and must record the outcome.
