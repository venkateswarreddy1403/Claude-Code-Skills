# Application-Wide Migration Coverage and Acceptance

**Purpose:** Prove that the migration covers the actual application, not merely that the reference library is comprehensive or that the build compiles.

This document is mandatory for every real application migration. It applies to Maven and Gradle, single-module and multi-module repositories, and all supported source/target routes.

## 1. What the 95% target means

The 95% target is an **application migration coverage threshold**, measured against a finite inventory discovered from the repository. It is not:
- 95% of files changed;
- 95% of lines compiled;
- 95% of documentation read;
- a 95% probability of successful migration;
- permission to leave 5% of critical behavior unverified.

A migration can be accepted at 95% overall only when all hard acceptance conditions in section 7 are also satisfied. A high aggregate score never overrides an unresolved blocker.

## 2. Build the application inventory before editing

Create a version-controlled or migration-session artifact named `migration/application-inventory.md` (or an equivalent report if the repository does not permit new files). Record the commit/branch and timestamp used for the inventory.

### 2.1 Repository and build topology
Inventory:
- Every Maven module, POM, parent, aggregator, profile, plugin management section and wrapper; or every Gradle project, settings file, build script, included build, convention plugin, version catalog, plugin management block and wrapper.
- Module coordinates, packaging, source sets, sibling dependencies, build order and application entry points.
- Java/Kotlin/Groovy source roots, generated-source roots, annotation processors, code generators and compiler plugins.
- CI workflows, build caches, test tasks, release/package tasks and environment-specific build profiles.

**Required evidence:** repository file paths, effective POM or Gradle project/build-environment output, module graph, wrapper versions and baseline build/test results.

### 2.2 Application code and framework usage
Inventory all relevant source and test code, including:
- Spring Boot auto-configuration, application bootstrap, configuration classes, conditional beans, component scanning and custom starters.
- Spring Framework APIs: MVC/WebFlux, HTTP clients, validation, conversion, scheduling, async, events, transactions, caching, resources and bean lifecycle.
- Spring Security: filter chains, authentication providers, authorization rules, method security, OAuth2/OIDC/SAML, CSRF, CORS, sessions and password encoders.
- Persistence: JDBC, JPA/Hibernate, Spring Data, repositories, entity mappings, transaction boundaries, schema tools and database drivers.
- Messaging and integration: Kafka, RabbitMQ/AMQP, JMS, Pulsar, Spring Integration, serialization, retry, acknowledgements, ordering and dead-letter handling.
- Actuator, health, metrics, tracing, logging, error handling, startup/shutdown and custom instrumentation.
- Tests, test slices, mocks, test fixtures, Testcontainers, contract tests and end-to-end tests.

Searches are discovery aids, not proof of absence. Use compiler diagnostics, IDE/index/AST-aware searches or framework-aware tooling where available. Search all source sets and generated code that is checked in; record excluded generated or external code and why.

### 2.3 Configuration and environment
Inventory every configuration source:
- application*.properties / YAML, profile-specific files, imported config and custom property binding.
- Environment variables, JVM system properties, command-line arguments and secrets/config references (never copy secret values into the report).
- Spring Cloud Config, Kubernetes ConfigMaps/Secrets, Helm values/templates, Docker Compose, container environment, service manifests and deployment overlays.
- Logging, server, management/Actuator, security, datasource, messaging, serialization, cache and external-client settings.
- Custom `@ConfigurationProperties`, validation, relaxed binding, placeholders, defaults and profile activation.

For each Boot property or binding used, record old key, target key, old/new default and type where changed, source location, environment-variable mapping, profile scope and runtime validation. A property present in a file is not necessarily active; establish whether the application binds or consumes it.

### 2.4 Dependencies and external systems
Inventory resolved dependencies, not only declarations:
- Compile, runtime, test, annotation processor, AOT/native and custom configurations/source sets.
- Direct and transitive libraries, BOMs, explicit overrides, exclusions, duplicate classes and dependency constraints.
- Maven/Gradle plugins, build extensions, code generators, test engines and static-analysis plugins.
- Spring Cloud and Spring portfolio projects, database/broker/cache/search clients, identity providers, observability agents, vendor SDKs and internal shared libraries.
- Runtime JDK, servlet container, base image, buildpack, native toolchain, external app server and platform services.

For every material third-party dependency, record resolved version, actual feature used, vendor-supported Boot/Framework/JDK range, evidence, security/EOL status and validation result. Dependency resolution or compilation alone does not establish vendor support.

### 2.5 Contracts, data and operations
Inventory:
- Public REST endpoints, OpenAPI definitions, request/response schemas, status codes, headers, validation and error contracts.
- JSON/XML/Avro/Protobuf/Java serialization, persisted payloads, Kafka topics, queue messages, event schemas and compatibility rules.
- Database schema, migration scripts, stored procedures, indexes, data transformations and rollback constraints.
- Scheduled/batch jobs, idempotency, retries, distributed locks and restartability.
- Dockerfiles, Compose, Kubernetes/Helm, probes, resource limits, ingress/proxy/forwarded headers, TLS, certificates, JVM flags, secrets and deployment strategy.
- Logging formats, metrics names/tags, tracing propagation, dashboards/alerts, health/readiness/liveness, graceful shutdown and operational runbooks.

## 3. Create the migration coverage ledger

Create `migration/migration-coverage-ledger.md` (or an equivalent structured artifact). One row represents one independently verifiable migration obligation. Do not use one row for an entire category or module.

Required columns:

| ID | Module / scope | Surface | Observed source location or dependency | Source behavior/version | Target requirement | Action / NOT-APPLICABLE rationale | Risk | Evidence | Validation command/test | Status | Owner / exception |
|---|---|---|---|---|---|---|---|---|---|---|---|

Allowed statuses:
- **DISCOVERED:** observed in the application, not yet assessed.
- **APPLICABLE:** migration action required.
- **CHANGED:** code/config/build change made, not yet validated.
- **VALIDATED:** required target behavior was tested and passed.
- **NOT-APPLICABLE:** checked against the actual application and excluded with evidence/reason.
- **BLOCKED:** required evidence or environment is unavailable, or validation cannot proceed.
- **FAILED:** attempted validation failed.
- **ACCEPTED-EXCEPTION:** explicit user-approved residual item with owner, impact and follow-up.

Do not mark an item VALIDATED because a source search found no match. Record the search scope/tool and corroborate with build/runtime evidence where practical. Do not mark an item NOT-APPLICABLE merely because it is not obvious from one file.

## 4. Migration coverage calculation

Calculate the score from the application ledger, not the generic documentation audit.

Assign risk weights before migration:
- **Critical = 5:** security/authentication/authorization, data integrity or irreversible schema changes, public/external contracts, production startup/deployment, secrets, payment/financial or safety-sensitive processing, message loss/duplication, rollback blockers.
- **High = 3:** core application paths, persistence/transactions, messaging, external integrations, scheduled/batch jobs, configuration that changes runtime behavior.
- **Normal = 2:** supporting features, non-critical configuration, observability/operational behavior.
- **Low = 1:** isolated tooling, optional developer conveniences and non-production-only behavior.

For each ledger row:
- VALIDATED = 1.0 completion.
- NOT-APPLICABLE = 1.0 only with repository evidence and rationale.
- ACCEPTED-EXCEPTION = 0.5 only for non-critical items, with explicit user approval; critical/high items cannot use this status to satisfy acceptance.
- DISCOVERED, APPLICABLE, CHANGED, BLOCKED and FAILED = 0 completion.

Weighted coverage:

`coverage = 100 × sum(risk_weight × completion) / sum(risk_weight)`

Report both:
1. Overall weighted coverage.
2. Count and status by risk class and by module.

Do not remove failed, blocked or not-yet-validated items from the denominator. Freeze the ledger denominator before final scoring; additions discovered later must be added and the score recalculated. Document any duplicate consolidation with the IDs and reason.

## 5. Discovery and completeness controls

Before declaring the inventory complete:
- Compare the inventory with the repository tree and build graph.
- Reconcile every module, source set, build profile, runtime configuration source and deployment artifact.
- Search for all known migration-sensitive APIs, properties, starters, packages and dependency coordinates from every transition stage.
- Inspect effective/resolved dependency graphs and plugin graphs.
- Check all configuration profiles and environment overlays; never assume local defaults represent production.
- Cross-check test inventory against application features and contracts.
- Record inaccessible repositories, generated sources, external configuration systems, vendor systems and runtime environments as explicit coverage limitations.
- Re-run discovery after major dependency/build changes and before final acceptance.

Use the exact transition references for version-specific detection patterns. Do not perform global package/property replacements without checking semantic impact and scope.

## 6. Validation evidence per application surface

| Surface | Minimum validation evidence when applicable |
|---|---|
| Build topology | Full wrapper-based reactor/multi-project build; all modules included; packaging succeeds |
| APIs and web | MVC/WebFlux context tests; endpoint/contract tests; serialization and error-response assertions |
| Security | Authentication and authorization positive/negative tests; CSRF/CORS/session/OAuth2 flows actually used |
| Data | Database-backed integration tests; schema migration forward path; transaction/query/mapping regression |
| Messaging | Broker-backed or representative integration tests for publish/consume, payload, retry, ack, ordering and DLQ |
| Configuration | Each active profile/environment binding and startup check; no unresolved deprecated/unknown property |
| External integrations | Vendor-supported version evidence plus representative protocol-level integration test |
| Scheduling/batch | Job launch, restart, idempotency, transaction and failure/retry behavior |
| Observability | Health/readiness/liveness, metrics, tracing, log format and sensitive-data sanitization |
| Deployment | Target container/JDK/server, probes, TLS/proxy settings, graceful shutdown and rollout compatibility |
| Native/AOT | AOT processing and native compilation/runtime checks, only if the application uses these modes |
| Performance | Baseline comparison for material startup, throughput, latency or memory changes where the migration changes relevant behavior |

For each check, record exact command/test, environment, exit status, date, and whether it is PASS, FAIL, BLOCKED, SKIPPED or NOT-RUN. A skipped or unavailable check is never a pass.

## 7. Hard acceptance gates

A migration may be reported as meeting the 95% target only when all conditions below hold:

1. Overall risk-weighted application coverage is at least **95%**.
2. **100% of Critical items** are VALIDATED or demonstrably NOT-APPLICABLE.
3. **100% of mandatory breaking changes, removed APIs/properties/starters, security advisories and data/contract compatibility obligations** are resolved and validated.
4. Every application module has passed its module gate; no module is silently omitted.
5. Full Maven reactor or Gradle multi-project build and required test suite pass. Baseline failures are separately proven unrelated; unresolved migration-caused failures block acceptance.
6. Application startup and required health checks pass under production-like configuration.
7. All material third-party integrations are vendor-verified or remain blockers; a successful build cannot substitute for vendor support evidence.
8. Database, message and public API compatibility and rollback strategy are reviewed for the actual deployment model.
9. No unresolved Critical or High item remains. High-risk exceptions require explicit user approval and must not be disguised as validated.
10. The ledger, commands/results, final diff and repository status are reviewed. Report untested environments and residual risks plainly.

If any hard gate is not met, report **NOT ACCEPTED** or **BLOCKED**, even if the numerical score is 95% or higher.

## 8. Multi-stage route handling

For each Boot transition stage:
1. Snapshot the current inventory/ledger and record the stage commit.
2. Apply only that stage's evidenced changes.
3. Re-run relevant discovery to catch newly exposed APIs, dependency conflicts and configuration.
4. Update ledger rows with exact transition evidence.
5. Validate each module, then the complete application at that stage.
6. Do not advance to the next Boot stage while a Critical/High stage issue remains or a module gate is open.
7. Recompute final coverage after the last stage and full application validation.

A successful intermediate stage is not proof that later stages are safe. Preserve stage-specific build/test results and rollback points.

## 9. Final report format

Report:
- Exact source and target versions and selected route.
- Repository commit/branch and discovered module count.
- Inventory scope: modules, source sets, profiles, dependencies, integrations, deployment artifacts and external systems reviewed.
- Overall weighted coverage and counts by risk class/module.
- Critical/High unresolved items (must be zero for acceptance).
- Builds, tests, runtime checks and deployment modes actually executed.
- Vendor compatibility evidence and unknowns.
- Accepted exceptions, owners and follow-up dates.
- Final decision: **ACCEPTED ≥95%**, **NOT ACCEPTED <95%**, or **BLOCKED**.
- Explicit scope limitations; never imply that an inaccessible environment or external system was validated.

**Important:** A generic skill cannot guarantee 95% migration correctness for an unseen application. It can enforce a measurable process. The percentage becomes meaningful only after the actual application inventory exists and the required validations have been run.
