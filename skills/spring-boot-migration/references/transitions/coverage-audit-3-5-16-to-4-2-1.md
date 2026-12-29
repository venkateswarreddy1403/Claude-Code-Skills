# Coverage audit: Spring Boot 3.5.16 → 4.2.1

**Audit scope:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Snapshot:** 2026-12-29  
**Coverage score:** **NOT YET MEASURED**  
**Readiness:** PARTIAL — do not use this audit as a migration-readiness approval.

This audit is deliberately limited to the documented patch route. It does not claim coverage for every 2.x or early 3.x migration route. A project on another source/target patch must regenerate exact BOM, property appendix, plugin and patch comparisons for its own versions.

## Evidence currently present

| Area | Local evidence | Current assessment | Remaining work |
|---|---|---|---|
| Release notes and upgrade path | 3.5→4.0 detailed inventory; 4.0, 4.1 and 4.2 release notes; transition guides | PARTIAL | Compare every migration-relevant official section and record section-level checklist counts. |
| Platform requirements | Compatibility matrix and versioned requirements references | PARTIAL | Reconcile exact patch requirements and toolchain boundaries for each stage, including Kotlin/Groovy/native toolchain. |
| Maven BOM | Exact 3.5.16→4.0.11, 4.0.11→4.1.4 and 4.1.4→4.2.1 BOM comparisons | SOURCE-VERIFIED for listed coordinates | Audit every coordinate/property and classify managed additions, removals, upgrades/downgrades and unmanaged overrides. |
| Gradle dependency alignment | Gradle build/plugin notes and migration workflow | PARTIAL | Validate plugin DSL, version catalogs, convention plugins, dependency-management behavior and representative builds. |
| Maven plugin behavior | Versioned plugin comparisons for each transition | PARTIAL | Enumerate all goal parameters/default changes and validate representative parent/child builds. |
| Gradle plugin behavior | Versioned plugin comparisons for each transition | PARTIAL | Enumerate all task properties/default changes and validate representative builds. |
| Configuration changelog | Official transition property tables for 3.5→4.0, 4.0→4.1 and 4.1→4.2 | SOURCE-VERIFIED for captured changelog scopes | Reconcile patch-specific property changes and exact old/new type/default/value/environment mapping. |
| Application properties appendix | Exact documented appendix diffs for selected patches | SOURCE-VERIFIED for compared appendix snapshots | Compare exact source/target patch appendices and document JAR-contributed properties caveat. |
| API and behavior changes | Curated Boot 4.1/4.2 and Framework 7.1 inventory | PARTIAL | Enumerate Boot 4.0 deprecations removed later; exact class/member signatures; add Framework 7.0 coverage and used-project API changes. |
| Spring portfolio compatibility | Curated exact BOM alignment and selected migration notes | PARTIAL | Full migration-sensitive changes for Security, Data, Batch, AMQP, Kafka, Integration, GraphQL, LDAP, Session, WS and gRPC. |
| Spring Cloud | Official 2026.0.1 announcement explicitly based on Boot 4.2.1 | SOURCE-VERIFIED for 4.2.1 baseline | Verify each Cloud module used, release notes and CVEs; do not extrapolate to other Boot patch versions. |
| Third-party integrations | Selected curated notes | NOT-YET-VERIFIED | Identify common integrations and capture vendor support matrices for the project's actual libraries (database drivers, caches, search, messaging, cloud SDKs, security providers, build plugins). |
| Patch notes and regressions | 3.5.x, 4.0.x, 4.1.x and 4.2.1 patch indexes/summaries | PARTIAL | Review every patch release issue list and classify migration/security/runtime relevance; current 4.2.1 summary is expanded but not a full CVE database. |
| Security advisories | Selected Boot 4.2.1, Cloud 2026.0.1 and Kafka 4.2.1 CVEs | PARTIAL | Review all relevant advisories across every patch in the route and record affected ranges, severity, preconditions and fixes. |
| Reproducible examples | Migration commands and before/after guidance | NOT IMPLEMENTATION-VALIDATED | Create minimal Maven and Gradle fixtures; execute builds/tests on stated JDK and exact versions. |
| Independent technical review | Not yet recorded | NOT-YET-VERIFIED | Second reviewer checks sources, version alignment, migration actions and test evidence. |

## Scoring procedure

Use the weighted categories in `documentation-coverage.md`. Before calculating any percentage:

1. Enumerate each required official source and its migration-relevant sections for all three transitions.
2. Enumerate individual dependency/BOM changes, property changes, API/behavior changes, build-plugin changes, patch/security advisories and examples.
3. Mark each unit SOURCE-VERIFIED, IMPLEMENTATION-VALIDATED, NOT-APPLICABLE (with reason), or NOT-COVERED.
4. Count the denominator and completed units by category.
5. Apply the category weights and publish the calculation, not a rounded estimate without counts.
6. Have a second reviewer verify the inventory and score.

Do not use the number of files, lines, links or table rows as a substitute for the required source/topic inventory. The percentage measures documentation coverage only, not the probability of a successful real-world application migration.

## Blocking gaps before 90–95% can be claimed

- Complete exact API/member deprecation and removal inventories for Boot 4.0→4.1→4.2.
- Complete the patch-by-patch issue and security advisory review across the route.
- Complete used Spring portfolio and third-party compatibility evidence.
- Finish exact Maven and Gradle plugin/task API/default comparisons.
- Execute representative Maven and Gradle fixtures and record actual output.
- Complete an independent technical review.
- Calculate the weighted score from an enumerated denominator.

## Official source anchors

- Spring Boot 3.5 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes
- Spring Boot 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- Spring Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Boot 4.2.1 release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1
- Spring Cloud 2026.0.1 announcement: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released
- Spring Framework 7.1 release notes: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes
