# Offline Documentation Coverage and Quality Standard

**Purpose:** Define what "comprehensive" means for this local knowledge base and prevent the migration agent from treating short summaries as complete official documentation.

## Coverage objective

The goal is high practical coverage of migration-relevant official Spring Boot information, not textual reproduction of the Spring documentation. This repository uses original explanations, concise factual summaries, migration decision tables, code/configuration examples, and exact official source references. Do not reproduce large copyrighted documentation passages verbatim.

A document is not "complete" merely because it is long. Completeness is measured against a version-specific source inventory and a topic checklist.

## Evidence labels

Use exactly one of these labels for every material claim or topic:

- **SOURCE-VERIFIED:** checked against the cited official source for the stated release/version.
- **IMPLEMENTATION-VALIDATED:** code, configuration or build example was tested against the stated version/toolchain.
- **REPOSITORY-OBSERVED:** found in the user's project; not a general Spring fact.
- **INFERRED:** reasoned consequence; clearly identify it and never present it as official guidance.
- **NOT-COVERED:** the official source/topic has not yet been reviewed.
- **NOT-APPLICABLE:** reviewed and determined not to apply to this release or project, with a reason.

Never turn NOT-COVERED into NOT-APPLICABLE by assumption.

## Required source set for each feature release

For every Spring Boot feature release line, inventory:
1. Official release notes.
2. Official upgrading page for the exact feature line.
3. Official migration guide, when one exists.
4. Exact system requirements for the target patch/line.
5. Spring Boot dependency-management/BOM changes.
6. Spring Boot Maven Plugin documentation and change notes.
7. Spring Boot Gradle Plugin documentation and change notes.
8. Official Spring Framework release notes/migration guide for the managed Framework line.
9. Official Spring Security migration notes when the managed Security line changes.
10. Official Spring Data/Hibernate and other Spring portfolio notes when those managed components change.
11. Official third-party compatibility matrices for integrations actually used (for example Spring Cloud).
12. Relevant patch release notes, especially security, dependency, regression and behavior fixes.

If no separate migration guide exists, record "no separate guide located in the official source set"; do not silently omit the check.

## Required topic coverage per feature release

| Topic | Required review |
|---|---|
| Release identity | GA date, release line, patch scope, support status if stated |
| Platform | Java minimum/compatibility, Framework version, Kotlin/Groovy where applicable |
| Build | Maven/Gradle minimums, wrappers, compiler, plugins, AOT/native tools |
| Dependency management | BOM additions/removals/version changes and unmanaged overrides |
| Starters/modules | Added, renamed, split, merged or removed coordinates |
| Core/container | Startup, bean lifecycle, conditions, auto-configuration |
| Configuration | Added, renamed, deprecated, removed properties; defaults and binding |
| Web | MVC, WebFlux, servlet APIs, embedded servers, HTTP clients, forwarded headers |
| Security | Authentication, authorization, filter chain, OAuth2, SAML, password encoders |
| Data | JDBC, JPA, Hibernate, Spring Data, transactions, database drivers |
| Messaging | Kafka, AMQP, JMS, Pulsar, serialization and listener behavior |
| Observability | Actuator endpoints, metrics, tracing, logging, health, sanitization |
| Testing | Test starters, annotations, mocks, slices, Testcontainers, test clients |
| Packaging/deployment | Executable JAR/WAR, classloader, layers, buildpacks, containers |
| Native/AOT | AOT processing, runtime hints, GraalVM, native build plugins |
| Removed/deprecated | API, class, method, property, plugin parameter, integration and replacement |
| Behavior changes | Defaults, failure modes, ordering, validation and runtime semantics |
| Known issues | Officially documented regressions, caveats and patch fixes |

## Change-record schema

Every migration-relevant change should use this structure:

### [Short change title]
- **Introduced in:** exact release/patch, or UNKNOWN.
- **Applies through:** release/patch if known; otherwise UNKNOWN.
- **Change type:** breaking / behavior / deprecation / removal / configuration / dependency / build / security / feature.
- **Severity:** mandatory / conditional / recommended / informational.
- **Affected area:** exact module, API, property, dependency, plugin or runtime.
- **Previous behavior:** what the older version did.
- **New behavior:** what changed.
- **Who is affected:** usage pattern or configuration that triggers it.
- **How to detect:** source search, dependency inspection, configuration scan, build diagnostic or runtime check.
- **Migration action:** exact steps.
- **Before / After:** minimal old and target-compatible examples.
- **Caveats:** semantic differences, edge cases and unsupported shortcuts.
- **Validation:** test or command that proves the migration.
- **Official evidence:** exact title, URL, section/anchor, release/patch and checked date.
- **Evidence label:** one of the labels above.

If the official source does not specify a replacement, write "no replacement documented" rather than inventing one.

## Configuration-property record

For each property change, record old/new fully qualified names, change release, lifecycle, old/new defaults, type/units, accepted values, environment-variable mapping, profile/config-source implications, detection and validation. Do not assume a rename is behaviorally equivalent.

## Dependency/BOM record

For each dependency change, record Maven/Gradle coordinates, old/new managed versions, whether management was added/removed/changed, major-version implications, required extra modules/starters, transitive conflicts and official evidence. Exact versions must come from a local official BOM or official dependency-management source, never model memory.

## Coverage status and acceptance

A release line can be marked **MIGRATION-READY** only when every required source and topic is reviewed or explicitly not applicable, all mandatory/conditional changes have actionable records, exact URLs/dates are present, and examples labelled IMPLEMENTATION-VALIDATED were actually tested. Otherwise mark **PARTIAL** or **NOT READY**.

## Maintenance rule

For each release refresh: review official notes and relevant patch notes; compare requirements and BOM; update transition guides and compatibility matrices; run link/internal-reference checks; validate examples; update snapshot dates only for facts rechecked. The agent must read coverage status before making changes. Any material NOT-COVERED topic blocks the affected migration decision.

## 90–95% coverage target: measurable acceptance rubric

The target percentage applies to the explicitly scoped migration route (for example, Spring Boot 3.5.x → 4.2.x), not to every historical Boot release in the repository. Do not combine a narrow route score with unrelated 2.x/3.x release coverage.

### Build the denominator first

For the selected route, create a finite checklist of source-backed review units before calculating a percentage. A review unit is one required source section, dependency coordinate change, property change, API/behavior change, build-plugin behavior, patch/security advisory, or validation example. Split large tables into individually checkable units; do not count a 100-row BOM as one item. Deduplicate repeated facts across documents.

### Score by category

| Category | Weight | What counts as complete |
|---|---:|---|
| Official source inventory and provenance | 10% | Required official sources identified, captured or summarized, versioned, dated and linked to exact sections. |
| Release/platform/build requirements | 10% | GA/patch scope, Java, Framework, Maven/Gradle, plugins, wrappers and native/AOT requirements checked. |
| Dependencies, BOM and starters | 15% | Exact source/target managed coordinates, added/removed/changed dependencies, starter/module moves and overrides checked. |
| Configuration and properties | 15% | Added/renamed/deprecated/removed keys, defaults, types, environment mapping and behavior reviewed. |
| APIs and runtime behavior | 20% | Relevant class/member/package changes, removals, defaults, behavior changes and migration actions captured. |
| Ecosystem, security and patch history | 15% | Used Spring portfolio/third-party integrations checked; relevant patch notes and security advisories reviewed. |
| Reproducible examples and independent review | 15% | Maven and Gradle examples/build fixtures executed on stated versions; results recorded; second technical review completed. |

Within each category, calculate completed review units divided by applicable review units. Apply the category weight to that ratio and sum the weighted category scores. Exclude a unit only when its NOT-APPLICABLE rationale is documented. NOT-COVERED and NOT-YET-VERIFIED units remain in the denominator and score zero.

### Conditions for reporting 90–95%

- The route, source/target patch versions, retrieval date and denominator are published in a coverage audit file.
- The weighted score is at least 90%, and each critical category (dependencies, configuration, APIs/behavior, ecosystem/security) is at least 85%.
- Every mandatory breaking change, security advisory, dependency/starter move and removed API/property is covered, regardless of the aggregate score.
- No unresolved high-risk compatibility question is hidden by averaging.
- Maven and Gradle examples are validated separately when both build systems are in scope; an untested build system cannot be described as implementation-validated.
- A second technical review is recorded.
- Coverage percentage is explicitly documentation coverage. It is not a probability that a real application will migrate successfully.

Do not estimate the score from document count, lines of Markdown, number of links or model confidence. If the inventory has not been enumerated and counted, report NOT YET MEASURED rather than a percentage.
