# Spring Boot 4.0 release and build-tool migration notes

**Source reviewed:** Spring Boot 4.0 Release Notes (page edited 2026-09-16; 16 revisions shown by GitHub), retrieved 2026-12-29.  
**Official source:** https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes

This document summarizes the migration-relevant release-note content in original wording. It complements the detailed 4.0 migration inventory and the configuration changelog; it does not replace the individual Spring portfolio release notes.

## 1. Upgrade route

- The official 4.0 release notes direct applications on earlier Boot lines to upgrade to Boot 3.5 before moving to Boot 4.0.
- Applications already on Boot 3.5 should use the dedicated 4.0 migration guide.
- If more than one release line is crossed, review each intervening release's upgrade notes and changelog.

## 2. Build-tool baseline

| Build tool | Boot 3.5 plugin requirement | Boot 4.0 plugin requirement | Migration action |
|---|---|---|---|
| Maven | 3.6.3 or later | 3.6.3 or later | Maven minimum does not increase in these plugin landing pages. Verify wrapper version, Maven plugin behavior and inherited parent configuration. |
| Gradle | Gradle 7.x (7.6.4+) or 8.x (8.4+) | Gradle 8.x (8.14+) or 9.x | Upgrade the Gradle wrapper; review plugin/convention scripts and CI images. Gradle 9 is supported in Boot 4.0. |

The version-specific plugin landing pages reviewed:
- Maven 3.5: https://docs.spring.io/spring-boot/3.5/maven-plugin/index.html
- Maven 4.0: https://docs.spring.io/spring-boot/4.0/maven-plugin/index.html
- Gradle 3.5: https://docs.spring.io/spring-boot/3.5/gradle-plugin/index.html
- Gradle 4.0: https://docs.spring.io/spring-boot/4.0/gradle-plugin/index.html

The landing pages confirm plugin purpose and baseline versions, but do not by themselves prove that every goal/task parameter is unchanged. For detailed plugin behavior, use the versioned reference and API documentation for the exact selected Boot patch.

## 3. New and changed capabilities that may affect applications

| Area | Boot 4.0 release-note change | Application review |
|---|---|---|
| HTTP Service Clients | Boot adds auto-configuration and properties for declarative HTTP Service Clients based on annotated Java interfaces. | Review whether the project uses Spring HTTP interfaces and whether it needs new client configuration; do not rewrite existing clients solely to adopt this feature. |
| API versioning | Auto-configuration is added for MVC and WebFlux API versioning, with `spring.mvc.apiversion.*` and `spring.webflux.apiversion.*` properties and extension points. | Check for custom API-version routing or headers that may overlap with the new framework support. |
| JMS | JMS auto-configuration supports Framework's `JmsClient`; existing `JmsTemplate` and `JmsMessagingTemplate` support remains. | Review custom JMS client setup only if adopting the new API. |
| Task decoration | Task scheduling/execution auto-configuration supports multiple `TaskDecorator` beans and composes them in order. | Check applications that declare multiple decorators and rely on a particular ordering. |
| OpenTelemetry | A dedicated `spring-boot-starter-opentelemetry` is available for OTLP metrics/traces and SDK auto-configuration. | Review existing observability dependencies and avoid duplicate SDK/exporter configuration. |
| External configuration metadata | Configuration metadata can be sourced from types in another module using `@ConfigurationPropertiesSource` and annotation processing. | Review custom starter/metadata processor setup if configuration types are split across modules. |
| SSL information | SSL info no longer reports `WILL_EXPIRE_SOON`; certificate validity status remains `VALID`. | Update dashboards/alerts that depend on the removed status. |
| SSL health | Expiring chains are reported through `expiringChains`; the old `WILL_EXPIRE_SOON` status is no longer used. | Update health consumers and alert logic; do not treat the status transition as proof that certificate renewal is unnecessary. |
| MongoDB health | Health indicators no longer require Spring Data MongoDB and move from the Boot data-mongodb module/package to the MongoDB module/package. | Update imports/custom health configuration where those Boot health classes are referenced directly. |
| Kotlin serialization | A Kotlin serialization module/starter contributes a `Json` bean and related properties; it also contributes a message converter with defined precedence. | Review converter ordering and payload contracts if the application uses Kotlin serialization. |
| RestTestClient | Boot supports Framework's `RestTestClient` for MockMvc-backed tests and tests against a running server. | Consider this for new tests; existing TestRestTemplate/WebClient setup still requires the migration-guide changes. |
| Redis static master/replica | Static master/replica auto-configuration is added for Lettuce, configured through `spring.data.redis.masterreplica.nodes`. | Use only with Lettuce and verify topology/failover behavior. |
| Redis observability | Redis auto-configuration uses Micrometer Observation/Tracing rather than only command-latency recording. | Review metrics and tracing changes, dashboards and duplicate instrumentation. |

## 4. Dependency and portfolio generation changes

The release notes identify these Spring portfolio generations as part of Boot 4.0:

| Project | Boot 4.0 generation |
|---|---|
| Micrometer | 1.16 |
| Micrometer Tracing | 1.6 |
| Reactor | 2025.0 |
| Spring AMQP | 4.0 |
| Spring Batch | 6.0 |
| Spring Data | 2025.1 |
| Spring Framework | 7.0 |
| Spring GraphQL | 2.0 |
| Spring HATEOAS | 3.0 |
| Spring Integration | 7.0 |
| Spring for Apache Kafka | 4.0 |
| Spring LDAP | 4.0 |
| Spring for Apache Pulsar | 2.0 |
| Spring REST Docs | 4.0 |
| Spring Security | 7.0 |
| Spring Session | 4.0 |
| Spring Web Services | 5.0 |

This is a generation index, not a compatibility matrix. Read the migration/release notes of each portfolio project actually present in the application. Check Spring Cloud's release-train compatibility separately.

The release notes also call out major third-party updates, including Hibernate 7.2, Hibernate Validator 9, Jackson 3, Jakarta Persistence 3.2, Servlet 6.1, Kafka 4.1, Kotlin 2.2, Liquibase 5, Tomcat 11, Jetty 12.1, Testcontainers 2, and other libraries. The exact managed versions for the selected patch are in the corresponding Boot BOM; see `bom-diff-3-5-16-to-4-0-11.md` for the 3.5.16 → 4.0.11 comparison.

## 5. Other migration-sensitive behavior

- `OperationMethod(Method, OperationType)` is deprecated in favor of the overload that also receives a predicate for optional parameters.
- Jackson 2 support is deprecated in Boot 4.0; use the Jackson 2 bridge only when required and plan its removal.
- The old `org.springframework.boot.env.EnvironmentPostProcessor` interface remains only as a deprecated compatibility form; the interface has moved to `org.springframework.boot.EnvironmentPostProcessor`.
- `management.tracing.enabled` is renamed to `management.tracing.export.enabled`.
- `spring.dao.exceptiontranslation.enabled` is renamed to `spring.persistence.exceptiontranslation.enabled`.
- `SanitizableData.getKey()` and `getLowerCaseKey()` no longer return null; constructing it with a null key now fails.
- Public members other than constants have been removed from auto-configuration classes. Auto-configuration classes are not a supported public extension surface; integrations reaching into them may break.
- HTTP clients backed by JDK `HttpClient` use virtual threads when `spring.threads.virtual.enabled=true`.
- A `logging.console.enabled` property can disable console logging.

## 6. Maven-specific checks

- Keep the Spring Boot Maven plugin aligned with the Boot parent/BOM version. Avoid mixing plugin and dependency versions.
- Check the Maven wrapper version and effective POM. The 4.0 plugin landing page continues to list Maven 3.6.3+ as supported.
- Review executable archive packaging, repackage goal, optional dependency inclusion, WAR packaging and provided/runtime container dependencies.
- Boot 4 removes classic loader configuration. Remove `<loaderImplementation>CLASSIC</loaderImplementation>`.
- Optional dependencies are no longer included in executable uber-jars by default. If the application needs them packaged, use `<includeOptional>true</includeOptional>` and verify the resulting archive.
- The 3.5 release notes changed the `nativeTest` profile so native test execution does not occur unless the Spring Boot and Native Build Tools plugins are defined in the project. For Boot 4's `nativeTest` profile, the Boot plugin provides `process-test-aot` and the Native Build Tools plugin provides test execution. Multi-module projects must apply both plugins to application modules that should participate.
- Do not assume the Maven plugin's every parameter or goal is unchanged just because the minimum Maven version is unchanged. Check the exact versioned goal documentation for configuration used by the project.

## 7. Gradle-specific checks

- Upgrade the wrapper to Gradle 8.14+ (8.x) or Gradle 9.x for Boot 4.0.
- Review plugins DSL, convention plugins, settings plugins, dependency management plugin, version catalogs, constraints and custom configurations.
- Remove classic loader configuration such as `loaderImplementation = org.springframework.boot.loader.tools.LoaderImplementation.CLASSIC`.
- Verify `bootJar`, `bootWar`, `bootRun`, `bootBuildImage`, AOT/native tasks and custom archive configuration with the exact Boot Gradle plugin.
- If using CycloneDX, the Boot 4.0 migration guide requires CycloneDX Gradle plugin 3.0.0 or later.
- Compare dependency resolution and plugin task outputs after the wrapper/plugin upgrade.

## 8. Validation checklist

- [ ] Wrapper and CI build images meet the Boot 4.0 Maven/Gradle minimums.
- [ ] Build plugin version is aligned with Boot dependency management.
- [ ] Maven effective POM or Gradle plugin/dependency resolution has been reviewed.
- [ ] Executable JAR/WAR and OCI image packaging have been tested.
- [ ] Optional dependency packaging and loader settings have been checked.
- [ ] Native/AOT build and test profiles have been validated if used.
- [ ] Observability, SSL health and alert consumers have been checked.
- [ ] Custom auto-configuration integrations no longer rely on public members of Boot auto-configuration classes.
- [ ] All relevant Spring portfolio migration guides have been reviewed.

## 9. Evidence and limits

- **SOURCE-VERIFIED:** release-note features, deprecations and generation list summarized from the official Boot 4.0 release notes retrieved 2026-12-29.
- **SOURCE-VERIFIED:** Maven and Gradle minimum versions taken from the versioned plugin landing pages retrieved 2026-12-29.
- **NOT-YET-VERIFIED:** exhaustive per-goal Maven parameter changes, exhaustive Gradle task/DSL/API changes, and all patch-specific plugin changes. These require exact-version reference/API comparisons.
- **IMPLEMENTATION-VALIDATED:** no application build or sample project is claimed as tested by this document.

## 10. Official sources

- Boot 4.0 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- Boot 4.0 Migration Guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Maven Plugin 3.5: https://docs.spring.io/spring-boot/3.5/maven-plugin/index.html
- Maven Plugin 4.0: https://docs.spring.io/spring-boot/4.0/maven-plugin/index.html
- Gradle Plugin 3.5: https://docs.spring.io/spring-boot/3.5/gradle-plugin/index.html
- Gradle Plugin 4.0: https://docs.spring.io/spring-boot/4.0/gradle-plugin/index.html
- Boot 4.0 Build Systems: https://docs.spring.io/spring-boot/4.0/reference/using/build-systems.html
- Boot 4.0 AOT Maven plugin: https://docs.spring.io/spring-boot/4.0/maven-plugin/aot.html
