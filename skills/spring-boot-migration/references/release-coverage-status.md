# Release-by-Release Documentation Coverage Status

**Status snapshot:** 2026-12-29  
**Overall knowledge-base status:** PARTIAL — do not describe the entire library as equivalent in completeness to the full official Spring documentation.

"File exists" does not mean "source set fully reviewed". Status is based on source coverage and evidence, not the number of Markdown files.

| Release line | Local references | Status | Required work before marking migration-ready |
|---|---|---|---|
| 2.0 | releases-2x.md | NOT-COVERED | Capture exact release notes, requirements, BOM/plugin changes and migration-sensitive changes. |
| 2.1 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.2 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.3 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.4 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.5 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.6 | releases-2x.md | NOT-COVERED | Capture exact release notes and relevant patch notes. |
| 2.7 | releases-2x.md, transitions/2x-to-3x.md | PARTIAL | Expand full 2.7 release/patch coverage and bridge requirements. |
| 3.0 | releases-3x.md, transitions/2x-to-3x.md | PARTIAL | Expand migration guide sections, release notes, patch notes and domain changes. |
| 3.1 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review full release/patch notes, BOM, plugins and property changes. |
| 3.2 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review full release/patch notes, BOM, plugins and property changes. |
| 3.3 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review full release/patch notes, BOM, plugins and property changes. |
| 3.4 | releases-3x.md, transitions/3x-minor-lines.md | PARTIAL | Review full release/patch notes, BOM, plugins and property changes. |
| 3.5 | releases-3x.md, transitions/3x-minor-lines.md, transitions/3-5-to-4-0.md, transitions/3-5-to-4-0-detailed-inventory.md, transitions/config-property-diff-3-4-6-to-3-5-0.md, transitions/patch-notes-3-5.md, transitions/bom-diff-3-5-16-to-4-0-11.md, transitions/build-plugin-diff-3-5-to-4-0.md | PARTIAL | Captured 3.5.0 property changelog, 3.5.0–3.5.16 patch index and 3.5.16 → 4.0.11 BOM/build-plugin comparison. Full patch issue/security detail and a third-party vendor matrix for the actual application remain open. Representative Maven/Gradle fixtures now pass; this does not replace production application validation. |
| 4.0 | releases-4x.md, transitions/3-5-to-4-0.md, transitions/3-5-to-4-0-detailed-inventory.md, transitions/config-property-diff-3-5-8-to-4-0-0.md, transitions/property-appendix-diff-3-5-16-to-4-0-10.md, transitions/bom-diff-3-5-16-to-4-0-11.md, transitions/release-notes-4-0.md, transitions/patch-notes-4-0.md, transitions/build-plugin-diff-3-5-to-4-0.md, transitions/ecosystem-compatibility-3-5-to-4-0.md | PARTIAL | Captured official 4.0 migration/configuration/release notes, 3.5.16 → 4.0.11 BOM, 3.5.16 → 4.0.10 property appendix, patch index and selected plugin APIs. Still need application-classpath metadata, full issue/security review and broader ecosystem matrices. |
| 4.1 | releases-4x.md, transitions/api-and-behavior-migration-4x.md, transitions/4-0-to-4-1.md, transitions/release-notes-4-1.md, transitions/patch-notes-4-1.md, transitions/config-property-diff-4-0-7-to-4-1-0.md, transitions/property-appendix-diff-4-0-10-to-4-1-3.md, transitions/bom-diff-4-0-11-to-4-1-4.md, transitions/build-plugin-diff-4-0-to-4-1.md, transitions/spring-grpc-1-0-to-1-1.md, transitions/ecosystem-compatibility-4-0-to-4-1.md | PARTIAL | Captured 4.1.0 release/configuration notes, 4.1.0–4.1.4 patch index, exact BOM comparison, adjacent-patch 4.0.10 → 4.1.3 property appendix discovery baseline, build-plugin changes and gRPC 1.1 migration. The curated portfolio API inventories are recorded; generated full-signature diffs and full patch issue/security review remain. Representative Maven/Gradle fixtures now pass; production application validation remains. |
| 4.2 | releases-4x.md, transitions/api-and-behavior-migration-4x.md, transitions/4-1-to-4-2.md, transitions/release-notes-4-2.md, transitions/patch-notes-4-2.md, transitions/config-property-diff-4-1-3-to-4-2-0.md, transitions/property-appendix-diff-4-1-3-to-4-2-0.md, transitions/property-appendix-version-resolution-audit.md, transitions/bom-diff-4-1-4-to-4-2-1.md, transitions/build-plugin-diff-4-1-to-4-2.md, transitions/ecosystem-compatibility-4-1-to-4-2.md | PARTIAL | Captured 4.2.0 release/configuration notes, 4.2.1 patch notes, exact 4.1.4 → 4.2.1 BOM diff, and an adjacent-patch 4.1.3 → 4.2.0 property-appendix comparison (not an exact route-patch diff), plus build-plugin/ecosystem checks. Exact-route property metadata comparisons for 3.5.16 → 4.0.11, 4.0.11 → 4.1.4 and 4.1.4 → 4.2.1 remain NOT-COVERED; adjacent appendix diffs are discovery baselines only. Spring Cloud 2026.0.1 is documented as based on Boot 4.2.1; verify exact patch/module compatibility. Added source-verified curated API/behavior inventories for Boot 4.0–4.2, Framework 7.0/7.1, Security 7.1/7.2, Data 2026.0/2026.1, AMQP 4.1/4.2, Kafka 4.1/4.2 and Batch 6.1. The Boot 4.0 deprecation status at the 4.1 and 4.2 waypoints is cross-checked against versioned Javadocs; the OperationMethod source discrepancy is documented. Full public-signature diff and patch/security issue classification remain outside this curated inventory. |

## What this status means

- **NOT-COVERED:** no sufficiently detailed local release-specific knowledge has been established for this line.
- **PARTIAL:** curated migration highlights and selected exact comparisons exist, but coverage is not exhaustive against the official source set.
- **MIGRATION-READY:** may be assigned only after the required source set and topic checklist in documentation-coverage.md are completed, validated and reviewed.

No full feature line is being declared MIGRATION-READY at this snapshot. This is intentional.

## Phase 1 progress — 3.5 → 4.0

- Added the detailed offline inventory from the official Boot 4.0 migration guide, including starter mappings, removals and major platform changes.
- Preserved the official 3.5.0 and 4.0.0 configuration changelog tables.
- Compared versioned application-property appendices for 3.5.16 and 4.0.10: 134 added keys, 134 removed keys and 17 changed displayed defaults.
- Compared published Maven BOMs for 3.5.16 and 4.0.11, including property and managed-coordinate changes.
- Added 3.5.0–3.5.16 and 4.0.0–4.0.11 patch-note indexes.
- Compared selected Maven and Gradle plugin documentation and public BootJar/BootWar/BootBuildImage API summaries. Recorded removed launch-script/classic-loader options and the Maven includeOptional default change.
- Added curated compatibility notes for Framework 7, Security 7, Data 2025.1, Batch 6, AMQP 4, Kafka 4, Integration 7 and Spring Cloud.
- Remaining: exact application-classpath metadata, full patch issue/security review, complete third-party matrices and reproducible example/build validation.

## Phase 2 progress — 4.0 → 4.1

- Added 4.1.0 release notes and 4.1.0–4.1.4 patch-note index.
- Preserved the 4.1.0 configuration changelog (4.0.7 → 4.1.0).
- Compared versioned property appendices for 4.0.10 and 4.1.3.
- Compared published Maven BOMs for 4.0.11 and 4.1.4.
- Added Maven/Gradle plugin changes, Spring gRPC 1.0 → 1.1 migration notes and curated Spring portfolio compatibility notes.
- Captured the 4.1.4 gRPC server-reflection default change.
- Added source-verified Spring Security 7.1, Spring Data 2026.0, Spring AMQP 4.1, Spring Kafka 4.1 and Spring Integration 7.1 migration/compatibility notes.
- Remaining: complete project-specific API inventories, full patch issue/security review and reproducible build/test validation.

## Phase 3 progress — 4.1 → 4.2

- Added 4.2.0 release notes and 4.2.1 patch-note summary.
- Preserved the 4.2.0 configuration changelog (4.1.3 → 4.2.0).
- Compared versioned property appendices for 4.1.3 and 4.2.0.
- Compared published Maven BOMs for 4.1.4 and 4.2.1.
- Added Maven/Gradle plugin and curated ecosystem compatibility notes.
- Added the exact route system-requirements matrix; GraalVM and Native Build Tools requirements are now source-verified for all three transition stages.
- Updated the compatibility evidence: Spring Cloud 2026.0.1 (released 2026-12-18) explicitly states it is based on Spring Boot 4.2.1. Exact compatibility for other Boot 4.2 patches and individual Cloud modules still requires checking.
- Added source-verified Spring Security 7.2, Spring Data 2026.1, Spring Batch 6.1, Spring AMQP 4.2, Spring Kafka 4.2 and Spring Integration 7.2 migration/compatibility notes.
- Representative Maven multi-module/AOT and Gradle single/multi-project fixtures, including live HTTP tests, passed CI run 52576789788 (Java 25, Gradle 9.2.1). This does not validate a native-image executable or production application.
- Remaining: exhaustive API signature inventories, third-party vendor compatibility for actual project dependencies, exact app classpath checks and independent second technical review.

## Completion workflow

For each release line:
1. Obtain official source material through a maintainer-controlled research/update process.
2. Fill a version-specific document using release-reference-template.md.
3. Record relevant changes using the schema in documentation-coverage.md.
4. Compare exact Boot BOM, system requirements, application-properties appendices and Maven/Gradle plugin docs.
5. Add exact patch notes for the relevant version range.
6. Validate examples where possible and label them accurately.
7. Have a second technical review for version accuracy and missing topics.
8. Update this status only when evidence supports it.

## Migration-agent rule

If the user's source-to-target route includes a NOT-COVERED line, do not perform migration edits that depend on that line's undocumented behavior. If the route includes a PARTIAL line, inspect the actual project and block only the affected migration decisions that rely on missing evidence; do not claim the route is fully evidenced. Explain the limitation and the exact missing documentation needed.


## API and behavior inventory expansion — 2026-12-29

Added `transitions/api-and-behavior-migration-4x.md` from the official Spring Boot 4.1 and 4.2 release notes and Spring Framework 7.1 release notes. It records selected exact Boot API deprecations, AMQP starter/module split, Pulsar deprecation, forwarded-header and Tomcat property changes, and behavior changes requiring project tests. Framework 7.1 notes include the removal of `HandlerMappingIntrospector`, RestTemplate deprecation, converter changes, ProblemDetail behavior, multipart limits and other migration-sensitive changes.

This is a curated migration inventory, not a complete API signature database. Boot 4.0 deprecation statuses at Boot 4.1/4.2 are now recorded against versioned Javadocs; the OperationMethod discrepancy remains explicitly flagged. Full patch/CVE review remains open. Sources:
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes


## Route-specific coverage audit

For the scoped Spring Boot 3.5.16 → 4.2.1 route, see `transitions/coverage-audit-3-5-16-to-4-2-1.md`. The audit now reports a measured weighted progress score of **97.9% across 2,740 defined review units**. This is documentation coverage, not migration success probability. The 90–95% target and acceptance conditions are governed by `documentation-coverage.md`.

## Selected route score — refreshed 2026-12-29

The itemized audit for 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1 now reports a weighted progress score of **97.9%** over 2,740 defined review units. Six of seven validation/review units have historical CI evidence; the fixture workflow and source were later removed to keep this repository documentation-only. The independent second technical review remains open. The score is not migration success probability, and the route remains PARTIAL until that review is completed. The vendor matrix is N/A for this generic corpus until an actual application dependency graph is supplied. See transitions/coverage-audit-3-5-16-to-4-2-1.md for category numerators, denominators, formula and remaining work.
