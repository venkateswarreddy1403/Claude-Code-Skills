# Spring Boot [VERSION] — Offline Release Reference

> Status: PARTIAL until the coverage checklist is completed.  
> Official release notes: [URL]  
> Official upgrading page: [URL or "not located"]  
> Official migration guide: [URL or "not published/not located"]  
> System requirements: [URL]  
> Reviewed on: [YYYY-MM-DD]

## 1. Release identity and scope
- Feature line:
- Exact patch(es) reviewed:
- GA publication date:
- Previous feature line:
- Evidence status:
- Scope limitations:

## 2. Platform and build requirements

| Component | Previous line | Target line | Source | Status |
|---|---|---|---|---|
| Java | | | | |
| Spring Framework | | | | |
| Maven | | | | |
| Gradle | | | | |
| Servlet/container | | | | |
| Kotlin/Groovy | | | | |
| GraalVM/native tools | | | | |

Use the exact versioned official system requirements. Do not fill values from memory.

## 3. Managed dependency changes
List sourced changes separately for Spring portfolio dependencies, third-party dependencies managed by Boot, dependencies no longer managed, new modules required by integrations, and removed/relocated artifacts. Include exact coordinates and versions only when verified.

## 4. Starters, modules and plugin changes
For every changed coordinate or plugin setting, state the old/new coordinate, rename/split/removal/new requirement classification, affected usage, migration example and validation.

## 5. Breaking changes and behavior changes
Use the change-record schema in documentation-coverage.md. Include runtime defaults, bean conditions, startup failure behavior, web/security behavior, serialization, transactions and deployment changes.

## 6. Configuration properties

| Old property | New property | Change type | Default/semantic change | Applies when | Evidence |
|---|---|---|---|---|---|

Document deprecated and removed properties separately. Record types, units, accepted values and environment mapping.

## 7. Deprecated and removed APIs
Group Java types/methods, annotations, properties, auto-configuration metadata, plugin goals/parameters, starter coordinates and runtime integrations. State introduction/removal release and replacement if officially documented.

## 8. Domain-specific changes
Review core/container, MVC/WebFlux, security, JDBC/JPA/Hibernate, Spring Data, messaging, Actuator/metrics/tracing/logging, testing, Maven/Gradle, packaging/deployment and AOT/native image.

## 9. Migration recipes
Each recipe includes trigger, affected usage, detection, before/after example, semantic caveat, validation and official evidence.

## 10. Patch release notes
List every reviewed patch and migration-relevant security fix, dependency update, behavior fix/regression, build/plugin change and configuration/API change.

## 11. Upgrade checklist
- [ ] Platform requirements checked.
- [ ] Dependency management compared.
- [ ] Breaking changes reviewed.
- [ ] Deprecations and removals recorded.
- [ ] Configuration properties reviewed.
- [ ] Build plugins and wrappers reviewed.
- [ ] Domain integrations reviewed.
- [ ] Patch notes reviewed.
- [ ] Examples validated where claimed.
- [ ] Source links and dates recorded.
- [ ] Coverage status assigned.

## 12. Known gaps and unresolved questions
List each gap, affected application pattern, risk and evidence needed.