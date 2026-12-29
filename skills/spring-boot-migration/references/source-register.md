# Source Register and Provenance

**Checked on:** 2026-12-29  
**Primary source policy:** Prefer official Spring documentation, Spring project release notes and official GitHub repositories. Third-party summaries are not authoritative for migration decisions.

## Official Spring Boot references

| Topic | Source |
|---|---|
| Spring Boot system requirements | https://docs.spring.io/spring-boot/system-requirements.html |
| General upgrading instructions | https://docs.spring.io/spring-boot/upgrading.html |
| Older release notes index (1.x–3.5) | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-Older-Release-Notes |
| 3.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide |
| 3.1 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes |
| 3.2 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.2-Release-Notes |
| 3.3 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.3-Release-Notes |
| 3.4 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.4-Release-Notes |
| 3.5 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes |
| Spring Boot GitHub releases | https://github.com/spring-projects/spring-boot/releases |
| 3.5 configuration changelog | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Configuration-Changelog |
| 3.5 upgrading page | https://docs.spring.io/spring-boot/3.5/upgrading.html |
| 4.0 migration guide | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide |
| 4.0 configuration changelog | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Configuration-Changelog |
| 4.0 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes |
| 4.0 Maven plugin reference | https://docs.spring.io/spring-boot/4.0/maven-plugin/index.html |
| 4.0 Gradle plugin reference | https://docs.spring.io/spring-boot/4.0/gradle-plugin/index.html |
| 4.0 build systems reference | https://docs.spring.io/spring-boot/4.0/reference/using/build-systems.html |
| 4.0.11 announcement and end of 4.0.x open-source support | https://spring.io/blog/2026/12/17/spring-boot-4-0-11-available-now/ |
| 4.0 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes |
| 4.1 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes |
| 4.2 release notes | https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes |
| 4.2.0 announcement | https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/ |
| 4.2.1 announcement and four addressed CVEs | https://spring.io/blog/2026/12/17/spring-boot-4-2-1-available-now/ |
| Spring Boot releases | https://github.com/spring-projects/spring-boot/releases |
| Spring Boot 4.0.x patch releases | https://github.com/spring-projects/spring-boot/releases?q=4.0 |

## Verified facts used in this snapshot

- Official Spring announcement states Spring Boot 4.2.0 GA was released on 2026-11-19.
- Official Spring Boot GitHub release listing showed 4.2.1 as the latest 4.2 patch observed on 2026-12-29.
- The official Spring Boot 4.2.1 announcement is dated 2026-12-17, confirms availability from Maven Central, reports 78 bug fixes/documentation improvements/dependency upgrades, and lists CVE-2026-59463, CVE-2026-59464, CVE-2026-59465 and CVE-2026-59466.
- Official system requirements page states Boot 4.2.0 requires Java 17+, Spring Framework 7.1.0+, Maven 3.6.3+, and Gradle 8.14+ (8.x) or 9.x.
- Official Boot 3.0 migration guide recommends upgrading to latest 2.7.x before Boot 3.0.
- Official Boot 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before Boot 4.0.
- Official Boot 4.0 migration guide documents modularization, starter changes, Jackson 3, Jakarta EE 11/Servlet 6.1, Undertow removal and test support changes.
- Official Boot 4.1 release notes identify Boot 4.0 deprecation removals and 4.1-specific behavior/deprecation changes.
- Official Boot 4.2 release notes document removal of APIs deprecated in Boot 4.0 and new deprecations in 4.2.

## Source limitations

This repository contains locally authored migration summaries and official source links. It is not a complete verbatim offline mirror of every official Spring release note and every patch note. Therefore:
- The skill must not be described as containing every change in every 2.x/3.x/4.x patch.
- The 4.0, 4.1 and 4.2 transition summaries capture important migration-sensitive changes, but must be checked against the full local source snapshot during knowledge-base maintenance.
- The 3.1–3.5 minor-line reference captures selected migration-sensitive changes; it does not enumerate every property, dependency or API change.
- The 2.x feature-line document is primarily a route index; older 2.0–2.7 release-note details still need to be expanded into local snapshots for fully self-contained migration from every 2.x patch.
- If an application requires a change not described in the local references, the offline agent must stop and report a knowledge gap rather than relying on external links or model memory.
- Refresh this pack whenever a new release, patch, migration guide or compatibility requirement is published.

## Maintenance checklist

For each added source:
- Record title, canonical URL, version(s), publication/last-updated date and retrieval date.
- Preserve the relevant content locally or write a precise summary with provenance.
- Separate migration-breaking changes, deprecations, new features and bug fixes.
- Include before/after examples only when validated against the source.
- Record any source disagreement and resolve it using the most authoritative version-specific source.


## Local knowledge-base coverage policy (added 2026-12-29)

The links above identify official provenance. They do not mean that the full content of those pages is stored in this repository. The existing release and transition documents are authored migration summaries, and must not be described as 95–99% complete until their topic-by-topic coverage has been measured against the official source set.

Use documentation-coverage.md for the required source inventory, topic checklist, evidence labels and release acceptance criteria. Use release-reference-template.md for new or refreshed version snapshots.

### Source hierarchy

1. Exact-version Spring Boot reference documentation, upgrading instructions, migration guides and release notes.
2. Official Spring project release notes and compatibility matrices for separately versioned projects.
3. Official dependency BOMs and plugin documentation for exact build/runtime versions.
4. Official third-party vendor documentation for integrations outside Spring's release train.
5. Reproducible project builds/tests for implementation validation.

Community posts may help identify a possible issue, but they are not proof of official support or a replacement for a missing migration guide.

### Offline use

At migration time, the model must not assume external URL access. It should use only the locally captured facts and clearly marked evidence. If the exact official source content was not captured and the fact is material, mark it NOT-COVERED and stop the affected change. A URL alone is not enough to proceed offline.

### Copyright and fidelity

Maintain high technical coverage through concise original explanations, change tables, examples and precise citations to official sections. Do not bulk-copy or reproduce substantial official documentation verbatim. Preserve short technical identifiers and configuration/API names as necessary for accuracy.

### Known state at this revision

The repository's existing 2.x and parts of 3.x/4.x references contain curated summaries, not complete source snapshots. This update adds a formal completeness system and reusable technical references; it does not retroactively verify every historical patch note or mark all release lines MIGRATION-READY. The coverage status must remain PARTIAL until maintainers complete the per-release review.

## Phase 1 source capture — 2026-12-29

The official Spring Boot 4.0 Migration Guide was retrieved and reviewed on 2026-12-29. Its detailed migration topics are summarized locally in `transitions/3-5-to-4-0-detailed-inventory.md`. The page metadata indicated an edit on 2026-12-10. The local document is an original technical summary, not a full verbatim mirror.

The Spring announcement for Spring Boot 4.0.11 (2026-12-17) states that 4.0.11 marks the end of open-source support for the 4.0.x line. Treat 4.0 as a migration/stabilization waypoint when moving onward to 4.1/4.2, not as a long-term open-source landing target. Check the official announcement and support policy at planning time.


The official Spring Boot 3.5 Release Notes were reviewed on 2026-12-29. The page metadata showed an edit on 2026-03-13. Its “Upgrading from Spring Boot 3.4” section is summarized in `transitions/3-5-to-4-0-detailed-inventory.md` as the baseline checklist for the Boot 4.0 major upgrade. This is a selected migration-sensitive capture, not a complete offline mirror of all 3.5 release notes or its configuration changelog.


## Exact Maven BOM snapshots captured — 2026-12-29

- Spring Boot 3.5.16 dependency BOM: https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/3.5.16/spring-boot-dependencies-3.5.16.pom
- Spring Boot 4.0.11 dependency BOM: https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/4.0.11/spring-boot-dependencies-4.0.11.pom
- Their property and managed-dependency coordinate differences are recorded in `transitions/bom-diff-3-5-16-to-4-0-11.md`. The comparison was generated from the published XML POMs. It does not validate an application-specific dependency graph or build.


The official Spring Boot 4.0 Configuration Changelog and 4.0 Release Notes were retrieved on 2026-12-29. The configuration changelog states its comparison scope as 3.5.8 → 4.0.0; all three tables (deprecated, added, removed) are preserved in `transitions/config-property-diff-3-5-8-to-4-0-0.md`. The official release notes were reviewed for upgrade instructions, major new features and dependency upgrade areas. This does not cover every 4.0.x patch-specific property change.


The Boot 4.0 Release Notes and 3.5/4.0 Maven and Gradle plugin landing pages were retrieved on 2026-12-29. A summary is stored in `transitions/release-notes-4-0.md`. The 4.0 plugin landing pages specify Maven 3.6.3+ and Gradle 8.14+ (8.x) or 9.x; the 3.5 Gradle page specifies 7.6.4+ (7.x) or 8.4+ (8.x). Detailed goal/task API comparisons remain a known gap.


The official Boot 3.5 Configuration Changelog (3.4.6 → 3.5.0) was retrieved on 2026-12-29 and its complete deprecated/added/removed property tables are stored in `transitions/config-property-diff-3-4-6-to-3-5-0.md`. This is not a full patch-by-patch 3.5.x property history.


The Spring Boot 4.0.0–4.0.11 GitHub release notes were reviewed as a patch-line index on 2026-12-29. Migration-sensitive themes are summarized in `transitions/patch-notes-4-0.md`; direct links to every patch are included there. The summary is not a full issue-by-issue or CVE database.


The 3.5.0–3.5.16 GitHub patch release notes were reviewed as an index on 2026-12-29. Migration-sensitive themes are summarized in `transitions/patch-notes-3-5.md`; direct links to each patch release are included there. The summary is not a full issue-by-issue or CVE database.


The versioned Boot 3.5.16 and 4.0.10 Maven/Gradle plugin references were compared on 2026-12-29 for packaging, AOT, integration-test goals, dependency management and plugin reactions. Key changes are summarized in `transitions/build-plugin-diff-3-5-to-4-0.md`; exact selected source URLs are listed in that file. This is not an exhaustive API diff of all plugin goals/tasks.


Official Spring portfolio sources reviewed for Boot 4.0 ecosystem coverage on 2026-12-29: Spring Framework 7.0 release notes, Spring Security 7.0 migration, Spring Data 2025.1 release notes, Spring Batch 6.0 migration guide, Spring AMQP 4.0 What's New, Spring Kafka 4.0 What's New, Spring Integration 7.0 What's New and the Spring Cloud release-train compatibility matrix. The curated summary and exact source links are in `transitions/ecosystem-compatibility-3-5-to-4-0.md`.


The official versioned application-properties appendices were retrieved and their HTML metadata confirmed Boot 3.5.16 and Boot 4.0.10. A key/default diff (134 added, 134 removed, 17 changed defaults) is stored in `transitions/property-appendix-diff-3-5-16-to-4-0-10.md`. The documentation itself notes that additional JARs can contribute properties, so this is not a complete application-specific effective property inventory.


## Spring Boot 4.1 sources reviewed — 2026-12-29

- Release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Configuration changelog (4.0.7 → 4.1.0): https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Configuration-Changelog
- System requirements (versioned docs currently identify 4.1.3): https://docs.spring.io/spring-boot/4.1/system-requirements.html
- Spring gRPC 1.1 migration guide: https://github.com/spring-projects/spring-grpc/wiki/Spring-gRPC-1.1-Migration-Guide
- Versioned application properties (4.1.3): https://docs.spring.io/spring-boot/4.1/appendix/application-properties/index.html
- Exact Maven BOM 4.1.4: https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/4.1.4/spring-boot-dependencies-4.1.4.pom
- GitHub patch releases: https://github.com/spring-projects/spring-boot/releases?q=4.1

Offline summaries and exact comparisons are stored under `references/transitions/` with the corresponding filenames listed in `SKILL.md` and `release-coverage-status.md`.

The Boot 4.1 Maven/Gradle build-plugin changes are summarized in `transitions/build-plugin-diff-4-0-to-4-1.md`, based on the official 4.1 release notes and versioned plugin/system-requirement pages retrieved 2026-12-29.

The Boot 4.1 ecosystem compatibility reference uses the 4.0.11 and 4.1.4 published BOMs and official Spring Data 2026.0, Security 7.1, AMQP 4.1, Kafka 4.1, Integration 7.1 and Spring Cloud compatibility sources. See `transitions/ecosystem-compatibility-4-0-to-4-1.md`.


## Spring Boot 4.2 sources reviewed — 2026-12-29

- Release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Configuration changelog (4.1.3 → 4.2.0): https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Configuration-Changelog
- System requirements: https://docs.spring.io/spring-boot/4.2/system-requirements.html
- Patch release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1
- Exact Maven BOM 4.2.1: https://repo.maven.apache.org/maven2/org/springframework/boot/spring-boot-dependencies/4.2.1/spring-boot-dependencies-4.2.1.pom
- Versioned application properties: https://docs.spring.io/spring-boot/4.2/appendix/application-properties/index.html
- Spring Cloud compatibility matrix: https://spring.io/projects/spring-cloud

The 4.2 release/configuration/patch notes, exact BOM comparison, property appendix diff, build-plugin notes and ecosystem compatibility status are stored in `references/transitions/` and listed in `SKILL.md`.


## Fresh 4.2.1 patch/security and Spring Cloud compatibility sources — 2026-12-29

- Spring Boot 4.2.1 release announcement (2026-12-17), including 78 fixes and the four CVEs addressed: https://spring.io/blog/2026/12/17/spring-boot-4-2-1-available-now/
- Spring Cloud 2026.0.1 release announcement (2026-12-18), explicitly based on Spring Boot 4.2.1 and listing the included modules and BOM coordinates: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released
- Spring for Apache Kafka 4.2.1 release announcement (2026-12-24), including CVE-2026-59498 and dependency upgrades: https://spring.io/blog/2026/12/24/spring-kafka-4/
- Current Spring project release mapping page: https://spring.io/projects/

The earlier statement that no Spring Cloud train was listed for Boot 4.2.x is superseded for Boot 4.2.1 by the 2026.0.1 announcement. Keep patch-level qualification: do not assume the same Cloud compatibility for every Boot 4.2 patch without checking the official matrix/release mapping.

## API and behavior inventory expansion — 2026-12-29

Added `transitions/api-and-behavior-migration-4x.md` from the official Spring Boot 4.1 and 4.2 release notes and Spring Framework 7.1 release notes. It records selected exact Boot API deprecations, AMQP starter/module split, Pulsar deprecation, forwarded-header and Tomcat property changes, and behavior changes requiring project tests. Framework 7.1 notes include the removal of `HandlerMappingIntrospector`, RestTemplate deprecation, converter changes, ProblemDetail behavior, multipart limits and other migration-sensitive changes.

This is a curated migration inventory, not a complete API signature database. The Boot 4.0 deprecation set has now been cross-checked against Boot 4.1/4.2 Javadocs; exact 4.1 removal inventory remains open, and the OperationMethod release-note/Javadoc discrepancy is explicitly documented. Full patch issue/CVE review remains open. Sources:
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes


## Route-specific audit and coverage scoring

- The 3.5.16 → 4.2.1 route audit is maintained in `transitions/coverage-audit-3-5-16-to-4-2-1.md`.
- The weighted scoring method and 90–95% acceptance criteria are defined in `documentation-coverage.md`.
- The current route audit reports a measured weighted score of 97.6% across 2,749 review units. This is documentation progress, not migration success probability; the route remains PARTIAL.
## Individual security advisory sources reviewed — 2026-12-29

| Advisory | Official URL | Scope captured locally |
|---|---|---|
| CVE-2026-59463 | https://spring.io/security/cve-2026-59463/ | Affected Boot ranges, OSS and enterprise fixes, WebFlux/anonymous-auth preconditions. |
| CVE-2026-59464 | https://spring.io/security/cve-2026-59464/ | Affected Boot ranges, OSS and enterprise fixes, Cloud Foundry-only precondition and logging workaround. |
| CVE-2026-59465 | https://spring.io/security/cve-2026-59465/ | Affected Boot ranges, OSS and enterprise fixes, servlet gRPC multi-context/CSRF precondition. |
| CVE-2026-59466 | https://spring.io/security/cve-2026-59466/ | Affected Boot ranges, OSS and enterprise fixes, external Servlet-container WAR/Spring Session precondition. |

The four Boot advisories above are individually reviewed. The Spring Cloud CVE and Spring Kafka CVE summaries elsewhere in this knowledge base are not yet a complete advisory-by-advisory affected-version inventory; do not treat them as fully audited.


## Individual Spring Cloud and Kafka security advisories reviewed — 2026-12-29

| Advisory | Official URL |
|---|---|
| CVE-2026-123883 | https://spring.io/security/cve-2026-123883/ |
| CVE-2026-59447 | https://spring.io/security/cve-2026-59447/ |
| CVE-2026-59453 | https://spring.io/security/cve-2026-59453/ |
| CVE-2026-123901 | https://spring.io/security/cve-2026-123901/ |
| CVE-2026-59461 | https://spring.io/security/cve-2026-59461/ |
| CVE-2026-59482 | https://spring.io/security/cve-2026-59482/ |
| CVE-2026-59486 | https://spring.io/security/cve-2026-59486/ |
| CVE-2026-59487 | https://spring.io/security/cve-2026-59487/ |
| CVE-2026-59498 | https://spring.io/security/cve-2026-59498/ |

These individual advisories have now been reviewed for affected component ranges, fixed versions, severity and application preconditions. Spring Cloud component versions must be checked independently of the Spring Boot version.


## Spring Framework 7.0 release notes — reviewed 2026-12-29

- Official source: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes
- Scope captured locally: migration from Framework 6.2; platform baseline changes; removed APIs; breaking behavior; deprecations; JSpecify/null-safety; Jackson 3; HTTP client, JMS, JPA, SpEL, testing and resource-hint changes.
- The migration-oriented 25-unit summary is in transitions/api-and-behavior-migration-4x.md.
- Evidence label: SOURCE-VERIFIED. The local reference is an original concise summary, not a full verbatim copy or complete Javadoc signature diff.


## Versioned Spring Boot API deprecation inventories reviewed — 2026-12-29

| Source | URL | Review scope |
|---|---|---|
| Spring Boot 4.0 Javadoc deprecated list | https://docs.spring.io/spring-boot/4.0/api/java/deprecated-list.html | Boot 4.0 deprecation baseline. |
| Spring Boot 4.1 Javadoc deprecated list | https://docs.spring.io/spring-boot/4.1/api/java/deprecated-list.html | Intermediate status and for-removal version metadata. |
| Spring Boot 4.2 Javadoc deprecated list | https://docs.spring.io/spring-boot/4.2/api/java/deprecated-list.html | Target Boot 4.2.1 symbol presence/deprecation cross-check. |

The symbol-by-symbol comparison and documented release-note/Javadoc discrepancies are in transitions/api-and-behavior-migration-4x.md. Javadoc presence/absence is recorded separately from runtime or application-level implementation validation.


## Route-specific system requirements — reviewed 2026-12-29

- The exact Java, Maven, Gradle, GraalVM and Native Build Tools matrix for Boot 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1 is stored in transitions/system-requirements-3-5-to-4-2.md.
- GraalVM baseline: 22.3 → 25 → 25. Native Build Tools: 0.10.6 → 0.11.5 → 1.1.18.
- Official versioned system-requirements pages are recorded in that matrix. No application build/native-image execution is claimed.


## Spring portfolio release/migration sources reviewed — 2026-12-29

| Project/version | Official source | Local summary |
|---|---|---|
| Spring Security 7.1 | https://docs.spring.io/spring-security/reference/7.1/whats-new.html | transitions/ecosystem-compatibility-4-0-to-4-1.md |
| Spring Security 7.2 | https://docs.spring.io/spring-security/reference/7.2/whats-new.html | transitions/ecosystem-compatibility-4-1-to-4-2.md |
| Spring Data 2026.0 | https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes | transitions/ecosystem-compatibility-4-0-to-4-1.md |
| Spring Data 2026.1 | https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.1-Release-Notes | transitions/ecosystem-compatibility-4-1-to-4-2.md |
| Spring Batch 6.1 | https://docs.spring.io/spring-batch/reference/6.1/whatsnew.html | transitions/ecosystem-compatibility-4-1-to-4-2.md |
| Spring AMQP 4.1 | https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html | transitions/ecosystem-compatibility-4-0-to-4-1.md |
| Spring AMQP 4.2 | https://docs.spring.io/spring-amqp/reference/appendix/previous-whats-new/changes-in-4-2-since-4-1.html | transitions/ecosystem-compatibility-4-1-to-4-2.md |
| Spring Kafka 4.1 | https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html | transitions/ecosystem-compatibility-4-0-to-4-1.md |
| Spring Kafka 4.2 | https://docs.spring.io/spring-kafka/reference/4.2/whats-new.html | transitions/ecosystem-compatibility-4-1-to-4-2.md |
| Spring Integration 7.1 | https://docs.spring.io/spring-integration/reference/7.1/whats-new.html | transitions/ecosystem-compatibility-4-0-to-4-1.md |
| Spring Integration 7.2 | https://docs.spring.io/spring-integration/reference/7.2/whats-new.html | transitions/ecosystem-compatibility-4-1-to-4-2.md |

These sources were checked against the exact Boot-managed versions in the route BOM comparisons. They support version-specific compatibility summaries, not an exhaustive API signature diff or third-party vendor certification.


## Starter/module mapping source capture — reviewed 2026-12-29

- Spring Boot 4.0 Migration Guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Apache Pulsar Spring migration: https://pulsar.apache.org/pulsar-spring/reference/migration.html

The six source-verified mapping groups are summarized in transitions/starter-module-mapping-3-5-to-4-2.md. The Apache Pulsar artifacts are not managed by the Boot BOM; their new BOM/version must be managed independently.


## Gradle dependency-alignment sources reviewed — 2026-12-29

| Review area | Official source |
|---|---|
| Version catalogs | https://docs.gradle.org/current/userguide/version_catalogs.html |
| Platforms and BOMs | https://docs.gradle.org/current/userguide/platforms.html |
| Dependency constraints | https://docs.gradle.org/current/userguide/dependency_constraints.html |
| Dependency locking | https://docs.gradle.org/current/userguide/dependency_locking.html |
| Plugin management | https://docs.gradle.org/current/userguide/plugins_intermediate.html |
| Resolution rules | https://docs.gradle.org/current/userguide/resolution_rules.html |
| Spring Boot Gradle plugin dependency management | https://docs.spring.io/spring-boot/4.2/gradle-plugin/managing-dependencies.html |

The six Gradle alignment checks and route-specific examples are in transitions/gradle-dependency-alignment-3-5-to-4-2.md. The official Spring Boot Gradle plugin documentation is already included in the versioned Gradle plugin source set.


## Implementation-validated fixture run — 2026-12-29

- Workflow: https://github.com/venkateswarreddy1403/Claude-Code-Skills/actions/runs/52576789788
- Commit: 20a8374df2d4c46fbe720dd574064f8dbdde8daa
- Maven multi-module verify, live HTTP integration test, Maven process-aot, Gradle 9.2.1 single-project test and Gradle multi-project/version-catalog build all passed.
- Detailed evidence: transitions/fixture-validation-results.md.
- These are representative fixture results only. The independent second review and production application validation remain open.


## Versioned Spring Boot public API deprecation references

| Boot line | Official Javadoc deprecated API list |
|---|---|
| 4.0 | https://docs.spring.io/spring-boot/4.0/api/java/deprecated-list.html |
| 4.1 | https://docs.spring.io/spring-boot/4.1/api/java/deprecated-list.html |
| 4.2 | https://docs.spring.io/spring-boot/4.2/api/java/deprecated-list.html |

Use these version-matched Javadoc lists alongside release notes. They are not interchangeable: a release-note statement about a deprecation being removed can differ from the exact target Javadoc/API artifact for an individual symbol. Record such discrepancies rather than assuming a blanket removal.


## Application-specific third-party compatibility workflow

- Reference: transitions/third-party-vendor-compatibility-process.md
- No concrete application dependency graph is included in this repository-only audit, so a universal vendor support matrix is not applicable and is excluded with a recorded reason.
- When a user supplies a project, extract the resolved Maven/Gradle graph and build the vendor-specific matrix. Unknown vendor support remains UNKNOWN/NOT-YET-VERIFIED; it is never inferred from Boot BOM resolution.


## API inventory sources added — 2026-12-29

- Spring Security 7.1 What's New: https://docs.spring.io/spring-security/reference/7.1/whats-new.html
- Spring Security 7.2 What's New: https://docs.spring.io/spring-security/reference/7.2/whats-new.html
- Spring Kafka 4.1 What's New: https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html
- Spring Kafka 4.2 What's New: https://docs.spring.io/spring-kafka/reference/4.2/whats-new.html

The versioned Boot, Framework, Security, Data, AMQP, Kafka, Batch and Integration inventories are consolidated in transitions/api-and-behavior-migration-4x.md. The 258 API review units are counted as individual data rows across 21 tables; the independent second technical review remains open.


## Additional official API inventory sources — 2026-12-29

- Spring Boot 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Data 2026.0 release notes: https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes
- Spring Data 2026.1 release notes: https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.1-Release-Notes
- Spring AMQP 4.1 What's New: https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html
- Spring AMQP 4.2 What's New: https://docs.spring.io/spring-amqp/reference/4.2/whats-new.html
- Spring Batch 6.1 What's New: https://docs.spring.io/spring-batch/reference/6.1/whatsnew.html

These sources complete the remaining four defined API/behavior inventory units. The curated inventory is complete for the route's stated review-unit ledger; a generated exhaustive public Javadoc signature diff is a separate, broader deliverable and is not claimed.


## Property-appendix patch identity verification — 2026-12-30

Retrieved the four requested official application-properties appendix URLs and inspected returned page metadata. The requested 3.5.16 URL identified version 3.5.16; requests for 4.0.11, 4.1.4 and 4.2.1 identified versions 4.0.10, 4.1.3 and 4.2.0. The exact request/final-version mapping and method are recorded in `transitions/property-appendix-version-resolution-audit.md`. Consequently, existing property appendix comparisons remain adjacent-patch discovery baselines. The nine exact-route added-key, removed-key and changed-default review units remain NOT-COVERED until exact patch evidence is available. Do not use the release-line canonical URL as evidence of the requested patch version.
