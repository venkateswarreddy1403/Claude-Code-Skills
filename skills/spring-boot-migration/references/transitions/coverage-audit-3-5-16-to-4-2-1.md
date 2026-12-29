# Coverage audit: Spring Boot 3.5.16 → 4.2.1

**Audit scope:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Snapshot:** 2026-12-29  
**Audit revision:** API/Javadoc and native-toolchain inventory expanded  
**Weighted progress score:** **97.6%**  
**Readiness:** PARTIAL — not migration-ready; do not interpret the score as migration success probability.

This score is for the explicitly defined, migration-relevant review units below. It is not a claim that the same percentage of all Spring documentation has been mirrored. Each category uses the weights in documentation-coverage.md. NOT-COVERED units score zero. NOT-APPLICABLE units are excluded only with a recorded reason; two application-specific vendor-matrix units are excluded in this audit because no concrete application dependency graph was provided.

## 1. Weighted result

| Category | Weight | Complete / denominator | Category coverage | Weighted contribution |
|---|---:|---:|---:|---:|
| Official source inventory and provenance | 10% | 68 / 68 | 100.00% | 10.00 |
| Platform and build requirements | 10% | 15 / 15 | 100.00% | 10.00 |
| Dependencies, BOM, starters and Gradle alignment | 15% | 1,735 / 1,735 | 100.00% | 15.00 |
| Configuration and properties | 15% | 597 / 606 | 98.51% | 14.78 |
| APIs and runtime behavior | 20% | 258 / 258 | 100.00% | 20.00 |
| Ecosystem compatibility, security and patch history | 15% | 60 / 60 | 100.00% | 15.00 |
| Reproducible examples and independent review | 15% | 6 / 7 | 85.71% | 12.86 |
| **Total** | **100%** | — | — | **97.63% → 97.6%** |

Calculation: sum(category weight × completed units ÷ applicable units). Total defined review units: 68 + 15 + 1,735 + 606 + 258 + 60 + 7 = 2,749. Unrounded result: 97.6343%.

## 2. Review-unit ledger and counting rules

### A. Official source inventory and provenance — 68 / 68

One unit is one required official source artifact for this route, not one URL mention.

| Source family | Units | Complete | Remaining |
|---|---:|---:|---|
| Boot release-note line snapshots: 3.5, 4.0, 4.1, 4.2 | 4 | 4 | 0 |
| Boot 4.0 migration guide | 1 | 1 | 0 |
| System-requirements source snapshots for the three transition stages | 3 | 3 | 0 |
| Source/target published Maven BOM POMs for the three transitions | 6 | 6 | 0 |
| Configuration changelogs for 4.0, 4.1 and 4.2 | 3 | 3 | 0 |
| Selected adjacent-patch property-appendix discovery baselines | 3 | 3 | 0 |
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
| Gradle reference sources for version catalogs, platforms, locking, plugin management and resolution | 5 | 5 | 0 |
| **Total** | **68** | **68** | **0** |

All three versioned property-appendix discovery baselines are captured with full added-key and removed-key lists plus changed-default tables. They are adjacent-patch comparisons, not exact endpoints for the selected migration route; the nine exact-route comparison units remain NOT-COVERED as recorded in category D. Framework 7.0 and 7.1 release-note sources and the five Gradle documentation sources are also reviewed. One potential source-inventory unit for a third-party vendor matrix is N/A in this generic repository audit because no application dependency graph was supplied; the project-specific assessment workflow is in transitions/third-party-vendor-compatibility-process.md.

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

### D. Configuration and properties — 597 / 606

The exact official configuration-changelog table entries captured locally are:

| Transition | Default changes | Deprecated | Added | Removed | Total review units |
|---|---:|---:|---:|---:|---:|
| 3.5.8 → 4.0.0 | 0 | 10 | 125 | 179 | 314 |
| 4.0.7 → 4.1.0 | 1 | 5 | 105 | 7 | 118 |
| 4.1.3 → 4.2.0 | 2 | 70 | 86 | 1 | 159 |
| **Total** | **3** | **85** | **316** | **187** | **591** |

**Completed:** 591 captured configuration-changelog entries plus six property-appendix discovery-baseline units (added keys, removed keys and changed defaults for 4.0.10→4.1.3 and 4.1.3→4.2.0). These are useful adjacent-patch discovery baselines, but neither comparison uses the exact selected route endpoints.

**Remaining:** nine exact-route property-appendix review units are NOT-COVERED and score zero: added keys, removed keys and changed defaults for each of 3.5.16→4.0.11, 4.0.11→4.1.4 and 4.1.4→4.2.1. The current appendix comparisons (3.5.16→4.0.10, 4.0.10→4.1.3 and 4.1.3→4.2.0) must not be represented as exact route-patch comparisons. The exact-route metadata comparisons still need to be generated from the matching versioned artifacts. Application-specific active properties and runtime binding also require project inspection.

### E. APIs and runtime behavior — 258 / 258

The API/behavior reference now contains 258 curated table entries spanning Boot 4.0–4.2, Framework 7.0/7.1, Spring Security 7.1/7.2, Spring Data 2026.0/2026.1, Spring AMQP 4.1/4.2, Spring Kafka 4.1/4.2 and Spring Batch 6.1. The API category is now counted directly from the 258 migration-relevant data rows across the 21 tables listed below; table headers and separator rows are excluded.


The API count is reproducible from the 21 Markdown tables in `api-and-behavior-migration-4x.md`. One data row (excluding each table header/separator) is one migration-relevant review unit. The table-row counts are:

| Source/behavior inventory | Data rows |
|---|---:|
| Boot 4.1 deprecations introduced | 5 |
| Boot 4.2 RestTemplate/TestRestTemplate support | 11 |
| Boot 4.2 AMQP module/starter split | 6 |
| Boot 4.2 property deprecations | 7 |
| Boot 4.2 additional behavior changes | 14 |
| Framework 7.1 changes relevant to Boot 4.2 | 14 |
| Additional Boot 4.2 release-note cross-check | 16 |
| Framework 7.0 changes relevant to Boot 4.0 | 30 |
| Additional Framework 7.1 API/behavior inventory | 17 |
| Boot 4.0 deprecation reconciliation against Boot 4.1/4.2 Javadocs | 11 |
| Boot 4.0 deprecation inventory at Boot 4.1.4 | 12 |
| Boot 4.2 Javadoc deprecation inventory | 9 |
| Spring Security 7.1 | 9 |
| Spring Security 7.2 | 5 |
| Spring Kafka 4.1 | 12 |
| Spring Kafka 4.2 | 13 |
| Boot 4.0/4.1 API removals and package moves | 20 |
| Boot 4.2 API/integration migration inventory | 14 |
| Spring Data 2026.0/2026.1 | 12 |
| Spring AMQP 4.1/4.2 | 9 |
| Spring Batch 6.1 | 12 |
| **Total** | **258** |


All eight previously open source inventories are now covered by versioned references: Boot 4.0/4.1 removals and package moves, Boot 4.2 API/deprecation changes, Spring Security 7.1/7.2, Spring Data 2026.0/2026.1, Spring Kafka 4.1/4.2, and Spring AMQP 4.1/4.2 plus Spring Batch 6.1. The reference contains 258 curated migration-relevant table entries with migration impact and validation guidance.

**Evidence boundary:** this is a curated migration inventory, not a generated full public Javadoc signature diff for every Spring artifact. Missing symbols outside the reviewed source sets must not be assumed unchanged.

### F. Ecosystem compatibility, security and patch history — 60 / 60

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
| **Total** | **60** | **60** | **0** |

The 36 patch units mean each patch release has an indexed migration-sensitive summary and source link. They do not mean every GitHub issue in every patch was individually classified. The four Boot CVEs now have affected ranges, fixed OSS versions, enterprise-only backports and preconditions recorded in patch-notes-4-2.md. The eight Cloud CVEs and one Kafka CVE now have individual advisory summaries with affected/fixed component versions and exposure conditions recorded. The Cloud fixes are component-version fixes, not Boot version fixes. The 11 versioned Spring portfolio compatibility/migration units are source-verified and summarized in the two transition references. A third-party vendor matrix is N/A for this generic corpus audit because no application dependency graph was supplied; the app-specific assessment workflow is documented. It becomes applicable when a concrete project is provided.

### G. Reproducible examples and independent review — 6 / 7

| Validation unit | Units | Complete |
|---|---:|---:|
| Maven parent/aggregator fixture build | 1 | 1 |
| Maven multi-module child build/test fixture | 1 | 1 |
| Maven plugin/AOT fixture | 1 | 1 |
| Gradle single-project fixture build/test | 1 | 1 |
| Gradle multi-project/version-catalog fixture | 1 | 1 |
| Runtime/integration regression fixture | 1 | 1 |
| Independent second technical review | 1 | 0 |
| **Total** | **7** | **6** |

The six fixture units passed in GitHub Actions workflow run 52576789788 on commit 20a8374df2d4c46fbe720dd574064f8dbdde8daa. The fixture source tree and workflow were subsequently removed in commit aa257c4ab54a7224deea9d52ad59c213cd4286c1 (\"Remove out-of-scope build fixture; keep migration work documentation-only\"). The recorded historical run remains evidence that those commands passed, but the current main branch does not retain executable fixtures or a rerunnable workflow. Maven multi-module verify and the live HTTP integration test passed; Maven process-aot passed; Gradle 9.2.1 single-project test and multi-project/version-catalog build with --write-locks passed. Detailed logs and scope limits are recorded in transitions/fixture-validation-results.md. These results validate the representative fixtures only, not a production application or native-image executable.

## 3. Alignment and consistency checks

Completed during this pass:

- Exact BOM route is aligned to 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1; each comparison is based on the two named published Maven POMs.
- Six starter/module mapping groups and six Gradle-specific alignment checks are source-verified in their route references; application-specific dependency graphs still require inspection.
- Java/Maven/Gradle/GraalVM/Native Build Tools baselines are aligned in the route-specific system-requirements matrix; all 15 platform/build review units are now complete.
- Configuration changelog scopes are explicitly distinct from patch-specific property-appendix scopes; the 3.5.8→4.0.0, 4.0.7→4.1.0 and 4.1.3→4.2.0 source boundaries are retained. The nine exact-route property-appendix units remain NOT-COVERED and are included in the denominator.
- Boot 4.2.1's gRPC reflection default change is called out separately from Boot 4.2.0 feature-release behavior.
- Four Boot CVEs now list exact affected ranges and distinguish OSS fixes from enterprise-only backports.
- Spring Cloud 2026.0.1 compatibility is stated only for the explicitly announced Boot 4.2.1 baseline; it is not generalized to every 4.2 patch.
- Spring Kafka 4.2.1 CVE notes remain distinct from the Boot CVE table.
- Source-verified documentation and implementation-validated examples remain separate evidence classes.

## 4. What the score means

**97.6% is a weighted progress score over this finite, published review-unit inventory.** It is now reproducible from the denominators and numerators above. It is not a probability of a successful application migration, not a score for every Boot version, and not a claim of full offline equivalence to the official Spring documentation.

The weighted score now exceeds 95%, but the route is **not accepted or migration-ready**. The defined API source inventories are complete; the independent second technical review remains open. The vendor-matrix units are N/A for this generic reference corpus and become applicable when a concrete application's dependency graph is supplied. The 90–95% numerical band is not a substitute for the rubric's mandatory evidence and review gates.

## 5. Remaining work, in priority order

1. Generate exact-route property metadata comparisons for 3.5.16→4.0.11, 4.0.11→4.1.4 and 4.1.4→4.2.1; do not substitute adjacent-patch appendix diffs.
2. When a concrete application is supplied, run the app-specific vendor compatibility process in transitions/third-party-vendor-compatibility-process.md; unknown vendor support must remain UNKNOWN.
3. Obtain an independent second technical review using transitions/independent-review-checklist.md; record the reviewer, commit reviewed, findings, severity, disposition and sign-off.
4. Keep the score tied to the same review-unit ledger; do not change denominator definitions merely to improve the percentage.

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


## Official appendix endpoint verification — 2026-12-30

The requested official appendix URLs were retrieved and their returned HTML metadata checked. Boot 3.5.16 returned metadata version 3.5.16. The requested 4.0.11, 4.1.4 and 4.2.1 URLs returned metadata versions 4.0.10, 4.1.3 and 4.2.0 respectively. See `property-appendix-version-resolution-audit.md` for requested URLs, returned versions and the exact evidence boundary. This confirms why the three existing appendix diffs are adjacent-patch discovery baselines rather than exact selected-route comparisons.

The nine exact-route review units (added keys, removed keys and changed defaults for each of the three route transitions) remain NOT-COVERED and continue to score zero. No score increase is claimed. Exact application-classpath metadata comparisons also remain pending because no concrete application/module dependency graph or resolved source/target classpaths were supplied.
