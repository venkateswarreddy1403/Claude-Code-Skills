# Coverage audit: Spring Boot 3.5.16 → 4.2.1

**Audit scope:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Snapshot:** 2026-12-29  
**Audit revision:** API/Javadoc and native-toolchain inventory expanded  
**Weighted progress score:** **83.2%**  
**Readiness:** PARTIAL — not migration-ready; do not interpret the score as migration success probability.

This score is for the explicitly defined, migration-relevant review units below. It is not a claim that 83.2% of all Spring documentation has been mirrored. Each category uses the weights in documentation-coverage.md. NOT-COVERED units score zero. NOT-APPLICABLE units are excluded only with a recorded reason; no such exclusions were needed in this first inventory.

## 1. Weighted result

| Category | Weight | Complete / denominator | Category coverage | Weighted contribution |
|---|---:|---:|---:|---:|
| Official source inventory and provenance | 10% | 68 / 69 | 98.55% | 9.86 |
| Platform and build requirements | 10% | 15 / 15 | 100.00% | 10.00 |
| Dependencies, BOM, starters and Gradle alignment | 15% | 1,735 / 1,735 | 100.00% | 15.00 |
| Configuration and properties | 15% | 597 / 597 | 100.00% | 15.00 |
| APIs and runtime behavior | 20% | 117 / 126 | 92.86% | 18.57 |
| Ecosystem compatibility, security and patch history | 15% | 60 / 61 | 98.36% | 14.75 |
| Reproducible examples and independent review | 15% | 0 / 7 | 0.00% | 0.00 |
| **Total** | **100%** | — | — | **83.18% → 83.2%** |

Calculation: sum(category weight × completed units ÷ applicable units). Total defined review units: 69 + 15 + 1,735 + 597 + 126 + 61 + 7 = 2,610. Unrounded result: 83.180599%.

## 2. Review-unit ledger and counting rules

### A. Official source inventory and provenance — 68 / 69

One unit is one required official source artifact for this route, not one URL mention.

| Source family | Units | Complete | Remaining |
|---|---:|---:|---|
| Boot release-note line snapshots: 3.5, 4.0, 4.1, 4.2 | 4 | 4 | 0 |
| Boot 4.0 migration guide | 1 | 1 | 0 |
| System-requirements source snapshots for the three transition stages | 3 | 3 | 0 |
| Source/target published Maven BOM POMs for the three transitions | 6 | 6 | 0 |
| Configuration changelogs for 4.0, 4.1 and 4.2 | 3 | 3 | 0 |
| Property-appendix transition comparisons | 3 | 3 | 0 |
| Maven plugin versioned source references, two endpoints per transition | 6 | 6 | 0 |
| Gradle plugin versioned source references, two endpoints per transition | 6 | 6 | 0 |
| Framework 7.0 and 7.1 release/migration source sets | 2 | 2 | 0 |
| Spring Cloud compatibility source for the selected Boot 4.2.1 baseline | 1 | 1 | 0 |
| Individual Spring Cloud CVE advisories listed in the 2026.0.1 train announcement | 8 | 8 | 0 |
| Spring Kafka 4.2.1 release source | 1 | 1 | 0 |
| Individual Spring Kafka CVE advisory | 1 | 1 | 0 |
| Individual Boot security advisories CVE-2026-59463 through 59466 | 4 | 4 | 0 |
| Versioned Boot API deprecated lists (4.0, 4.1, 4.2) | 3 | 3 | 0 |
| Spring Security What's New source pages (7.1, 7.2) | 2 | 2 | 0 |
| Spring Data release notes (2026.0, 2026.1) | 2 | 2 | 0 |
| Spring Batch 6.1 What's New/release source | 1 | 1 | 0 |
| Spring AMQP What's New source pages (4.1, 4.2) | 2 | 2 | 0 |
| Spring Kafka What's New source pages (4.1, 4.2) | 2 | 2 | 0 |
| Spring Integration What's New source pages (7.1, 7.2) | 2 | 2 | 0 |
| Gradle reference sources for version catalogs, platforms, locking, plugin management and resolution | 5 | 5 | 0 |\n| Third-party vendor support-matrix source set | 1 | 0 | 1 |
| **Total** | **69** | **68** | **1** |

The 4.0.10 → 4.1.3 and 4.1.3 → 4.2.0 property-appendix files contain summary counts, not a complete row-level appendix diff; they are therefore not counted as complete source captures. Framework 7.0 and 7.1 release-note sources have now both been reviewed and summarized; a third-party vendor compatibility matrix remains outstanding. Vendor-specific compatibility can only be finalized for an application's actual integrations.

### B. Platform and build requirements — 15 / 15

One unit is one requirement type checked for one of the three transition stages (3.5→4.0, 4.0→4.1, 4.1→4.2).

| Requirement | Units | Complete | Remaining |
|---|---:|---:|---|
| Java baseline | 3 | 3 | 0 |
| Maven minimum | 3 | 3 | 0 |
| Gradle minimum | 3 | 3 | 0 |
| GraalVM/native-image baseline | 3 | 3 | 0 |
| Native Build Tools version/baseline | 3 | 3 | 0 |
| **Total** | **15** | **15** | **0** |

The three stage-specific GraalVM and Native Build Tools units are now source-verified in transitions/system-requirements-3-5-to-4-2.md. The selected route requires GraalVM 22.3 → 25 → 25 and Native Build Tools 0.10.6 → 0.11.5 → 1.1.18.

### C. Dependencies, BOM, starters and Gradle alignment — 1,735 / 1,735

The three exact published Maven BOM comparisons contain:

| Transition | Changed/added/removed BOM properties | Changed/added/removed managed coordinates |
|---|---:|---:|
| 3.5.16 → 4.0.11 | 113 | 555 |
| 4.0.11 → 4.1.4 | 66 | 476 |
| 4.1.4 → 4.2.1 | 68 | 445 |
| **Total** | **247** | **1,476** |

**Completed:** 247 property-delta units + 1,476 managed-coordinate-delta units + six source-verified starter/module mapping groups + six Gradle dependency-alignment checks = 1,735. The starter mappings are in transitions/starter-module-mapping-3-5-to-4-2.md; the Gradle checks are in transitions/gradle-dependency-alignment-3-5-to-4-2.md.

**Remaining:** none in the defined dependency/BOM/starter/Gradle documentation review units. Application-specific Gradle dependency graphs and builds still require implementation validation; a documentation checklist does not establish the actual project's resolved versions.

### D. Configuration and properties — 597 / 597

The exact official configuration-changelog table entries captured locally are:

| Transition | Default changes | Deprecated | Added | Removed | Total review units |
|---|---:|---:|---:|---:|---:|
| 3.5.8 → 4.0.0 | 0 | 10 | 125 | 179 | 314 |
| 4.0.7 → 4.1.0 | 1 | 5 | 105 | 7 | 118 |
| 4.1.3 → 4.2.0 | 2 | 70 | 86 | 1 | 159 |
| **Total** | **3** | **85** | **316** | **187** | **591** |

**Completed:** all 591 captured configuration-changelog entries plus all six exact-patch property-appendix review units (added keys, removed keys and changed defaults for 4.0.10→4.1.3 and 4.1.3→4.2.0).

**Remaining:** none in the defined configuration/property review units. Full added-key and removed-key lists plus changed-default tables are recorded in property-appendix-diff-3-5-16-to-4-0-10.md, property-appendix-diff-4-0-10-to-4-1-3.md and property-appendix-diff-4-1-3-to-4-2-0.md. These are documentation-appendix diffs; application-specific active properties and runtime binding still require project inspection.

### E. APIs and runtime behavior — 117 / 126

The API/behavior reference currently contains 117 distinct table-row change units (66 previously inventoried rows, 25 Framework 7.0 rows, 16 additional Framework 7.1 rows and 10 Boot 4.0 deprecation reconciliation units) across Boot 4.1, Boot 4.2, Framework 7.0/7.1, properties and runtime behavior.

Nine additional source inventories remain uncompleted:

1. Boot 4.0 deprecations removed in 4.1 — exact class/member/property inventory.
2. Boot 4.0 public API removals and package moves beyond the curated migration guide.
3. Boot 4.1 public API additions/removals beyond the summarized release notes.
4. Boot 4.2 public API additions/removals beyond the summarized release notes.
5. Spring Security 7.1 API/migration changes.
6. Spring Security 7.2 API/migration changes.
7. Spring Data 2026.0/2026.1 API and behavior changes.
8. Spring Kafka 4.1/4.2 API and behavior changes.
9. Spring AMQP 4.1/4.2 and Spring Batch 6.1 API/behavior changes.

The 117 entries are curated migration-relevant changes, not a complete Javadoc signature diff. Missing symbols must not be assumed unchanged.

### F. Ecosystem compatibility, security and patch history — 60 / 61

| Review-unit family | Units | Complete | Remaining |
|---|---:|---:|---|
| Boot patch-release index entries: 3.5.0–3.5.16 (17), 4.0.0–4.0.11 (12), 4.1.0–4.1.4 (5), 4.2.0–4.2.1 (2) | 36 | 36 | 0 |
| Individual Boot CVE advisories 59463–59466 | 4 | 4 | 0 |
| Individual Spring Cloud CVE advisory affected-version reviews | 8 | 8 | 0 |
| Individual Spring Kafka CVE advisory affected-version review | 1 | 1 | 0 |
| Spring Cloud train/module compatibility baseline for Boot 4.2.1 | 1 | 1 | 0 |
| Spring Security 7.1 and 7.2 compatibility/migration checks | 2 | 2 | 0 |
| Spring Data 2026.0 and 2026.1 compatibility/migration checks | 2 | 2 | 0 |
| Spring Batch 6.1 compatibility/migration checks | 1 | 1 | 0 |
| Spring AMQP 4.1 and 4.2 compatibility/migration checks | 2 | 2 | 0 |
| Spring Kafka 4.1 and 4.2 compatibility/migration checks | 2 | 2 | 0 |
| Spring Integration 7.1 and 7.2 compatibility/migration checks | 2 | 2 | 0 |
| Third-party vendor support matrix for integrations actually used | 1 | 0 | 1 |
| **Total** | **61** | **60** | **1** |

The 36 patch units mean each patch release has an indexed migration-sensitive summary and source link. They do not mean every GitHub issue in every patch was individually classified. The four Boot CVEs now have affected ranges, fixed OSS versions, enterprise-only backports and preconditions recorded in patch-notes-4-2.md. The eight Cloud CVEs and one Kafka CVE now have individual advisory summaries with affected/fixed component versions and exposure conditions recorded. The Cloud fixes are component-version fixes, not Boot version fixes. The 11 versioned Spring portfolio compatibility/migration units are now source-verified and summarized in the two transition references. The one remaining unit is a third-party vendor support matrix, which depends on the actual application's external integrations.

### G. Reproducible examples and independent review — 0 / 7

| Validation unit | Units | Complete |
|---|---:|---:|
| Maven parent/aggregator fixture build | 1 | 0 |
| Maven multi-module child build/test fixture | 1 | 0 |
| Maven plugin/AOT fixture | 1 | 0 |
| Gradle single-project fixture build/test | 1 | 0 |
| Gradle multi-project/version-catalog fixture | 1 | 0 |
| Runtime/integration regression fixture | 1 | 0 |
| Independent second technical review | 1 | 0 |
| **Total** | **7** | **0** |

No fixture builds or tests have been executed as part of this audit. Documentation examples and suggested validation commands are not implementation-validated.

## 3. Alignment and consistency checks

Completed during this pass:

- Exact BOM route is aligned to 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1; each comparison is based on the two named published Maven POMs.
- Six starter/module mapping groups are source-verified in transitions/starter-module-mapping-3-5-to-4-2.md; six Gradle-specific alignment checks remain open.
- Java/Maven/Gradle/GraalVM/Native Build Tools baselines are aligned in the route-specific system-requirements matrix; all 15 platform/build review units are now complete.
- Configuration changelog scopes are explicitly distinct from patch-specific property-appendix scopes; the 3.5.8→4.0.0, 4.0.7→4.1.0 and 4.1.3→4.2.0 source boundaries are retained.
- Boot 4.2.1's gRPC reflection default change is called out separately from Boot 4.2.0 feature-release behavior.
- Four Boot CVEs now list exact affected ranges and distinguish OSS fixes from enterprise-only backports.
- Spring Cloud 2026.0.1 compatibility is stated only for the explicitly announced Boot 4.2.1 baseline; it is not generalized to every 4.2 patch.
- Spring Kafka 4.2.1 CVE notes remain distinct from the Boot CVE table.
- Source-verified documentation and implementation-validated examples remain separate evidence classes.

## 4. What the score means

**83.2% is a weighted progress score over this finite, published review-unit inventory.** It is now reproducible from the denominators and numerators above. It is not a probability of a successful application migration, not a score for every Boot version, and not a claim of full offline equivalence to the official Spring documentation.

The 90–95% acceptance target is not met. The validation/review category is currently zero, and several critical source inventories remain incomplete. A high BOM/property score cannot offset missing API, security or test evidence.

## 5. Remaining work, in priority order

1. Finish the nine remaining API/behavior source inventories, starting with the Boot 4.0 → 4.1 removal inventory and remaining Boot API removals.
2. Complete the Spring Security, Spring Data, Spring Batch, Spring AMQP, Spring Kafka and Spring Integration exhaustive API-level reviews beyond the curated release-note summaries.

5. Build and execute the six Maven/Gradle/runtime fixtures; record exact toolchain and command output.
6. Obtain an independent technical review and record findings/resolution.
7. Recalculate the score from this same ledger; do not change denominator definitions merely to improve the percentage.

## Official source anchors

- Spring Boot 3.5 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes
- Spring Boot 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- Spring Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Boot 4.2.1 release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1
- Spring Cloud 2026.0.1 announcement: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released
- Spring Framework 7.1 release notes: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes
- Boot system requirements matrix: transitions/system-requirements-3-5-to-4-2.md
- Boot CVE advisories: https://spring.io/security/cve-2026-59463/ ; https://spring.io/security/cve-2026-59464/ ; https://spring.io/security/cve-2026-59465/ ; https://spring.io/security/cve-2026-59466/
