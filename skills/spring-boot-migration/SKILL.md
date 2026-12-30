---
name: spring-boot-migration
description: Use when upgrading or migrating an existing Spring Boot application between major, minor, or patch versions; especially migrations to Spring Boot 4.x/4.2.x, Java and Jakarta compatibility changes, Maven parent and multi-module POM upgrades, Gradle builds, dependency alignment, deprecation removal, and migration validation. Uses bundled offline references and enforces parent-first, one-module-at-a-time change-review-stabilization gates.
---

# Spring Boot Migration

## Purpose

Migrate an existing Spring Boot repository to a user-selected target version using the bundled, versioned knowledge base. The default target is **Spring Boot 4.2.1**. The target is configurable; never silently substitute a newer patch or feature release.

This skill is designed for local coding agents whose access to external documentation may be unavailable or unreliable. Do not rely on model memory to establish current versions, compatibility, migration steps, or API replacements. The bundled references are the migration authority. Internet access may be used as an optional cross-check, but the migration must not depend on successful live retrieval.

## Non-negotiable operating rules

1. Inspect the complete repository before changing files. Identify build system, root/parent build, modules, dependency relationships, Java toolchain, packaging, runtime and deployment model.
2. **Maven-first:** for Maven repositories, migrate and stabilize the root/aggregator/parent POM before migrating child modules. Do not edit child-module implementation files during the parent-POM phase unless a parent-level build cannot be validated without a narrowly justified change; document such exception and still gate module work.
3. Migrate modules one at a time. Respect inter-module dependencies and the repository's build order.
4. For every parent/module scope, use: **Analyze → Change → Review → Validate → Stabilize → Record**.
5. Do not begin the next module until the current module has no unresolved migration-related review findings, required build/test checks pass, and its completion record is written.
6. If a blocker cannot be resolved safely, stop at that gate, explain the evidence and ask for a decision. Never bypass a failed gate to keep moving.
7. Never claim tests, builds, scans, runtime checks, or deprecation scans passed unless you actually ran them and observed the result.
8. Do not hide warnings by suppressing compiler output, disabling tests, weakening assertions, excluding relevant dependencies, or globally downgrading severity.
9. Remove deprecated APIs/configuration that are deprecated before or in the target version when a supported replacement exists. Do not introduce APIs deprecated in the target version. If a third-party deprecation has no supported replacement, document it as an explicit exception; do not claim zero deprecations.
10. Preserve application behavior, public API contracts, data compatibility, security posture and deployment assumptions. Do not combine unrelated refactoring with migration.
11. Treat source documents as authoritative only for the versions they cover. Distinguish verified facts, repository observations, and assumptions.
12. Internet access is not required at migration time. If a required fact is absent from bundled references, stop and report the knowledge gap rather than inventing an answer.

## Target and release selection

- Default target: **4.2.1**. This default applies only when the user does not provide a target.
- Accept any explicit GA source and target version, including patch-to-patch, minor-to-minor, minor-to-major, major-to-major, and supported downgrade requests. Do not restrict the engine to the example paths in the catalog.
- Parse and normalize the exact version from the project and user request. Preserve the requested target exactly; never silently substitute a newer patch, a bridge version, or the latest release.
- Read references/version-catalog.md, references/migration-paths.md and references/dynamic-version-engine.md before planning.
- The catalog and reference library are dated local snapshots, not a live release feed.
- Do not assume that the coding agent can reach docs.spring.io, GitHub, Maven Central or any external host. Live retrieval is optional and must never be a prerequisite for the normal offline workflow.
- Use references/documentation-coverage.md to inspect the evidence status and completeness of every applicable release line before planning changes.
- If a required source/target/intermediate release or topic is NOT-COVERED, stop before making changes dependent on that fact. Report the exact gap, affected project area and evidence needed. Never fill the gap from model memory.
- If the agent independently has reliable network access, it may cross-check local facts, but it must record the source URL/date and must not silently overwrite the local reference snapshot.
- For “latest”, resolve the latest GA version from an authoritative live source when online. Offline, explain the catalog snapshot date and ask whether to use the latest catalogued version.
- Do not select milestones, snapshots or release candidates for production migration unless explicitly requested.
- A request to downgrade is not automatically rejected, but must trigger a data/configuration/API compatibility risk assessment and explicit confirmation before changes.

## Required reference reading

Read `references/transitions/offline-change-cards.md` first. Where it conflicts with model memory, follow the card.

Always read:
1. references/version-catalog.md
2. references/migration-paths.md
3. references/dynamic-version-engine.md
4. references/compatibility-matrix.md
5. references/documentation-coverage.md
6. references/release-coverage-status.md
7. For the 3.5.16 → 4.2.1 route, references/transitions/coverage-audit-3-5-16-to-4-2-1.md
8. The release reference for every intervening feature line (releases-2x.md, releases-3x.md, releases-4x.md) and applicable transition guide(s) in references/transitions/
   - For Boot 4.1 feature/deprecation and build changes, read references/transitions/release-notes-4-1.md and references/transitions/patch-notes-4-1.md.
   - For the 4.0.7 → 4.1.0 property changelog, read references/transitions/config-property-diff-4-0-7-to-4-1-0.md.
   - For the 4.0.10 → 4.1.3 property appendix comparison, read references/transitions/property-appendix-diff-4-0-10-to-4-1-3.md. **Important:** this is an adjacent-patch appendix comparison, not the exact 4.0.11 → 4.1.4 route. Treat it as a discovery baseline only; inspect exact 4.0.11 and 4.1.4 patch/release sources and the application's active properties before deciding whether a key/default changed.
   - For the exact 4.0.11 → 4.1.4 Maven BOM comparison, read references/transitions/bom-diff-4-0-11-to-4-1-4.md.
   - For Maven/Gradle plugin changes from 4.0 to 4.1, read references/transitions/build-plugin-diff-4-0-to-4-1.md.
   - For Boot 4.2 release changes, read references/transitions/release-notes-4-2.md and references/transitions/patch-notes-4-2.md.
   - For the 4.1.3 → 4.2.0 configuration changelog, read references/transitions/config-property-diff-4-1-3-to-4-2-0.md.
   - For the 4.1.3 → 4.2.0 property appendix comparison, read references/transitions/property-appendix-diff-4-1-3-to-4-2-0.md. **Important:** this is not the exact 4.1.4 → 4.2.1 patch comparison. Treat it as a feature-line discovery baseline only; inspect the 4.2.1 patch notes and exact target property metadata where available, and validate the application's active bindings. Never infer patch-level equivalence from this adjacent-patch diff.
   - For the exact 4.1.4 → 4.2.1 Maven BOM comparison, read references/transitions/bom-diff-4-1-4-to-4-2-1.md.
   - For Maven/Gradle plugin changes from 4.1 to 4.2, read references/transitions/build-plugin-diff-4-1-to-4-2.md.
   - For Boot 4.2 ecosystem versions and compatibility checks, read references/transitions/ecosystem-compatibility-4-1-to-4-2.md. Spring Cloud 2026.0.1 is documented as based on Boot 4.2.1; verify the exact Cloud train against the exact Boot patch and the modules used.
   - If using Spring gRPC, read references/transitions/spring-grpc-1-0-to-1-1.md.
   - For Boot 4.1 portfolio version alignment and migration checks, read references/transitions/ecosystem-compatibility-4-0-to-4-1.md.
   - For the Spring Boot 3.5 → 4.0 transition, also read references/transitions/3-5-to-4-0-detailed-inventory.md.
   - For the exact 3.5.16 → 4.0.11 Maven BOM comparison, read references/transitions/bom-diff-3-5-16-to-4-0-11.md; regenerate for other exact patch versions.
   - For the official 3.5.8 → 4.0.0 configuration-property tables, read references/transitions/config-property-diff-3-5-8-to-4-0-0.md; check patch-specific changes separately.
   - For the exact 3.5.16 → 4.0.10 documented property-key/default diff, read references/transitions/property-appendix-diff-3-5-16-to-4-0-10.md.
   - For Boot 4.0 feature, deprecation and build-tool notes, read references/transitions/release-notes-4-0.md.
   - For the Boot 4.0.x patch-line migration-sensitive summary, read references/transitions/patch-notes-4-0.md and inspect the linked exact patch release notes when relevant.
   - For exact Maven and Gradle plugin differences, read references/transitions/build-plugin-diff-3-5-to-4-0.md.
   - For Boot 4.0 Spring portfolio compatibility and migration checks, read references/transitions/ecosystem-compatibility-3-5-to-4-0.md.
   - For the official 3.4.6 → 3.5.0 configuration-property tables, read references/transitions/config-property-diff-3-4-6-to-3-5-0.md.
   - For the 3.5.0–3.5.16 patch-line migration-sensitive summary, read references/transitions/patch-notes-3-5.md and inspect exact patch release notes when relevant.
9. references/application-migration-coverage.md — mandatory application-specific inventory, risk-weighted ledger, 95% coverage calculation and hard acceptance gates; includes endpoint-by-endpoint parity and zero-blocker gates
10. references/scenario-based-breakage-review.md — mandatory scenario matrix for hidden routes, profiles, security, proxy, serialization, database/message compatibility, rolling deployment, rollback and false-confidence test gaps.
11. references/configuration-property-migration.md
   - Read references/transitions/property-appendix-version-resolution-audit.md before relying on a patch-version application-properties appendix URL. Verify the returned page's version metadata; a successful HTTP response or release-line canonical URL does not prove the requested patch was served.
   - When comparing source/target configuration metadata, use `scripts/compare-configuration-metadata.py` as a discovery aid; follow the exact-classpath evidence procedure in the reference and do not treat metadata absence as proof of no property contribution.
12. references/dependency-and-bom-migration.md
13. references/transitions/api-and-behavior-migration-4x.md for Boot 4.x and Framework 7.1 API/behavior changes
14. references/spring-ecosystem-compatibility.md
15. references/testing-and-runtime-validation.md
16. references/maven-gradle-versioned-checklist.md
17. references/maven-parent-first.md for Maven or references/gradle-workflow.md for Gradle
18. references/module-gates.md
19. references/checklists/pre-migration.md
20. references/checklists/dependency-deprecation.md
21. references/final-validation.md
22. For acceptance of the scoped 3.5.16 → 4.2.1 knowledge base, use references/transitions/independent-review-checklist.md; this is a reviewer aid, not a substitute for a separate reviewer.

Read references/transition-template.md when maintaining the knowledge base. Read ecosystem-specific references when the repository uses those technologies. Use references/checklists/module-gate-record.md for every parent/module gate. If a reference is marked PARTIAL, NOT READY, NOT-COVERED or not verified for the exact target, do not extrapolate. Record the gap in the migration plan and stop any affected change until reliable evidence is available.

## Documentation evidence gate (mandatory, before code changes)

1. Determine the exact source, target and all intervening feature/minor lines.
2. Read the coverage record for every applicable release and transition.
3. Confirm that system requirements, breaking changes, deprecations/removals, configuration, dependency management, build plugins and the application's used ecosystem integrations have adequate evidence.
4. Treat official links inside a local file as provenance only; a URL is not offline documentation and does not prove that its contents were captured.
5. Do not label a release migration-ready unless its coverage record says MIGRATION-READY.
6. If a gap is irrelevant to the inspected application, record why it is not applicable. If it may affect the application, stop and request a local source snapshot or maintainer update before changing that area.
7. Distinguish source-verified facts from implementation-validated examples. Never claim that an example was tested unless it was.

## Phase 0 — Repository reconnaissance (read-only)

Before edits:

- List tracked files and identify every pom.xml, settings.gradle*, build.gradle*, wrapper, version catalog, build convention/plugin, and module descriptor.
- Read root and child build files. Determine whether the root POM is a parent, aggregator, both, or neither.
- Build a module inventory including path, artifact, packaging, parent, dependencies on sibling modules, and build order.
- Detect Spring Boot version declarations in parent POMs, imported BOMs, plugin versions, Gradle plugins and version catalogs. Detect conflicting declarations.
- Record Java source/target/release, toolchains, compiler plugins, Maven/Gradle wrapper versions, Kotlin/Groovy versions if present.
- Inventory Spring portfolio and third-party dependencies, explicit overrides, annotation processors, code generators, test libraries, plugins, container/deployment targets and native-image configuration.
- Search source, tests, resources, XML/YAML/properties, build scripts and metadata for APIs/properties known to be deprecated or removed in each transition.
- Establish a baseline: clean working tree status, current build result, current test result, known failing tests, test coverage if available, and current compiler/deprecation warnings. Do not attribute pre-existing failures to the migration.
- Identify public API, database schema, serialized message, event, scheduled job and deployment compatibility constraints.

Produce a migration inventory and risk register. Do not change files until the baseline and path are understood.

**Scenario review gate:** follow references/scenario-based-breakage-review.md for every application migration. Map every applicable scenario to the application ledger; mark unknown or unavailable evidence BLOCKED. Do not treat a successful compile or unit-test subset as proof that deployment, data, message, security, routing or rollback scenarios are safe.

**Application coverage gate:** follow references/application-migration-coverage.md. Build and reconcile the endpoint compatibility ledger for every REST/MVC/WebFlux/functional, Actuator, Gateway, WebSocket/GraphQL/gRPC and other applicable route. Map every endpoint to its security policy, contract, consumers and passing target test. Any unknown/orphaned endpoint, undocumented route, unexplained route diff, unresolved contract/security regression or unvalidated critical path blocks acceptance. Create an application inventory and migration coverage ledger before edits. The inventory must reconcile the complete repository/build topology, all modules and source sets, active configuration sources/profiles, resolved dependencies/plugins, external integrations, contracts/data and deployment artifacts. Record evidence and risk for each applicable migration obligation. Do not use the generic documentation-coverage score as the application's migration score.

## Phase 1 — Select and justify the migration path

- Follow references/migration-paths.md and references/dynamic-version-engine.md. Generate the path from the exact source and target versions; do not rely on a hardcoded pairwise list.
- Build the ordered sequence of every intervening GA feature/minor line and identify relevant patch notes. Use official upgrade guidance to determine whether intermediate code-change stages are mandatory, recommended stabilization points, or review-only checkpoints.
- For known historical routes, respect official bridge recommendations (for example, 2.7 before 3.0 and 3.5 before 4.0) when applicable. These are evidence-based bridge recommendations, not a limitation on supported source/target combinations.
- Review every intervening feature-release migration guide/release note, even when official guidance permits a direct version jump. Inspect patch notes for the selected current and target patches, security fixes, and migration-sensitive behavior.
- Do not mechanically upgrade every patch in sequence. Select suitable stable patch checkpoints based on official guidance, project compatibility and risk.
- For downgrades, evaluate removed APIs, configuration, serialized data, database schema, dependency versions and runtime behavior. Require explicit user approval before making downgrade changes.
- Confirm Java, build-tool, Spring Framework, Jakarta EE, servlet container and third-party compatibility at every stage.
- If online official sources are available, acquire and cite missing version-specific facts into the migration plan. If offline and required documentation is absent, stop and mark the path as not fully evidenced.

Create a transition plan with source version, exact target version, every intervening release line, stage classification, prerequisites, expected changes, validation commands, risks, evidence URLs/snapshot references and rollback point.

## Phase 2 — Maven parent POM first

Follow references/maven-parent-first.md.

- Inspect parent/aggregator inheritance, dependencyManagement, pluginManagement, properties, profiles, repositories and enforcer/toolchain configuration.
- Upgrade only the root/parent build to the next planned Spring Boot stage.
- Align the Spring Boot parent/BOM/plugin and Java/build plugin configuration using version-specific references.
- Avoid manually pinning Spring-managed dependencies unless a documented compatibility reason exists.
- Check third-party BOMs and Spring Cloud release-train compatibility separately; Spring Boot's BOM does not guarantee compatibility for every external integration.
- Resolve parent-level dependency/plugin conflicts without changing unrelated child implementation code.
- Validate effective POM, dependency tree, plugin resolution and reactor build where feasible.
- Review the diff line by line and compare effective dependency management before/after.
- Complete the parent gate record. Only then start child modules.

For Gradle repositories, follow references/gradle-workflow.md and treat root convention plugins/version catalogs as the parent-level gate.

## Phase 3 — One-module-at-a-time migration

Follow references/module-gates.md. For each module:

### A. Analyze
- Identify module purpose, source sets, dependencies, consumers and sibling-module dependencies.
- Inspect source, tests, resources, configuration and module build file.
- Map every applicable change from the current transition guide.
- Record deprecated/removed APIs, properties, dependency coordinates, package changes and behavior changes.
- Identify test coverage and behavior that must remain unchanged.

### B. Change
- Apply only changes required for this migration stage.
- Update dependency coordinates and module/starter names as documented.
- Replace removed/deprecated APIs with supported equivalents.
- Update configuration, imports, auto-configuration metadata, tests and build configuration.
- Preserve compatibility with dependent modules and external contracts.
- Keep changes small enough to review and revert independently.

### C. Review
Review the complete diff, not only changed snippets. Check:
- Correctness against the exact transition reference.
- API/package/import replacements and semantic equivalence.
- Deprecated or removed APIs and properties.
- Dependency and plugin versions, transitive conflicts and duplicate classes.
- Security configuration and authorization behavior.
- Serialization, database mappings, transaction behavior and messaging contracts.
- Auto-configuration and bean ordering/conditional behavior.
- Test quality, assertions and coverage of changed behavior.
- Unrelated changes, generated artifacts, secrets and accidental public API changes.

Classify findings as blocker, high, medium, low or informational. Fix all blockers/high findings and all migration-related findings that prevent the agreed clean target state. Re-review the fixes.

### D. Validate
Update the application migration coverage ledger for every affected obligation. A code edit is CHANGED, not VALIDATED, until its required evidence passes.

Run the repository's wrapper and configured commands. At minimum, where supported:
- Compile the module and required upstream dependencies.
- Run focused unit tests.
- Run module integration tests.
- Run static analysis/formatting/deprecation checks already configured.
- Inspect resolved dependencies.
- Run module packaging.
- Start the module/application or a representative integration test if feasible.

Do not invent commands. Discover wrapper and project conventions first. Record exact command, exit code and concise output.

### E. Stabilize and gate
The module is complete only when:
- Required compile/build steps pass.
- Required tests pass, or baseline failures are explicitly isolated and proven unrelated.
- No unresolved migration blocker remains.
- No deprecated Spring Boot/Spring Framework API or property remains where a supported replacement exists.
- No incompatible or obsolete dependency remains without an approved documented exception.
- Review findings are resolved or explicitly accepted by the user.
- The module completion record is written.

If any condition fails, fix and repeat Review → Validate. Do not move to the next module.

## Phase 4 — Repository-level validation

After every module has individually stabilized:

- Reconcile the final application inventory and coverage ledger against the repository tree, build graph, profiles, runtime configuration and deployment artifacts.
- Re-run migration-sensitive searches and dependency/plugin resolution after all changes.
- Apply the risk-weighted coverage formula and hard acceptance gates in references/application-migration-coverage.md. The application must reach at least 95% overall, 100% of Critical obligations, and have no unresolved Critical/High findings or mandatory breaking changes. If any hard gate is unmet, report NOT ACCEPTED/BLOCKED regardless of the score.

- Run the complete Maven reactor build or Gradle multi-project build.
- Run the full relevant test suite.
- Verify sibling-module dependency alignment and packaging.
- Verify application startup and health checks.
- Run API/contract, database migration, messaging and security regression tests where applicable.
- Inspect dependency convergence, duplicate classes, vulnerability scans and deprecation output if tools are configured.
- Validate runtime/deployment target compatibility, container base images and external servlet container requirements.
- Verify configuration in each profile/environment without exposing secrets.
- Review operational behavior: logging, metrics, tracing, health/readiness, graceful shutdown and forwarded headers as applicable.
- Confirm database and message schema backward/forward compatibility with the deployment strategy.

A successful compile is not sufficient for migration completion.

## Phase 5 — Final report

Provide:
- Source and target Spring Boot versions and the complete transition path.
- Java/build tool versions before and after.
- Parent POM changes and validation.
- Ordered module inventory and each module's gate status.
- Dependency and plugin changes.
- Removed/replaced deprecated APIs and properties.
- Configuration and behavior changes.
- Exact build/test/static-analysis commands and outcomes.
- Baseline failures distinguished from migration-introduced failures.
- Known limitations, third-party exceptions and residual deprecations.
- Deployment/rollback considerations.
- Files changed and final repository status.

Never describe the application as fully migrated if a module gate or repository-level validation remains incomplete. Never use the generic reference-library coverage score as proof of application migration coverage. Never claim 'no breaking points' based only on compilation: require zero unresolved Critical/High findings, zero unexplained endpoint differences and completed validation of all critical paths. If discovery or production-like validation is unavailable, mark BLOCKED rather than assuming success. Report the application ledger score, critical/high status, actual test evidence and scope limitations separately.

## Stop conditions

Stop and ask for a decision when:
- Target version or upgrade policy is ambiguous.
- A required version-specific reference is missing.
- A dependency has no verified compatible release.
- A migration changes public API, data, security or deployment behavior without a safe compatibility plan.
- A module fails its gate and cannot be safely fixed.
- Build/test infrastructure is unavailable and no equivalent validation is possible.
- The only way to pass is to suppress warnings, skip tests or weaken checks.

## Bundled references

- references/version-catalog.md — release-line inventory and knowledge freshness.
- references/migration-paths.md — conservative path examples and route-selection principles.
- references/dynamic-version-engine.md — source/target-agnostic version parsing, route generation and evidence rules.
- references/transition-template.md — reusable checklist for any Boot release transition.
- references/compatibility-matrix.md — Java, Spring Framework and build requirements.
- references/transitions/system-requirements-3-5-to-4-2.md — exact Java, Maven, Gradle, GraalVM and Native Build Tools route matrix.
- references/transitions/starter-module-mapping-3-5-to-4-2.md — Boot 4.0/4.1/4.2 starter and module mapping.
- references/transitions/gradle-dependency-alignment-3-5-to-4-2.md — six Gradle dependency alignment checks.
- references/transitions/fixture-validation-results.md — successful Maven/Gradle fixture CI results and validation boundaries.
- references/transitions/third-party-vendor-compatibility-process.md — application-specific vendor dependency assessment workflow.
- references/releases-2x.md, releases-3x.md, releases-4x.md — feature-line context.
- references/transitions/ — transition-specific migration notes and official links.
- references/maven-parent-first.md — Maven parent/aggregator gate.
- references/gradle-workflow.md — Gradle root build gate.
- references/module-gates.md — per-module change/review/validate/stabilize protocol.
- references/checklists/ — pre-migration, dependency/deprecation and module gate checklists.
- references/final-validation.md — repository-wide acceptance.
- references/troubleshooting.md — diagnosis patterns and stop rules.
- references/source-register.md — provenance, coverage limitations and verified-as-of date.
