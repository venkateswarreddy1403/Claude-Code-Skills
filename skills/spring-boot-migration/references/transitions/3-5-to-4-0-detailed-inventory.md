# Spring Boot 3.5 → 4.0: Detailed Migration Inventory

**Knowledge-base phase:** 1 of 4  
**Evidence status:** SOURCE-VERIFIED for the official 4.0 migration-guide topics listed below; IMPLEMENTATION-VALIDATED examples are not claimed unless separately tested.  
**Official source reviewed:** Spring Boot 4.0 Migration Guide, edited 2026-12-10 (69 revisions), retrieved 2026-12-29.  
**Canonical source:** https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide

This is an original, offline-oriented technical summary of the official guide. It is not a verbatim copy. It records migration-relevant changes and tells the agent what to inspect. Exact applicability must be established from the application's dependencies and code.

## 1. Required preparation

Before changing the Boot version:

1. Upgrade the application to the latest suitable Spring Boot 3.5.x patch and establish a clean build/test baseline.
2. Resolve calls to APIs deprecated in Spring Boot 3.x. Boot 4 removes classes, methods and properties deprecated during the 3.x generation.
3. Inventory all direct and transitive dependencies. Compare the Boot 3.5 and 4.0 dependency-management sets. Identify third-party versions not managed by Boot, especially Spring Cloud and other Spring portfolio projects.
4. Check platform requirements:
   - Java 17 or later.
   - Kotlin 2.2 or later when Kotlin is used.
   - GraalVM 25 or later for native-image builds.
   - Jakarta EE 11 baseline, including Servlet 6.1.
   - Spring Framework 7.x when managing Framework dependencies directly.
   - Validate the exact target patch's Maven/Gradle and container requirements against its system-requirements page.
5. Review the release notes of every Spring portfolio project used by the application, not only Spring Boot.

## 2. Removed features and integrations

| Area | Boot 4.0 change | Required action |
|---|---|---|
| Undertow | Boot's Undertow starter and embedded-server support are removed because the Boot 4 servlet baseline is Servlet 6.1 and Undertow is not compatible with it. | Replace the server with a supported Servlet 6.1 container; inspect deployment descriptors, server-specific configuration and operational settings. |
| Spring Pulsar reactive | Reactive Pulsar client management and auto-configuration are removed following the upstream reactive-support decision. | Remove reactive Pulsar Boot integration and redesign affected flows using supported APIs; do not assume the imperative client is removed. |
| Executable uber-jar launch scripts | Embedded Unix launch scripts for fully executable jars are removed. | Replace operational startup assumptions with an external service manager/container entrypoint or another supported launcher. Standard executable jars remain runnable with `java -jar`. |
| Spring Session Hazelcast | Direct Boot support is removed as the integration is maintained by Hazelcast. | Check the upstream integration's supported setup and configure it independently if still required. |
| Spring Session MongoDB | Direct Boot support is removed as the integration is maintained by MongoDB. | Check the upstream integration's supported setup and configure it independently if still required. |
| Spock integration | Boot's Spock integration is removed because the relevant Groovy 5 compatibility was not available at the time of the migration guide. | Review test framework compatibility and use a supported Spock/Groovy integration; do not assume Boot's former integration remains. |
| Deprecated Boot 3 APIs | APIs, classes, methods and configuration properties deprecated during Boot 3.x are removed. | Search source, tests, resources, reflection strings and configuration; replace each use with the documented supported alternative. |
| Classic loader implementation | Classic executable-archive loader support is removed. | Remove custom loader implementation configuration from Maven/Gradle. |

## 3. Modularization and starter migration

Boot 4 splits the codebase into smaller technology-focused modules. This affects runtime dependencies, test dependencies, packages, auto-configuration and custom starter construction.

### 3.1 Starter naming changes

| Previous starter | Boot 4 starter |
|---|---|
| `spring-boot-starter-web` | `spring-boot-starter-webmvc` |
| `spring-boot-starter-oauth2-authorization-server` | `spring-boot-starter-security-oauth2-authorization-server` |
| `spring-boot-starter-oauth2-client` | `spring-boot-starter-security-oauth2-client` |
| `spring-boot-starter-oauth2-resource-server` | `spring-boot-starter-security-oauth2-resource-server` |
| `spring-boot-starter-web-services` | `spring-boot-starter-webservices` |
| `spring-boot-starter-aop` | `spring-boot-starter-aspectj` |

The AOP-to-AspectJ change is not a blind rename. Inspect whether the application actually uses AspectJ APIs/aspects. Do not add the AspectJ starter merely because the old AOP starter existed.

### 3.2 Main and test starter pairing

For every technology used by the application, inspect both the runtime starter and its dedicated test starter. The following table is the starter mapping listed by the reviewed official guide. A blank main dependency for Spring REST Docs means the listed entry is a test starter.

| Technology | Main starter | Test starter |
|---|---|---|
| AspectJ | `spring-boot-starter-aspectj` | `spring-boot-starter-aspectj-test` |
| Cloud Foundry | `spring-boot-starter-cloudfoundry` | `spring-boot-starter-cloudfoundry-test` |
| Jakarta Validation | `spring-boot-starter-validation` | `spring-boot-starter-validation-test` |
| Kotlinx Serialization JSON | `spring-boot-starter-kotlinx-serialization-json` | `spring-boot-starter-kotlinx-serialization-json-test` |
| Jetty | `spring-boot-starter-jetty` | None listed |
| Reactor Netty | `spring-boot-starter-reactor-netty` | None listed |
| Tomcat | `spring-boot-starter-tomcat` | None listed |
| RestClient / RestTemplate | `spring-boot-starter-restclient` | `spring-boot-starter-restclient-test` |
| WebClient | `spring-boot-starter-webclient` | `spring-boot-starter-webclient-test` |
| Jersey | `spring-boot-starter-jersey` | `spring-boot-starter-jersey-test` |
| GraphQL | `spring-boot-starter-graphql` | `spring-boot-starter-graphql-test` |
| HATEOAS | `spring-boot-starter-hateoas` | `spring-boot-starter-hateoas-test` |
| Spring REST Docs | — | `spring-boot-starter-restdocs` (since 4.0.4) |
| Spring Session Data Redis | `spring-boot-starter-session-data-redis` | `spring-boot-starter-session-data-redis-test` |
| Spring Session JDBC | `spring-boot-starter-session-jdbc` | `spring-boot-starter-session-jdbc-test` |
| Web MVC | `spring-boot-starter-webmvc` | `spring-boot-starter-webmvc-test` |
| WebFlux | `spring-boot-starter-webflux` | `spring-boot-starter-webflux-test` |
| Webservices | `spring-boot-starter-webservices` | `spring-boot-starter-webservices-test` |
| Cassandra | `spring-boot-starter-cassandra` | `spring-boot-starter-cassandra-test` |
| Couchbase | `spring-boot-starter-couchbase` | `spring-boot-starter-couchbase-test` |
| Elasticsearch | `spring-boot-starter-elasticsearch` | `spring-boot-starter-elasticsearch-test` |
| Flyway | `spring-boot-starter-flyway` | `spring-boot-starter-flyway-test` |
| JDBC | `spring-boot-starter-jdbc` | `spring-boot-starter-jdbc-test` |
| jOOQ | `spring-boot-starter-jooq` | `spring-boot-starter-jooq-test` |
| Liquibase | `spring-boot-starter-liquibase` | `spring-boot-starter-liquibase-test` |
| LDAP | `spring-boot-starter-ldap` | `spring-boot-starter-ldap-test` |
| MongoDB | `spring-boot-starter-mongodb` | `spring-boot-starter-mongodb-test` |
| Neo4j | `spring-boot-starter-neo4j` | `spring-boot-starter-neo4j-test` |
| R2DBC | `spring-boot-starter-r2dbc` | `spring-boot-starter-r2dbc-test` |
| Spring Data Cassandra | `spring-boot-starter-data-cassandra` or `spring-boot-starter-data-cassandra-reactive` | Corresponding `spring-boot-starter-data-cassandra-test` or reactive test starter |
| Spring Data Couchbase | `spring-boot-starter-data-couchbase` or reactive variant | Corresponding test starter |
| Spring Data Elasticsearch | `spring-boot-starter-data-elasticsearch` | `spring-boot-starter-data-elasticsearch-test` |
| Spring Data JDBC | `spring-boot-starter-data-jdbc` | `spring-boot-starter-data-jdbc-test` |
| Spring Data JPA | `spring-boot-starter-data-jpa` | `spring-boot-starter-data-jpa-test` |
| Spring Data LDAP | `spring-boot-starter-data-ldap` | `spring-boot-starter-data-ldap-test` |
| Spring Data MongoDB | `spring-boot-starter-data-mongodb` or reactive variant | Corresponding test starter |
| Spring Data Neo4j | `spring-boot-starter-data-neo4j` | `spring-boot-starter-data-neo4j-test` |
| Spring Data R2DBC | `spring-boot-starter-data-r2dbc` | `spring-boot-starter-data-r2dbc-test` |
| Spring Data Redis | `spring-boot-starter-data-redis` or reactive variant | Corresponding test starter |
| Spring Data REST | `spring-boot-starter-data-rest` | `spring-boot-starter-data-rest-test` |
| Hazelcast | `spring-boot-starter-hazelcast` | `spring-boot-starter-hazelcast-test` |
| Mail | `spring-boot-starter-mail` | `spring-boot-starter-mail-test` |
| Quartz | `spring-boot-starter-quartz` | `spring-boot-starter-quartz-test` |
| SendGrid | `spring-boot-starter-sendgrid` | `spring-boot-starter-sendgrid-test` |
| Cache | `spring-boot-starter-cache` | `spring-boot-starter-cache-test` |
| Spring Batch with JDBC | `spring-boot-starter-batch-jdbc` | `spring-boot-starter-batch-jdbc-test` |
| Spring Batch without JDBC | `spring-boot-starter-batch` | `spring-boot-starter-batch-test` |
| Gson | `spring-boot-starter-gson` | `spring-boot-starter-gson-test` |
| Jackson | `spring-boot-starter-jackson` | `spring-boot-starter-jackson-test` |
| JSON-B | `spring-boot-starter-jsonb` | `spring-boot-starter-jsonb-test` |
| ActiveMQ | `spring-boot-starter-activemq` | `spring-boot-starter-activemq-test` |
| Artemis | `spring-boot-starter-artemis` | `spring-boot-starter-artemis-test` |
| JMS | `spring-boot-starter-jms` | `spring-boot-starter-jms-test` |
| RSocket | `spring-boot-starter-rsocket` | `spring-boot-starter-rsocket-test` |
| AMQP | `spring-boot-starter-amqp` | `spring-boot-starter-amqp-test` |
| Spring Integration | `spring-boot-starter-integration` | `spring-boot-starter-integration-test` |
| Apache Kafka | `spring-boot-starter-kafka` | `spring-boot-starter-kafka-test` |
| Apache Pulsar | `spring-boot-starter-pulsar` | `spring-boot-starter-pulsar-test` |
| WebSocket | `spring-boot-starter-websocket` | `spring-boot-starter-websocket-test` |
| Spring Security | `spring-boot-starter-security` | `spring-boot-starter-security-test` |
| OAuth2 Authorization Server | `spring-boot-starter-security-oauth2-authorization-server` | Corresponding security OAuth2 authorization-server test starter |
| OAuth2 Client | `spring-boot-starter-security-oauth2-client` | Corresponding security OAuth2 client test starter |
| OAuth2 Resource Server | `spring-boot-starter-security-oauth2-resource-server` | Corresponding security OAuth2 resource-server test starter |
| SAML2 | `spring-boot-starter-security-saml2` | `spring-boot-starter-security-saml2-test` |
| FreeMarker | `spring-boot-starter-freemarker` | `spring-boot-starter-freemarker-test` |
| Groovy Templates | `spring-boot-starter-groovy-templates` | `spring-boot-starter-groovy-templates-test` |
| Mustache | `spring-boot-starter-mustache` | `spring-boot-starter-mustache-test` |
| Thymeleaf | `spring-boot-starter-thymeleaf` | `spring-boot-starter-thymeleaf-test` |
| Actuator | `spring-boot-starter-actuator` | `spring-boot-starter-actuator-test` |
| Micrometer Metrics | `spring-boot-starter-micrometer-metrics` | `spring-boot-starter-micrometer-metrics-test` |
| OpenTelemetry | `spring-boot-starter-opentelemetry` | `spring-boot-starter-opentelemetry-test` |
| Zipkin | `spring-boot-starter-zipkin` | `spring-boot-starter-zipkin-test` |

The official list is version-sensitive. In particular, Spring REST Docs' starter entry is noted as available since 4.0.4. Do not assume every starter existed in 4.0.0.

### 3.3 Direct modules, classic starters and custom starters

- Projects that do not want starter POMs can depend on focused `spring-boot-<technology>` modules directly; test support uses corresponding `spring-boot-<technology>-test` modules where provided.
- Package roots are reorganized under `org.springframework.boot.<module>`. Search imports and fully qualified class names, not only Maven coordinates.
- Temporary bridge for large migrations: `spring-boot-starter-classic` and `spring-boot-starter-test-classic` provide a broad classpath closer to the previous generation. Use only as an intermediate state, then remove them and add the focused starters actually needed.
- Supporting Boot 3 and Boot 4 from the same custom starter artifact is strongly discouraged because of the modularization and package changes.
- For each technology used, verify the official main/test starter pair. The presence of a runtime starter does not imply its test infrastructure is transitively available.

## 4. Core and framework changes

| Area | Change | Inspection / migration action |
|---|---|---|
| JSpecify | Boot 4 adopts JSpecify nullability annotations. | Run Kotlin compilation and configured null-analysis tools; update code relying on Spring's former nullability annotations. |
| Spring nullability | Spring Framework's `org.springframework.lang` annotations are being migrated away from; review nullable contracts. | Follow Framework's null-safety migration guidance and use `org.jspecify.annotations.Nullable` where appropriate. |
| Logback | Default file logging charset is UTF-8; console uses the console charset when available, otherwise UTF-8. | Verify log ingestion, encoding-sensitive parsers and deployments expecting a platform-default charset. |
| Bootstrap packages | `BootstrapRegistry` and related classes move from `org.springframework.boot` to `org.springframework.boot.bootstrap`. | Update imports, reflective references and integrations. |
| Environment post-processing | `EnvironmentPostProcessor` moves from `org.springframework.boot.env` to `org.springframework.boot`. | Update code and `spring.factories` registrations; the old form remains deprecated in Boot 4.0 and is not a long-term choice. |
| PropertyMapper | Null source values no longer invoke adapters/predicates by default; `alwaysApplyingWhenNonNull()` is removed. | Use `always()` when mapping must execute for null; regression-test custom property mapping. |
| DevTools | LiveReload is disabled by default. | Set `spring.devtools.livereload.enabled=true` when the development workflow requires it. |

## 5. Dependency management and build plugins

| Area | Boot 4.0 change | Required action |
|---|---|---|
| Maven optional dependencies | Optional dependencies are no longer included in executable uber-jars by default. | If required at runtime, configure `<includeOptional>true</includeOptional>` in the relevant Maven plugin configuration and test the packaged archive. |
| AOP starter | `spring-boot-starter-aop` is renamed to `spring-boot-starter-aspectj`. | Inspect actual AspectJ usage before replacement; avoid adding unused AspectJ dependencies. |
| Spring Retry | Boot dependency management for Spring Retry is removed as the portfolio moves toward Framework retry capabilities. | If retaining Spring Retry, declare and maintain an explicit compatible version; evaluate migration to Spring Framework retry APIs. |
| Spring Authorization Server | Separate Boot dependency management is removed as the project becomes part of Spring Security. | Use Spring Security's dependency alignment and the renamed Security OAuth2 starter family; remove stale version properties/overrides. |
| REST Assured | Boot dependency management is removed. | Declare an explicit tested REST Assured version. |
| Classic loader | Classic loader implementation is removed. | Remove Maven `<loaderImplementation>CLASSIC</loaderImplementation>` and Gradle `LoaderImplementation.CLASSIC` configuration. |
| CycloneDX Gradle plugin | Minimum supported plugin version is 3.0.0. | Upgrade the plugin and verify SBOM generation in CI. |

For Maven, inspect the effective POM, inherited plugin management, optional dependency packaging, test/runtime scopes and explicit versions. For Gradle, inspect plugin DSL, dependency configurations, version catalogs and archive task configuration. Do not infer a plugin-specific migration from the Boot dependency BOM alone.

## 6. Jackson 3 migration

- Jackson 3 is the preferred JSON stack. Most Jackson 3 artifacts/packages move from `com.fasterxml.jackson` to `tools.jackson`.
- Exception: Jackson annotations retain the `com.fasterxml.jackson.core` group and `com.fasterxml.jackson.annotation` package.
- Review imports, dependency coordinates, custom serializers/deserializers, mixins, customizers, modules, tests, HTTP converters and JSON contract compatibility.
- Boot renames supporting types for Jackson 3 consistency, including `JsonObjectSerializer` → `ObjectValueSerializer`, `JsonValueDeserializer` → `ObjectValueDeserializer`, and `Jackson2ObjectMapperBuilderCustomizer` → `JsonMapperBuilderCustomizer`. Search the exact source tree for all renamed Boot Jackson extension points; this list is not an exhaustive Jackson API rename list.
- Boot configures format-specific mapper types: `JsonMapper` for JSON and `XmlMapper` for XML. Defining an `ObjectMapper` bean alone is no longer sufficient to replace either format-specific mapper; provide the appropriate mapper type.
- `spring.jackson.use-jackson2-defaults=true` provides compatibility-oriented defaults for the auto-configured Jackson 3 `JsonMapper`; it does not turn the runtime back into Jackson 2.
- The `spring-boot-jackson2` module provides a transitional, deprecated compatibility path for libraries that still require Jackson 2. Jackson 2 properties use the `spring.jackson2` namespace. Treat this as a temporary bridge and verify the exact Boot patch's module documentation.
- `@JsonComponent` -> `@JacksonComponent`; `@JsonMixin` -> `@JacksonMixin`.
- `spring.jackson.read.*` / `write.*` -> `spring.jackson.json.read.*` / `json.write.*`.
- All classpath Jackson modules are now registered (`spring.jackson.find-and-add-modules=false` disables this).
- Jersey 4.0 does not yet support Jackson 3 in the reviewed migration guide. For Jersey JSON processing, use `spring-boot-jackson2` instead of or alongside `spring-boot-jackson`.
- Run JSON compatibility tests for date/time, numbers, polymorphism, unknown properties, custom modules, XML, request/response payloads and persisted/event payloads before deployment.

## 7. Actuator and production-ready behavior

- Support for `javax.annotation.NonNull` and `org.springframework.lang.Nullable` on Actuator endpoint parameters is removed for optional-parameter declaration. Use JSpecify's `org.jspecify.annotations.Nullable`.
- Liveness and readiness health groups are enabled by default and become visible through the health endpoint. If the application does not want these probes, use `management.endpoint.health.probes.enabled=false`.
- Review endpoint security exposure, Kubernetes probes, readiness/liveness semantics, deployment health checks and monitoring dashboards after upgrade.

## 8. Web, session and servlet changes

| Area | Change | Required action |
|---|---|---|
| Static resource security | `PathRequest.toStaticResources().atCommonLocations()` now includes `/fonts/**`. | Review static-resource security rules. Exclude `StaticResourceLocation.FONTS` if the application intentionally does not want that path covered. |
| Spring Session Redis | Properties previously under `spring.session.redis` move under `spring.session.data.redis`. | Search all property sources and deployment overrides; migrate keys and validate binding. |
| Spring Session MongoDB | Properties previously under `spring.session.mongodb` move under `spring.session.data.mongodb`. | Search all property sources and deployment overrides; migrate keys and validate binding. |
| HttpMessageConverters | Boot's `HttpMessageConverters` is deprecated; contributing converter beans to the context is no longer supported in the old manner. | Replace customization with `ClientHttpMessageConvertersCustomizer` and/or `ServerHttpMessageConvertersCustomizer`; separate client and server converter configuration. |
| Forwarded headers | `server.forward-headers-strategy` has no effect for WAR deployments to an external container. | If relying on framework forwarded-header handling in a WAR, register a `ForwardedHeaderFilter` explicitly with appropriate dispatcher types/order; verify proxy trust boundaries. |
| Tomcat WAR | WAR deployment to Tomcat requires `spring-boot-starter-tomcat-runtime` instead of `spring-boot-starter-tomcat`. | Update provided/runtime dependency arrangement and test deployment in the actual external Tomcat version. |
| Servlet containers | Boot 4 requires Servlet 6.1. | Verify embedded and externally managed containers; Undertow is not supported in this baseline. |

## 9. Data and persistence changes

### Elasticsearch
- Auto-configuration for the deprecated low-level Elasticsearch `RestClient` is replaced by the newer `Rest5Client`.
- Replace `RestClientBuilderCustomizer` with `Rest5ClientBuilderCustomizer` where the low-level client is customized.
- Client implementation is consolidated in `co.elastic.clients:elasticsearch-java`, including sniffer support; the old `org.elasticsearch.client:elasticsearch-rest-client` and `elasticsearch-rest-client-sniffer` modules are no longer required and Boot dependency management for them is removed.
- Higher-level `ElasticsearchClient` and Spring Data's `ReactiveElasticsearchClient` support remains and is updated to use the new low-level client.

### Persistence
- General persistence code/properties move to `spring-boot-persistence`.
- `@EntityScan` moves to `org.springframework.boot.persistence.autoconfigure.EntityScan`.
- `spring.dao.exceptiontranslation.enabled` is replaced by `spring.persistence.exceptiontranslation.enabled`.

### MongoDB
- MongoDB connection properties that previously used `spring.data.mongodb.*` move to `spring.mongodb.*` where they are independent of Spring Data:
  - `spring.mongodb.additional-hosts`
  - `spring.mongodb.authentication-database`
  - `spring.mongodb.database`
  - `spring.mongodb.host`
  - `spring.mongodb.password`
  - `spring.mongodb.port`
  - `spring.mongodb.protocol`
  - `spring.mongodb.replica-set-name`
  - `spring.mongodb.representation.uuid`
  - `spring.mongodb.ssl.bundle`
  - `spring.mongodb.ssl.enabled`
  - `spring.mongodb.uri`
  - `spring.mongodb.username`
- Health/metrics property names use `mongodb` rather than `mongo`: `management.health.mongodb.enabled`, `management.metrics.mongodb.command.enabled`, and `management.metrics.mongodb.connectionpool.enabled`.
- Spring Data-specific properties remain under `spring.data.mongodb`, including auto-index creation, field naming strategy, GridFS bucket/database and repository type. Do not apply a blanket prefix replacement.
- Spring Data MongoDB no longer supplies defaults for UUID and BigInteger/BigDecimal representations. Configure `spring.mongodb.representation.uuid` and `spring.data.mongodb.representation.big-decimal` explicitly where those types are stored or exchanged. Test existing stored values and serialization compatibility before rollout.

### Hibernate
- Hibernate's `hibernate-jpamodelgen` is replaced by `hibernate-processor`.
- `hibernate-proxool` and `hibernate-vibur` are no longer published.
- Verify Hibernate ORM/validator versions, annotation processing, generated metamodel sources, database dialects and JDBC driver compatibility against the exact Boot BOM.

## 10. Messaging and batch

| Area | Change | Required action |
|---|---|---|
| Kafka Streams | Boot's `StreamBuilderFactoryBeanCustomizer` is removed in favor of Spring Kafka's `StreamsBuilderFactoryBeanConfigurer`. The new configurer implements `Ordered` with default order 0. | Replace customizers and review ordering where multiple configurers exist. |
| Spring Kafka retry | Retry moved from Spring Retry to Spring Framework retry capabilities. `spring.kafka.retry.topic.backoff.random` is removed in favor of `spring.kafka.retry.topic.backoff.jitter`. | Update property and retry customizations; verify timing, jitter and retry/DLT behavior under tests. |
| Spring AMQP retry | Retry capabilities move from Spring Retry to Framework retry. Dedicated `RabbitTemplateRetrySettingsCustomizer` and `RabbitListenerRetrySettingsCustomizer` are provided. | Replace `RabbitRetryTemplateCustomizer` with the appropriate customizer and test listener/template retry behavior. |
| Spring Batch | `spring-boot-starter-batch` now uses simplified in-memory metadata mode by default. | If the application needs JDBC-backed Batch metadata, change to `spring-boot-starter-batch-jdbc`; verify existing JobRepository metadata and restart/recovery behavior. |

## 11. Testing migration

| Previous behavior / API | Boot 4 action |
|---|---|
| `@SpringBootTest` implicitly provided MockMvc support | Add `@AutoConfigureMockMvc` to tests that need MockMvc. |
| HtmlUnit options directly on `@AutoConfigureMockMvc` | Move them under its `htmlUnit` attribute, for example `@AutoConfigureMockMvc(htmlUnit = @HtmlUnit(webClient = false, webDriver = false))`. |
| `@SpringBootTest` implicitly provided `WebClient` or `TestRestTemplate` beans | Add the relevant test auto-configuration and required runtime/test modules explicitly. |
| TestRestTemplate class package | Use `org.springframework.boot.resttestclient.TestRestTemplate`; add `spring-boot-resttestclient` in test scope and `spring-boot-restclient` at runtime when required. |
| Newer test client option | Consider `RestTestClient` with `@AutoConfigureRestTestClient` where appropriate. |
| `MockitoTestExecutionListener` | Removed. Use Mockito's `MockitoExtension` for `@Mock`/`@Captor` fields that need Mockito initialization. |
| Boot `@MockBean` / `@SpyBean` | Removed. Use Framework `@MockitoBean` / `@MockitoSpyBean`. |
| `@PropertyMapping` package | Moved to `org.springframework.boot.test.context`; `skip` uses `org.springframework.boot.test.context.PropertyMapping.Skip`. |

Important test annotation distinction:
- `@MockitoBean` and `@MockitoSpyBean` can be used as fields in test classes, but not in `@Configuration` classes.
- For shared mocks previously declared in `@TestConfiguration`, use repeatable type-level `@MockitoBean(types = ...)` declarations on the test class or define a composed custom annotation.
- Review tests that relied on a test configuration class to declare shared mocks; a mechanical annotation rename is not sufficient.
- Run all tests, including slice tests, security tests, MVC/WebFlux tests, context caching tests and integration tests. Check bean replacement semantics and qualifiers/names.

## 12. Spring portfolio release-note review

The official Boot 4.0 guide specifically directs maintainers to review the corresponding major/minor release notes for portfolio projects used by the application. At minimum, check applicable versions of:

- Spring AMQP 4.0
- Spring Batch 6.0
- Spring Data 2025.1
- Spring GraphQL 2.0
- Spring Framework 7.0
- Spring Integration 7.0
- Spring for Apache Kafka 4.0
- Spring for Apache Pulsar 2.0
- Spring Security 7.0
- Spring Session 4.0
- Spring LDAP 4.0
- Spring Web Services 5.0
- Spring Authorization Server's move into Spring Security

This list is a portfolio review index, not a compatibility guarantee. For each project actually present, capture its own migration notes, required Java/framework baseline, removed APIs, behavior changes and third-party compatibility. Spring Cloud requires a separately verified compatible release train.

## 13. Configuration properties explicitly identified in this guide

| Old property / namespace | New property / namespace | Notes |
|---|---|---|
| `spring.dao.exceptiontranslation.enabled` | `spring.persistence.exceptiontranslation.enabled` | Persistence module/property relocation. |
| `spring.session.redis.*` | `spring.session.data.redis.*` | Spring Session Data Redis namespace. |
| `spring.session.mongodb.*` | `spring.session.data.mongodb.*` | Spring Session Data MongoDB namespace. |
| Mongo connection properties under `spring.data.mongodb.*` | Selected independent connection properties under `spring.mongodb.*` | Only the explicitly listed connection properties move; Spring Data-specific keys remain under `spring.data.mongodb`. |
| `management.health.mongo.*` / `management.metrics.mongo.*` | `management.health.mongodb.*` / `management.metrics.mongodb.*` | Use the explicit health/metrics keys listed in the MongoDB section. |
| `spring.kafka.retry.topic.backoff.random` | `spring.kafka.retry.topic.backoff.jitter` | Retry behavior/property change. |
| `spring.devtools.livereload.enabled` | Same key; default changes to disabled | Set true only if desired. |
| `spring.jackson.*` | Jackson 3 configuration | Review mapper and property behavior; compatibility namespace for Jackson 2 is `spring.jackson2`. |

The complete official 3.5.8 → 4.0.0 deprecated/added/removed property tables are preserved in [config-property-diff-3-5-8-to-4-0-0.md](config-property-diff-3-5-8-to-4-0-0.md). A direct key/default comparison of the versioned 3.5.16 and 4.0.10 application-properties appendices is in [property-appendix-diff-3-5-16-to-4-0-10.md](property-appendix-diff-3-5-16-to-4-0-10.md). The latter is a docs-level diff, not a complete application-classpath metadata or runtime-binding diff. Before migration, compare the exact selected versions' configuration metadata and relevant patch changelogs. The properties migrator is diagnostic support, not a substitute for a complete property inventory.

## 14. Properties migrator procedure

The official guide describes `spring-boot-properties-migrator` as a temporary bridge. For Maven:

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-properties-migrator</artifactId>
    <scope>runtime</scope>
</dependency>
```

For Gradle:

```kotlin
runtimeOnly("org.springframework.boot:spring-boot-properties-migrator")
```

Run the application and capture all diagnostics. Change the source configuration (properties/YAML/environment variables/deployment manifests) to the supported keys. Re-run startup and tests, then remove the migrator dependency. Do not leave runtime property adaptation in the final production build.

## 15. Maven-first and Gradle validation checklist

### Maven (priority path)

- Check `mvnw -version` and the exact Boot 4.0 patch's supported Maven version.
- Inspect `mvn help:effective-pom` before and after the parent/BOM change.
- Compare `mvn dependency:tree -Dverbose` for removed Boot 3 modules, duplicate Jackson versions, Jakarta/Javax artifacts, unsupported servlet containers, unmanaged libraries and unexpected optional dependencies.
- Search all POMs for old starter coordinates, explicit Boot module versions, old loader configuration, `spring-boot-starter-aop`, old OAuth2/web-services starter names and test dependencies.
- Review `spring-boot-maven-plugin` configuration, optional dependency inclusion, repackage behavior, executable archive layout, test classpath, plugin management and annotation processor setup.
- Check the CycloneDX plugin version if used (minimum 3.0.0 for the Gradle plugin; verify Maven plugin independently).
- Build parent/aggregator first, then child modules in dependency order. Do not edit all modules at once.

### Gradle

- Check wrapper version; Boot 4.0 system requirements list Gradle 8.14+ in the 8.x line or 9.x.
- Inspect plugins DSL, convention plugins, version catalogs, dependency constraints and custom configurations.
- Search for old starter coordinates, old package imports, classic loader configuration and custom archive settings.
- Verify executable archive, optional dependency packaging, test/runtime dependency separation, annotation processors and SBOM plugin compatibility.
- Run `./gradlew dependencies` and `./gradlew dependencyInsight` for critical dependencies.
- Verify the CycloneDX Gradle plugin is at least 3.0.0.
- Build and test each module in dependency order.

## 16. Application-level detection searches

Search the complete repository (including test sources and resources) for:

- Old starter artifact IDs and direct `org.springframework.boot` dependencies.
- `org.springframework.boot.env.EnvironmentPostProcessor`, `BootstrapRegistry`, `PropertyMapper`, `HttpMessageConverters`, `@EntityScan`, `@PropertyMapping`.
- `@MockBean`, `@SpyBean`, `MockitoTestExecutionListener`, `@SpringBootTest`, `@AutoConfigureMockMvc`, `TestRestTemplate`, `WebClient`.
- Jackson `com.fasterxml.jackson` imports and Boot Jackson customization classes; distinguish annotations from Jackson 3 packages.
- MongoDB `spring.data.mongodb`, Spring Session Redis/MongoDB properties, persistence exception translation property.
- Kafka retry random property, Spring Kafka Streams customizer, Rabbit retry customizer.
- Spring Batch starter and JobRepository configuration.
- Undertow, Pulsar reactive client, Spock integration, Hazelcast/MongoDB Spring Session support, launch scripts, classic loader.
- WAR deployment, Tomcat provided dependencies, forwarded headers and Servlet API/container versions.
- JSpecify/Kotlin/null-analysis and Logback encoding assumptions.

A search hit is a prompt for inspection, not proof that the code is affected. Confirm import resolution, dependency scope, active profiles and runtime path before changing it.

## 17. Acceptance gate for the 3.5 → 4.0 stage

Do not mark the stage complete until all applicable items are evidenced:

- [ ] Application starts on the selected Boot 4.0 patch and supported Java runtime.
- [ ] Maven parent/BOM/plugin or Gradle plugin/catalog is aligned; no unintended explicit overrides remain.
- [ ] Dependency graph contains no removed Boot modules, unsupported Undertow integration or incompatible Javax/Jakarta mix.
- [ ] All used starters and test starters are mapped; temporary classic starters (if used) are removed.
- [ ] Boot 3 deprecated APIs/properties have been removed or explicitly excepted with rationale.
- [ ] Jackson JSON/XML contracts and custom serializers are regression-tested.
- [ ] Configuration properties are migrated; properties migrator is removed.
- [ ] Web, session, forwarded-header, servlet-container and WAR deployment behavior is tested.
- [ ] Security, Actuator probes and static-resource access are reviewed.
- [ ] Database, MongoDB representations, Elasticsearch, Hibernate, Batch, Kafka and AMQP behavior is tested where applicable.
- [ ] Unit, slice, integration and packaging tests pass; baseline failures are separately documented.
- [ ] Build artifacts, Docker images, deployment manifests, startup scripts, observability and rollback are reviewed.
- [ ] Actual commands and results are recorded; no validation is marked passed without execution.

## 18. Evidence and scope limitations

- **SOURCE-VERIFIED:** the migration topics and changes summarized in this file are present in the official Boot 4.0 migration guide retrieved on 2026-12-29.
- **NOT-YET-VERIFIED:** exact full Boot 3.5-to-4.0 BOM coordinate diff, every property metadata difference, all Maven plugin parameter changes, all Gradle plugin DSL/API changes, every 4.0 patch note, and each external Spring/third-party compatibility matrix. These require separate source captures and must not be inferred from this guide.
- **IMPLEMENTATION-VALIDATED:** none is claimed by this document; representative build and code examples still need reproducible validation.
- The official guide changes over time. This snapshot records its retrieval date and must be refreshed before future migration work if a newer 4.0 patch or guide revision is selected.

## 19. Official sources reviewed

1. Spring Boot 4.0 Migration Guide (reviewed 2026-12-29): https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
2. Spring Boot 4.0 System Requirements: https://docs.spring.io/spring-boot/4.0/system-requirements.html
3. Spring Boot 4.0 Maven Plugin reference: https://docs.spring.io/spring-boot/4.0/maven-plugin/index.html
4. Spring Framework 7.0 GA announcement: https://spring.io/blog/2025/11/13/spring-framework-7-0-general-availability/
5. Spring Boot 4.0 release announcement: https://spring.io/blog/2025/11/20/spring-boot-4-0-0-available-now/
6. Spring Boot 4.0 reference: https://docs.spring.io/spring-boot/4.0/
7. Spring Boot build systems reference: https://docs.spring.io/spring-boot/reference/using/build-systems.html


## 20. Spring Boot 3.5 baseline checks before the major upgrade

The official Spring Boot 3.5 release notes (page edited 2026-03-13; reviewed 2026-12-29) contain changes that must be stabilized before starting the Boot 4.0 stage. These are not all Boot 4 changes; they are 3.5 behavior changes that can otherwise be misdiagnosed during the major upgrade.

| 3.5 change | Baseline action before Boot 4 |
|---|---|
| `spring-boot-parent` is no longer published | If the application directly inherits from this internal parent, replace it with project-owned dependency management. Do not confuse it with the normal `spring-boot-starter-parent`. |
| Actuator `heapdump` endpoint defaults to `access=NONE` | If heap dumps are required, configure both endpoint exposure and access deliberately; verify security because heap dumps can contain sensitive data. |
| Boolean `.enabled` properties accept only `true` or `false` | Remove legacy truthy strings or arbitrary values in properties, environment variables and deployment templates. |
| Profile names are validated more strictly | Check profile names. Since 3.5.1, dot, plus and at-sign are also allowed; leading/trailing dash or underscore remain disallowed. The validation can be disabled with `spring.profiles.validate=false`, but prefer valid names. |
| `TestRestTemplate` redirect handling aligns with `RestTemplate` | Review tests that depend on redirect behavior; use `withRedirects(...)` if a different strategy is needed. `HttpOption.ENABLE_REDIRECTS` is deprecated. |
| Auto-configured task executor is named `applicationTaskExecutor` only | Search for bean lookups by `taskExecutor`; update to `applicationTaskExecutor` or add a deliberate alias. |
| Groovy template configuration keys under `spring.groovy.template.configuration.*` are deprecated | Move to the replacement `spring.groovy.template.*` properties using the 3.5 configuration changelog. |
| Redis URL determines database selection | When `spring.data.redis.url` is configured, its database selection takes precedence; the separate `spring.data.redis.database` property is ignored. Check connection URLs. |
| Prometheus Pushgateway client changed | Replace `io.prometheus:simpleclient_pushgateway` with `io.prometheus:prometheus-metrics-exporter-pushgateway`; migrate `management.prometheus.metrics.export.pushgateway.base-url` to `...address` and review format/scheme/token authentication properties. |
| Maven `nativeTest` profile behavior is harmonized with `native` | Confirm Spring Boot and Native Build Tools plugins are defined when native tests are expected in multi-module builds. |
| ECS structured logging JSON uses nested format | Verify downstream log parsers and dashboards. |
| Apache Pulsar client default moved from 3.3.x to 4.0.x | Validate client compatibility and application behavior before attributing any issue to Boot 4. |
| Couchbase Capella certificate handling changed | If using Capella's embedded certificate, configure an SSL bundle/truststore explicitly. |
| `@ConditionalOnMissingBean` conditions consider generic return types | Review custom generic `@Bean` methods and specify the raw target type in the condition when matching any generic variant is intended. |
| Deprecations from Boot 3.3 marked for removal in 3.5 were removed | Ensure the app has no remaining references before moving to Boot 4. |

### Required baseline evidence

- [ ] Confirm the actual 3.5.x patch and use a supported current patch for the migration baseline.
- [ ] Build and run the full test suite on 3.5 before changing to 4.0.
- [ ] Capture existing compiler/deprecation warnings and distinguish pre-existing failures from migration regressions.
- [ ] Verify heapdump access, profiles, Redis URL behavior, executor bean lookups, test redirects and custom bean conditions.
- [ ] Verify Pushgateway, Pulsar, Couchbase SSL, ECS logging and native Maven test behavior when those integrations are used.
- [ ] Resolve 3.5 deprecations and all earlier 3.x deprecations scheduled for removal in 4.0.
- [ ] Record baseline runtime, packaging and integration test results.

**Important:** The 3.5 release notes also contain new features and other dependency upgrades. This section captures the migration-sensitive items under its “Upgrading from Spring Boot 3.4” heading; it is not a full local copy of all 3.5 release notes or the complete 3.5 configuration changelog.
