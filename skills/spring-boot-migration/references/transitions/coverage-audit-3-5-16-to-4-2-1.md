# Coverage audit: Spring Boot 3.5.16 → 4.2.1

**Audit scope:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Snapshot:** 2026-12-29  
**Audit revision:** Itemized review-unit baseline, post-PR-7 main updates  
**Weighted progress score:** **75.9%**  
**Readiness:** PARTIAL — not migration-ready; do not interpret the score as migration success probability.

This score is for the explicitly defined, migration-relevant review units below. It is not a claim that 76.0% of all Spring documentation has been mirrored. Each category uses the weights in documentation-coverage.md. NOT-COVERED units score zero. NOT-APPLICABLE units are excluded only with a recorded reason; no such exclusions were needed in this first inventory.

## 1. Weighted result

| Category | Weight | Complete / denominator | Category coverage | Weighted contribution |
|---|---:|---:|---:|---:|
| Official source inventory and provenance | 10% | 46 / 50 | 92.00% | 9.20 |
| Platform and build requirements | 10% | 12 / 15 | 80.00% | 8.00 |
| Dependencies, BOM, starters and Gradle alignment | 15% | 1,723 / 1,735 | 99.31% | 14.90 |
| Configuration and properties | 15% | 591 / 597 | 98.99% | 14.85 |
| APIs and runtime behavior | 20% | 66 / 78 | 84.62% | 16.92 |
| Ecosystem compatibility, security and patch history | 15% | 49 / 61 | 80.33% | 12.05 |
| Reproducible examples and independent review | 15% | 0 / 7 | 0.00% | 0.00 |
| **Total** | **100%** | — | — | **75.92% → 75.9%** |

Calculation: sum(category weight × completed units ÷ applicable units). Unrounded result: 75.917757%.

## 2. Review-unit ledger and counting rules

### A. Official source inventory and provenance — 46 / 50

One unit is one required official source artifact for this route, not one URL mention.

| Source family | Units | Complete | Remaining |
|---|---:|---:|---|
| Boot release-note line snapshots: 3.5, 4.0, 4.1, 4.2 | 4 | 4 | 0 |
| Boot 4.0 migration guide | 1 | 1 | 0 |
| System-requirements source snapshots for the three transition stages | 3 | 3 | 0 |
| Source/target published Maven BOM POMs for the three transitions | 6 | 6 | 0 |
| Configuration changelogs for 4.0, 4.1 and 4.2 | 3 | 3 | 0 |
| Property-appendix transition comparisons | 3 | 1 | 2 |
| Maven plugin versioned source references, two endpoints per transition | 6 | 6 | 0 |
| Gradle plugin versioned source references, two endpoints per transition | 6 | 6 | 0 |
| Framework 7.0 and 7.1 release/migration source sets | 2 | 1 | 1 |
| Spring Cloud compatibility source for the selected Boot 4.2.1 baseline | 1 | 1 | 0 |\n| Individual Spring Cloud CVE advisories listed in the 2026.0.1 train announcement | 8 | 8 | 0 |
| Spring Kafka 4.2.1 release source | 1 | 1 | 0 |\n| Individual Spring Kafka CVE advisory | 1 | 1 | 0 |
| Individual Boot security advisories CVE-2026-59463 through 59466 | 4 | 4 | 0 |
| Third-party vendor support-matrix source set | 1 | 0 | 1 |
| **Total** | **50** | **46** | **4** |

The 4.0.10 → 4.1.3 and 4.1.3 → 4.2.0 property-appendix files contain summary counts, not a complete row-level appendix diff; they are therefore not counted as complete source captures. Framework 7.0's full release/migration source set and a third-party vendor compatibility matrix remain outstanding. Vendor-specific compatibility can only be finalized for an application's actual integrations.

### B. Platform and build requirements — 12 / 15

One unit is one requirement type checked for one of the three transition stages (3.5→4.0, 4.0→4.1, 4.1→4.2).

| Requirement | Units | Complete | Remaining |
|---|---:|---:|---|
| Java baseline | 3 | 3 | 0 |
| Maven minimum | 3 | 3 | 0 |
| Gradle minimum | 3 | 3 | 0 |
| GraalVM/native-image baseline | 3 | 1 | 2 |
| Native Build Tools version/baseline | 3 | 2 | 1 |
| **Total** | **15** | **12** | **3** |

The outstanding units are exact stage-specific native-image/toolchain reconciliation, not a claim that the ordinary JVM Java/Maven/Gradle minimums are unknown.

### C. Dependencies, BOM, starters and Gradle alignment — 1,723 / 1,735

The three exact published Maven BOM comparisons contain:

| Transition | Changed/added/removed BOM properties | Changed/added/removed managed coordinates |
|---|---:|---:|
| 3.5.16 → 4.0.11 | 113 | 555 |
| 4.0.11 → 4.1.4 | 66 | 476 |
| 4.1.4 → 4.2.1 | 68 | 445 |
| **Total** | **247** | **1,476** |

**Completed:** 247 property-delta units + 1,476 managed-coordinate-delta units = 1,723.

**Remaining:** six starter/module mapping groups and six Gradle dependency-alignment checks have not yet been reconciled into an explicit source-to-target matrix across all three transitions. The Gradle checks cover version catalogs, platform/BOM import, convention plugins, dependency locks, plugin management and resolution strategy. The BOM tables are Maven evidence; they do not prove Gradle behavior. Application-specific resolved dependency trees are outside this documentation-only audit.

### D. Configuration and properties — 591 / 597

The exact official configuration-changelog table entries captured locally are:

| Transition | Default changes | Deprecated | Added | Removed | Total review units |
|---|---:|---:|---:|---:|---:|
| 3.5.8 → 4.0.0 | 0 | 10 | 125 | 179 | 314 |
| 4.0.7 → 4.1.0 | 1 | 5 | 105 | 7 | 118 |
| 4.1.3 → 4.2.0 | 2 | 70 | 86 | 1 | 159 |
| **Total** | **3** | **85** | **316** | **187** | **591** |

**Completed:** all 591 captured changelog entries.

**Remaining:** six exact-patch appendix reconciliation units: added keys, removed keys and changed defaults for each of the two later appendix transitions (4.0.10→4.1.3 and 4.1.3→4.2.0). Existing files currently expose summary counts for those comparisons rather than full change rows. The 3.5.16→4.0.10 appendix diff is captured separately and is not counted as a substitute for the later transitions.

### E. APIs and runtime behavior — 66 / 78

The API/behavior reference currently contains 66 distinct table-row change units (51 previously inventoried rows plus 15 newly added Boot 4.2 rows) across Boot 4.1, Boot 4.2, Framework 7.1, properties and runtime behavior.

Twelve additional source inventories remain uncompleted:

1. Boot 4.0 deprecations removed in 4.1 — exact class/member/property inventory.
2. Boot 4.0 deprecations removed in 4.2 — exact class/member/property inventory.
3. Boot 4.0 public API removals and package moves beyond the curated migration guide.
4. Spring Framework 7.0 API and behavior changes.
5. Complete Framework 7.1 API/deprecation inventory.
6. Boot 4.1 public API additions/removals beyond the summarized release notes.
7. Boot 4.2 public API additions/removals beyond the summarized release notes.
8. Spring Security 7.1 API/migration changes.
9. Spring Security 7.2 API/migration changes.
10. Spring Data 2026.0/2026.1 API and behavior changes.
11. Spring Kafka 4.1/4.2 API and behavior changes.
12. Spring AMQP 4.1/4.2 and Spring Batch 6.1 API/behavior changes.

The 51 existing entries are curated migration-relevant changes, not a complete Javadoc signature diff. Missing symbols must not be assumed unchanged.

### F. Ecosystem compatibility, security and patch history — 49 / 61

| Review-unit family | Units | Complete | Remaining |
|---|---:|---:|---|
| Boot patch-release index entries: 3.5.0–3.5.16 (17), 4.0.0–4.0.11 (12), 4.1.0–4.1.4 (5), 4.2.0–4.2.1 (2) | 36 | 36 | 0 |
| Individual Boot CVE advisories 59463–59466 | 4 | 4 | 0 |
| Individual Spring Cloud CVE advisory affected-version reviews | 8 | 8 | 0 |
| Individual Spring Kafka CVE advisory affected-version review | 1 | 1 | 0 |
| Spring Cloud train/module compatibility baseline for Boot 4.2.1 | 1 | 1 | 0 |\n| Spring Security 7.1 and 7.2 compatibility/migration checks | 2 | 0 | 2 |\n| Spring Data 2026.0 and 2026.1 compatibility/migration checks | 2 | 0 | 2 |\n| Spring Batch 6.1 compatibility/migration checks | 1 | 0 | 1 |\n| Spring AMQP 4.1 and 4.2 compatibility/migration checks | 2 | 0 | 2 |\n| Spring Kafka 4.1 and 4.2 compatibility/migration checks | 2 | 0 | 2 |\n| Spring Integration 7.1 and 7.2 compatibility/migration checks | 2 | 0 | 2 |\n| Third-party vendor support matrix for integrations actually used | 1 | 0 | 1 |\n| **Total** | **61** | **49** | **12** |

The 36 patch units mean each patch release has an indexed migration-sensitive summary and source link. They do not mean every GitHub issue in every patch was individually classified. The four Boot CVEs now have affected ranges, fixed OSS versions, enterprise-only backports and preconditions recorded in patch-notes-4-2.md. The eight Cloud CVEs and one Kafka CVE now have individual advisory summaries with affected/fixed component versions and exposure conditions recorded. The Cloud fixes are component-version fixes, not Boot version fixes. The portfolio and vendor compatibility matrix work remains incomplete; the 49/61 score includes those outstanding units rather than hiding them.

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
- Configuration changelog scopes are explicitly distinct from patch-specific property-appendix scopes; the 3.5.8→4.0.0, 4.0.7→4.1.0 and 4.1.3→4.2.0 source boundaries are retained.
- Boot 4.2.1's gRPC reflection default change is called out separately from Boot 4.2.0 feature-release behavior.
- Four Boot CVEs now list exact affected ranges and distinguish OSS fixes from enterprise-only backports.
- Spring Cloud 2026.0.1 compatibility is stated only for the explicitly announced Boot 4.2.1 baseline; it is not generalized to every 4.2 patch.
- Spring Kafka 4.2.1 CVE notes remain distinct from the Boot CVE table.
- Source-verified documentation and implementation-validated examples remain separate evidence classes.

## 4. What the score means

**75.9% is a weighted progress score over this finite, published review-unit inventory.** It is now reproducible from the denominators and numerators above. It is not a probability of a successful application migration, not a score for every Boot version, and not a claim of full offline equivalence to the official Spring documentation.

The 90–95% acceptance target is not met. The validation/review category is currently zero, and several critical source inventories remain incomplete. A high BOM/property score cannot offset missing API, security or test evidence.

## 5. Remaining work, in priority order

1. Finish the 12 API/behavior source inventories, starting with Boot 4.0 deprecation removals and Framework 7.0/7.1.
2. Review all eight Spring Cloud advisories and the Spring Kafka advisory individually; add affected/fixed ranges and project preconditions.
3. Expand the two later property-appendix comparisons into row-level added/removed/default-change records.
4. Complete the six starter/module mapping groups and Gradle dependency-alignment checks.
5. Reconcile exact GraalVM and Native Build Tools requirements for all three transition stages.
6. Build and execute the six Maven/Gradle/runtime fixtures; record exact toolchain and command output.
7. Obtain an independent technical review and record findings/resolution.
8. Recalculate the score from this same ledger; do not change denominator definitions merely to improve the percentage.

## Official source anchors

- Spring Boot 3.5 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes
- Spring Boot 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- Spring Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Boot 4.2.1 release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1
- Spring Cloud 2026.0.1 announcement: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released
- Spring Framework 7.1 release notes: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes
- Boot CVE advisories: https://spring.io/security/cve-2026-59463/ ; https://spring.io/security/cve-2026-59464/ ; https://spring.io/security/cve-2026-59465/ ; https://spring.io/security/cve-2026-59466/
