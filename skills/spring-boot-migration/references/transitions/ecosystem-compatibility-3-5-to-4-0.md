# Spring Boot 4.0 ecosystem compatibility and migration notes

**Snapshot date:** 2026-12-29  
**Scope:** Spring portfolio and major ecosystem dependencies managed by Spring Boot 4.0.11.  
**Sources:** official migration guides and release notes linked in each section.

This reference identifies migration work that a Boot version change alone will not perform. Only review a section when the application actually uses that technology, but do not skip it merely because the Boot application compiles.

## 1. Boot-managed ecosystem baseline

The following are the versions resolved from the published Spring Boot 4.0.11 BOM at the snapshot date. Use the exact application's Boot patch BOM rather than hardcoding these values.

| Ecosystem | Boot 3.5.16 BOM | Boot 4.0.11 BOM | Migration concern |
|---|---:|---:|---|
| Spring Framework | 6.2.19 | 7.0.12 | Major API, Jakarta EE 11, null-safety and HTTP changes. |
| Spring Security | 6.5.11 | 7.0.10 | Major security configuration/API changes and Jackson 3. |
| Spring Data BOM | 2025.0.13 | 2025.1.10 | Data Commons and store-specific breaking changes. |
| Spring Batch | 5.2.6 | 6.0.7 | Infrastructure, job model, retry, schema and observability changes. |
| Spring AMQP | 3.2.12 | 4.0.8 | Spring Retry removal, Jackson 3 and AMQP 1.0 support. |
| Spring for Apache Kafka | 3.3.16 | 4.0.10 | Kafka 4/KRaft, test APIs, retry and Jackson 3. |
| Spring Integration | 6.5.10 | 7.0.9 | Retry migration, JDBC schema, Hazelcast/SMB and null-safety. |
| Spring GraphQL | 1.4.6 | 2.0.8 | Major Spring Framework generation and GraphQL API compatibility. |
| Spring HATEOAS | 2.5.3 | 3.0.7 | Major API compatibility. |
| Spring LDAP | 3.3.8 | 4.0.8 | Major API compatibility. |
| Spring Session | 3.5.7 | 4.0.6 | Session module and API changes. |
| Spring Web Services | 4.1.4 | 5.0.5 | Major API compatibility. |
| Micrometer | 1.15.12 | 1.16.10 | Observation/metrics API and exporter compatibility. |
| Micrometer Tracing | 1.5.12 | 1.6.10 | Tracing/exporter changes. |
| Reactor BOM | 2024.0.18 | 2025.0.10 | Reactor generation upgrade. |
| Hibernate ORM | 6.6.53.Final | 7.2.26.Final | ORM/JPA 3.2, generated metamodel and provider behavior. |
| Hibernate Validator | 8.0.3.Final | 9.0.3.Final | Jakarta Validation 3.1. |
| Jackson | 2.21.4 | 3.1.9 | Package/group changes and mapper API migration; Jackson 2 compatibility is transitional. |
| Kafka client | 3.9.2 | 4.1.2 | Kafka 4 removes ZooKeeper mode. |
| Rabbit AMQP client | 5.25.0 | 5.27.1 | Rabbit client and AMQP 1.0 integration. |
| Tomcat | 10.1.55 | 11.0.30 | Servlet 6.1 baseline. |
| Jetty | 12.0.36 | 12.1.16 | Servlet 6.1 baseline. |
| Netty | 4.1.135.Final | 4.2.22.Final | Netty 4.2 baseline. |
| Kotlin | 1.9.25 | 2.2.21 | Kotlin compiler/language and library compatibility. |
| JUnit Jupiter | 5.12.2 | 6.0.3 | JUnit 6 migration. |
| Testcontainers | 1.21.4 | 2.0.5 | Test API and dependency generation changes. |

The exact complete property and managed-coordinate comparison is in `bom-diff-3-5-16-to-4-0-11.md`. This table is a curated list of migration-sensitive components, not the entire BOM.

## 2. Spring Framework 7.0

**Official source:** https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes

### Baseline

- Java 17 remains the minimum; JDK 25 is recommended as the latest LTS baseline in the release notes.
- Jakarta EE 11 baseline: Servlet 6.1, WebSocket 2.2, JPA 3.2 and Bean Validation 3.1.
- Hibernate ORM 7.1/7.2 and Hibernate Validator 9.0/9.1 are the expected provider generations.
- GraalVM 25, Kotlin 2.2, Netty 4.2 and JUnit 6 are part of the updated baseline.

### Breaking changes to inspect

- Spring JCL module is removed in favor of Apache Commons Logging. Usually transitive, but check explicit `spring-jcl` dependencies and logging bridges.
- Support for `javax.annotation` and `javax.inject` annotations is removed. Replace remaining Java EE namespace usage with Jakarta equivalents where applicable.
- Deprecated MVC path-mapping options and Undertow support are removed.
- `HttpHeaders` no longer implements the `MultiValueMap` contract. Review code that passes headers to APIs expecting a `MultiValueMap` or invokes removed map operations.
- SpEL operation limits and expression-compilation defaults have changed; test custom expression evaluation and security expressions.
- `WebSocketHttpRequestHandler` now enforces Origin checks. Review allowed-origin configuration for WebSocket endpoints.
- CORS pre-flight requests are no longer rejected when the CORS configuration is empty. Verify security/CORS behavior rather than relying on previous rejection.
- Reactor-backed `RestClient` / `RestTemplate` request factories now consider system proxy properties `https.proxyHost` and `https.proxyPort`.
- Spring nullness annotations with JSR-305 semantics are deprecated in favor of JSpecify. Kotlin nullability may change due to differences in JSpecify interpretation.

### Deprecations and new APIs

- `RestTemplate` is documented as deprecated in Framework 7.0 and planned for official `@Deprecated` status in 7.1. Boot 4.0 itself still supports it; treat it as a migration item, not an immediate Boot 4 removal.
- Spring MVC XML configuration namespaces are deprecated in favor of Java configuration.
- Framework 7 introduces core retry APIs that replace Spring Retry use across portfolio projects.
- Framework 7 introduces/updates `JmsClient`, `JdbcClient`, HTTP interface client support, API versioning, `RestTestClient`, and resilience APIs. Review custom integrations that implement or extend related APIs.

## 3. Spring Security 7.0

**Official sources:**
- https://docs.spring.io/spring-security/reference/7.0/migration/
- https://docs.spring.io/spring-security/reference/6.5/migration-7/index.html

Recommended sequence:
1. Before leaving Boot 3.5, update to the latest compatible Spring Security 6.5 patch and apply the 6.5 preparation guide's steps.
2. Upgrade Boot to 4.0 and Spring Security to the Boot-managed 7.0 line.
3. Apply the remaining Security 7 migration steps for Servlet or Reactive applications.
4. Re-run authentication, authorization, OAuth2/OIDC, SAML2, LDAP, method-security, CSRF, CORS and session integration tests.

The Security 7 migration guide specifically calls out Jackson 3 migration:
- Replace Jackson 2 `ObjectMapper` / `SecurityJackson2Modules` setup with Jackson 3 `JsonMapper.Builder` / `SecurityJacksonModules`.
- Prefer automatic module detection through `SecurityJacksonModules` where appropriate.
- Spring Authorization Server, now part of Spring Security, uses Jackson 3 by default. Keeping the deprecated Jackson 2 path requires explicit dependency exclusions/additions and should be temporary.

Do not treat this as an exhaustive security migration checklist. Review the exact servlet/reactive and feature-specific migration sections for the application.

## 4. Spring Data 2025.1

**Official source:** https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2025.1-Release-Notes

### Shared baseline and Commons

- Java 17 remains the minimum; Jakarta EE 11, Spring Framework 7, Kotlin 2.2 and JUnit 6 are part of the new generation.
- `ListenableFuture` support is removed; use `CompletableFuture` for asynchronous query methods.
- `@PersistenceConstructor` is removed in favor of `@PersistenceCreator`.
- `Parameter.hasSpelExpression()` is replaced by `hasValueExpression()`.
- `PropertyPath` and `TypeInformation` move into a core package. Update direct imports and extension code.
- Ahead-of-time repository support is added/enabled for several stores; verify AOT behavior and repository generation where used.

### Spring Data JPA

- JPA 3.2 / Hibernate 7 generation.
- Derived queries move from CriteriaQuery-based implementation toward string-based query generation. Test complex derived queries and provider-specific behavior.
- The old `spring.data.jpa.query.native.parser` option is removed following the `DeclaredQuery` / `QueryEnhancer` redesign. Custom query parser selection should use `QueryEnhancerSelector` through repository configuration.
- Review sorting/null precedence and custom `Specification` implementations.

### Spring Data JDBC and R2DBC

- Spring Data JDBC removes `DbActionExecutionException`; underlying `NamedParameterJdbcTemplate` exceptions are now propagated directly. Update exception handling.
- Composite identifiers are supported, with explicit ID creation required for new entities where applicable.
- Spring Data R2DBC now quotes table/column identifiers by default. Explicit `@Table` / `@Column` casing must match database identifier behavior. To restore the old unquoted behavior, configure `RelationalMappingContext.setForceQuote(false)` (including the R2DBC mapping context).

### Spring Data MongoDB

- `BigDecimal` representation now aligns with the MongoDB driver's Decimal128 representation; `BigInteger` no longer has a default representation. Existing stored values may need migration or explicit compatibility configuration.
- The UUID representation default is removed. Set it explicitly, and check existing BSON data before rollout.
- JMX support is removed; use Actuator endpoints if management exposure is required.
- `@Meta.allowDiskUse` changes from boolean to String to support server-default behavior.
- Jackson 3 support is introduced; Jackson 2 serializers are deprecated.

### Spring Data Redis

- Jackson 3 serializer support is added; Jackson 2 serializers are deprecated.
- `MicrometerTracingAdapter` is removed in favor of Lettuce's built-in Micrometer tracing support.
- RedisCache's asynchronous/non-blocking write behavior changes for Lettuce. Check cache behavior in reactive applications and use explicit guarantees where required.

## 5. Spring Batch 6.0

**Official source:** https://github.com/spring-projects/spring-batch/wiki/Spring-Batch-6.0-Migration-Guide

### Infrastructure and repository configuration

- Batch 6 requires Spring Framework 7, Spring Data 2025.1, Spring AMQP 4 and Spring Kafka 4; Java 17 remains the baseline.
- `@EnableBatchProcessing` is no longer tied to JDBC. Use `@EnableJdbcJobRepository` or `@EnableMongoJobRepository` for store-specific setup.
- Programmatic configuration uses `JdbcDefaultBatchConfiguration` or `MongoDefaultBatchConfiguration` where appropriate.
- Modular configuration via `@EnableBatchProcessing(modular = true)` is deprecated in favor of context hierarchies and `GroupAwareJob`.
- `DefaultBatchConfiguration` now configures a resourceless repository/transaction manager by default. This is not persistent job metadata. Use the JDBC starter/infrastructure when persistent repository metadata is required.
- `JobRepository` now extends `JobExplorer`; `JobOperator` extends `JobLauncher`. Old separate bean arrangements are deprecated/removed.
- Boot 4's `spring-boot-starter-batch` uses the non-JDBC metadata mode; use `spring-boot-starter-batch-jdbc` when JDBC-backed metadata is required.

### Domain model and job parameters

- Batch entities are redesigned toward immutability. IDs are primitive `long`, cannot be reassigned, and orphan entities cannot be created.
- Shallow repository entity queries are removed; fetching an entity returns it with related siblings. Review memory retention and job-explorer usage.
- Batch artifacts such as readers/writers/processors can no longer rely on default constructors plus setters plus `afterPropertiesSet`; provide required dependencies at construction time.
- `JobParameter` is now an immutable record and includes its name; `JobParameters` now holds a set of named parameters rather than the former map shape. Review custom parameter conversion and persistence.
- When an incrementer is attached, Batch 6 calculates the next parameters itself; additional user-supplied parameters are ignored with a warning.

### Chunk processing and retry behavior

- The new chunk builder form is `chunk(size).transactionManager(transactionManager)`; the old `chunk(size, transactionManager)` form retains legacy behavior but is deprecated.
- In the new implementation, retries run in place inside the chunk transaction rather than rolling back and replaying in a new transaction. A failed attempt's side effects may remain inside that transaction; retry only operations that are transaction-safe/idempotent.
- Retry limit counts retries after the first attempt. To preserve the same total attempt count, reduce the configured retry limit by one.
- Listener exceptions are fatal and are not handled by the step's retry/skip policy. Handle listener errors in the listener or move item-specific behavior into reader/processor/writer.
- ChunkListener callbacks now run inside the chunk transaction. Side effects and exceptions therefore participate in transaction commit/rollback.

### Schema and observability

- Sequence `BATCH_JOB_SEQ` is renamed to `BATCH_JOB_INSTANCE_SEQ`. Use the official database-specific migration scripts; DB2 LUW requires special handling because its sequence rename support differs.
- Batch no longer relies on Micrometer's global static registry for metrics. Configure an `ObservationRegistry` bean in the application context.
- Review persistent metadata migration, job restarts, historical job parameter access and operational dashboards before deployment.

## 6. Spring AMQP 4.0

**Official source:** https://docs.spring.io/spring-amqp/reference/4.0/whats-new.html

- Requires Spring Framework 7 and adopts JSpecify null-safety.
- Adds `spring-rabbitmq-client` module for RabbitMQ's AMQP 1.0 protocol, based on the RabbitMQ AMQP client library. This is separate from the existing AMQP 0-9-1 client.
- Jackson 3 support is introduced; Jackson 2 support is deprecated.
- Spring Retry is removed in favor of Spring Framework Core Retry. Replace retry customizers and API references; Boot's `RabbitRetryTemplateCustomizer` becomes the specific listener/template retry-settings customizers described in the Boot migration guide.
- Review listener-container behavior changes and retry/backoff semantics in the exact Spring AMQP 4.0 reference.

## 7. Spring for Apache Kafka 4.0

**Official source:** https://docs.spring.io/spring-kafka/reference/4.0/whats-new.html

- Upgrades to Apache Kafka client 4.0, which removes ZooKeeper mode in favor of KRaft.
- ZooKeeper dependency and ZooKeeper embedded broker/test support are removed. `EmbeddedKafkaZKBroker` and JUnit 4 `EmbeddedKafkaRule` are removed; use KRaft test support.
- `ConsumerRecords` constructor signature changes (additional map argument); update direct construction.
- Deprecated `sendOffsetsToTransaction(String consumerGroupId)` and deprecated partitioner functionality are removed.
- Kafka Streams APIs move to newer `split()`/`branch()` and `ErrorHandlerContext` forms.
- Jackson 3 classes are introduced with corresponding new names, including `JacksonJsonSerializer/Deserializer`, `JacksonJsonSerde`, and Jackson JSON message converters. Jackson 2 classes remain compatibility paths but are deprecated.
- Spring Retry dependency is removed. Spring Kafka uses Framework Core Retry; its annotation is `@BackOff` rather than Spring Retry's `@Backoff`. Revisit retry policy configuration and timing.
- Boot's `spring.kafka.retry.topic.backoff.random` property is removed in favor of `spring.kafka.retry.topic.backoff.jitter`.

## 8. Spring Integration 7.0

**Official source:** https://docs.spring.io/spring-integration/reference/7.0/whats-new.html

- Java 17 remains the baseline; JSpecify/NullAway are adopted.
- JUnit 4-based support components are deprecated.
- Spring Retry is removed in favor of Spring Framework Core Retry. Update `RetryTemplate`, `RetryPolicy`, callback and interceptor imports/types; Spring Integration's recovery callback remains under its own package.
- Jackson 3 becomes the default; Jackson 2 support is deprecated.
- AMQP 1.0 channel adapters are added.
- JDBC message store schema changes `MESSAGE_BYTES` to `MESSAGE_CONTENT` in `INT_MESSAGE` and `INT_CHANNEL_MESSAGE`; migrate existing schemas before upgrading.
- Previously deprecated Hazelcast classes are removed where their underlying CP subsystem support is no longer available in the Open Source Hazelcast library.
- SMB support moves to JCIFS 3.0 with a new package structure; update direct JCIFS imports.
- Distributed locks gain TTL-aware APIs; review lock-expiry configuration and operational behavior.

## 9. Spring Cloud compatibility

**Official source:** https://spring.io/projects/spring-cloud

The Spring Cloud project compatibility table lists:
- Spring Cloud 2025.1.x (Oakwood) for Spring Boot 4.0.x.
- Spring Cloud 2025.1.x for Boot 4.1.x starting with 2025.1.2.

Use the latest service release of the compatible train for the Boot version being targeted. Do not infer Spring Cloud compatibility from the Boot BOM; Spring Cloud has its own release train and BOM. The project page currently lists newer trains as well, so re-check the official matrix when targeting Boot 4.1 or 4.2.

## 10. Application inventory checklist

For each project integration actually present, check:

- [ ] Direct and transitive Spring Framework/Security/Data versions are not pinned to Boot 3.x generations.
- [ ] Custom auto-configuration and starter code no longer relies on removed Boot or Framework package names.
- [ ] Spring Security 6.5 preparation and Security 7 servlet/reactive migration steps are completed.
- [ ] JPA/Hibernate 7, generated metamodel processors, database dialects and validation are tested.
- [ ] Batch repository store type, schema, job parameters, retry/skip semantics, listener transactions and observability are migrated.
- [ ] Kafka is KRaft-only; ZooKeeper test infrastructure and old retry APIs are removed.
- [ ] Rabbit/AMQP retry APIs and listener configuration are updated.
- [ ] Spring Integration JDBC message-store schemas and Spring Retry imports are migrated.
- [ ] MongoDB UUID/BigDecimal/BigInteger stored representations are explicitly configured and data compatibility checked.
- [ ] R2DBC identifier quoting and case-sensitive table/column names are validated.
- [ ] Jackson 3 serializer/deserializer/module configuration and stored/message payload compatibility are tested.
- [ ] Spring Cloud release train matches the target Boot line.
- [ ] All affected integration tests and production-like deployment tests pass.

## 11. Evidence limitations

- **SOURCE-VERIFIED:** the version families and breaking changes summarized here are from official project migration guides/release notes retrieved 2026-12-29.
- **NOT-YET-VERIFIED:** complete API-level inventories for every Spring portfolio project and all third-party compatibility matrices. Each application must be checked against the relevant exact release guide.
- **IMPLEMENTATION-VALIDATED:** no application-specific code or schema has been migrated or tested by this document.
- Exact Boot 4.0.11 managed versions are recorded in the BOM comparison. This file is a curated migration checklist, not an exhaustive copy of every project release note.

## 12. Official sources

- Spring Boot 4.0 Migration Guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Framework 7.0 Release Notes: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes
- Spring Security 7.0 Migration: https://docs.spring.io/spring-security/reference/7.0/migration/
- Spring Security 6.5 Preparation: https://docs.spring.io/spring-security/reference/6.5/migration-7/index.html
- Spring Data 2025.1 Release Notes: https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2025.1-Release-Notes
- Spring Batch 6.0 Migration Guide: https://github.com/spring-projects/spring-batch/wiki/Spring-Batch-6.0-Migration-Guide
- Spring AMQP 4.0 What's New: https://docs.spring.io/spring-amqp/reference/4.0/whats-new.html
- Spring Kafka 4.0 What's New: https://docs.spring.io/spring-kafka/reference/4.0/whats-new.html
- Spring Integration 7.0 What's New: https://docs.spring.io/spring-integration/reference/7.0/whats-new.html
- Spring Cloud compatibility: https://spring.io/projects/spring-cloud
