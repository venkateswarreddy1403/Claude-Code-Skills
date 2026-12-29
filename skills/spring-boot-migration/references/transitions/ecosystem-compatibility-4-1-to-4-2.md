# Spring Boot 4.1 → 4.2 ecosystem compatibility notes

**Snapshot date:** 2026-12-29  
**Exact BOM comparison:** Spring Boot 4.1.4 → 4.2.1.  
**Sources:** published Boot BOM, Boot 4.2 release notes and official Spring Cloud compatibility page.

## 1. Boot-managed ecosystem baseline

| Ecosystem | Boot 4.1.4 | Boot 4.2.1 | Migration significance |
|---|---:|---:|---|
| Spring Framework | 7.0.12 | 7.1.1 | Framework 7.1 introduces RestTemplate deprecation and forwarded-header changes. |
| Spring Security | 7.1.4 | 7.2.1 | Security minor upgrade; review servlet/reactive, OAuth2 and authorization behavior. |
| Spring Data BOM | 2026.0.4 | 2026.1.1 | New Data train; review store-specific migration notes. |
| Spring Batch | 6.0.7 | 6.1.1 | Batch minor upgrade; MongoDB JobRepository supports any PlatformTransactionManager. |
| Spring AMQP | 4.1.4 | 4.2.1 | New AMQP 1.0 and RabbitMQ starter split; review protocol/client configuration. |
| Spring Kafka | 4.1.4 | 4.2.1 | Dedicated KafkaAdmin configuration for listeners and templates. |
| Spring Integration | 7.1.4 | 7.2.1 | Module/API changes; review integrations in use. |
| Spring GraphQL | 2.0.8 | 2.1.1 | Minor upgrade; HTTP method configuration added by Boot. |
| Spring HATEOAS | 3.1.4 | 3.2.0 | Minor upgrade. |
| Spring LDAP | 4.1.4 | 4.2.1 | Minor upgrade; SSL bundle and embedded LDAP behavior changes. |
| Spring Session | 4.1.2 | 4.2.0 | Minor upgrade. |
| Spring Web Services | 5.0.5 | 5.1.1 | Minor upgrade. |
| Spring gRPC | 1.1.0 (or aligned 1.1.x) | 1.1.2 | Check gRPC server reflection default and inbound size limits. |
| Micrometer | 1.17.4 | 1.18.1 | Metrics convention classes are deprecated/renamed. |
| Micrometer Tracing | 1.7.4 | 1.8.1 | Tracing/MDC and OpenTelemetry conventions changed. |
| Reactor BOM | 2025.0.10 | 2026.0.1 | Reactor generation change. |
| Hibernate ORM | 7.4.18.Final | 7.4.18.Final | Same version in the selected patch BOMs. |
| Hibernate Validator | 9.1.6.Final | 9.1.6.Final | Same version. |
| Jackson 3 | 3.1.9 | 3.1.9 | Same version. |
| Kafka client | 4.2.2 | 4.4.0 | Kafka client minor upgrade. |
| Rabbit AMQP client | 5.37.1 | 5.37.1 | Same version. |
| RabbitMQ AMQP 1.0 client | 1.7.0 | 1.7.0 | New generic/Rabbit-specific AMQP 1.0 integration is managed. |
| RabbitMQ Stream client | 1.12.0 | 1.12.0 | Same version. |
| Kotlin | 2.3.21 | 2.4.21 | Kotlin compiler/library generation change. |
| JUnit Jupiter | 6.0.3 | 6.1.3 | JUnit minor upgrade. |
| Testcontainers | 2.0.5 | 2.0.5 | Same version. |
| jOOQ | 3.20.x | 3.21.10 | jOOQ generation change; check Java/database compatibility. |
| Tomcat | 11.0.30 | 11.0.30 | Same version. |
| Jetty | 12.1.16 | 12.1.16 | Same version. |
| Netty | 4.2.22.Final | 4.2.22.Final | Same version. |
| gRPC Java | 1.80.x | 1.84.1 | gRPC client/server library update. |

Use the exact complete comparison in bom-diff-4-1-4-to-4-2-1.md; the table above is a curated summary.

## 2. Spring Framework 7.1 and Spring REST clients

- Framework 7.1 deprecates RestTemplate for removal. Boot 4.2 deprecates the supporting RestTemplate/TestRestTemplate auto-configuration, builders, customizers, observation support and mock-server integration.
- Migrate application clients to RestClient and tests to RestTestClient.
- ForwardedHeaderFilter and ForwardedHeaderTransformer now require an explicit choice between standard RFC 7239 Forwarded and X-Forwarded-* headers.
- Review proxy behavior and forwarded-prefix handling. Boot 4.2 defaults to X-Forwarded-* and ignores X-Forwarded-Prefix by default.
- WebFlux multipart request limits are now finite by default: 1 MB per part and 50 parts.

## 3. Spring AMQP 4.2 and RabbitMQ

- Boot 4.2 moves existing RabbitMQ AMQP 0.9 support from spring-boot-amqp / spring-boot-starter-amqp to spring-boot-rabbitmq / spring-boot-starter-rabbitmq.
- Generic AMQP 1.0 uses spring-boot-starter-amqp and the Qpid ProtonJ2 client.
- RabbitMQ-specific AMQP 1.0 uses spring-boot-starter-amqp-rabbitmq.
- Boot classes move from org.springframework.boot.amqp to org.springframework.boot.rabbitmq.
- Existing spring.rabbitmq.* properties remain for AMQP 0.9; RabbitMQ AMQP 1.0 uses spring.amqp.rabbitmq.*.
- RabbitMQ AMQP 1.0 may authenticate anonymously when credentials are absent; do not assume guest/guest defaults. When SSL is configured, the port can default to 5671.
- Health indicator naming changes to amqprabbit so it can coexist with AMQP 0.9.

Test each protocol independently; a successful AMQP 0.9 connection does not prove AMQP 1.0 behavior is correct.

## 4. Spring Batch 6.1

Boot 4.2 manages Spring Batch 6.1.1. The Boot release notes add support for using the MongoDB JobRepository with any PlatformTransactionManager. Review transaction-manager selection, job metadata persistence, restart behavior and MongoDB transaction configuration if using Batch with MongoDB.

## 5. Spring Kafka 4.2

- Boot can configure a dedicated KafkaAdmin for KafkaTemplate and listener containers.
- Dedicated configuration namespaces are spring.kafka.template.admin and spring.kafka.listener.admin.
- Review admin client IDs, security protocol, SSL bundles, trust/key stores, fail-fast behavior and operation timeouts separately for templates and listeners.
- Kafka client moves to 4.4.0 in the selected Boot BOM. Validate broker compatibility and test KRaft-based deployments.

## 6. Spring Security 7.2 and identity integrations

Boot manages Spring Security 7.2.1. Review the exact 7.2 release notes and migration guidance for servlet/reactive filter chains, method security, OAuth2/OIDC, SAML2, LDAP, CSRF, CORS and session behavior. Do not infer security compatibility solely from successful dependency resolution.

## 7. Spring Data 2026.1 and persistence

Boot manages Spring Data 2026.1.1. Review the Spring Data 2026.1 release notes for Commons, JPA, JDBC, R2DBC, MongoDB and Redis modules used by the application. Re-test:
- Repository query parsing and projections.
- JPA/Hibernate 7.4 integration and custom query enhancements.
- JDBC/R2DBC mapping, identifier quoting and transaction semantics.
- MongoDB stored UUID/numeric representations and custom conversions.
- Redis cache/listener behavior.

## 8. Spring Cloud 2026.0.1 compatibility with Boot 4.2.1

**Status:** SOURCE-VERIFIED for the Spring Cloud 2026.0.1 release train and Spring Boot 4.2.1, based on the official release announcement dated 2026-12-18.

The Spring Cloud 2026.0.1 announcement explicitly states that this train is based on Spring Boot 4.2.1. It includes Spring Cloud Commons, Config, Consul, Function, Gateway, Kubernetes, Netflix, OpenFeign, Stream, Vault and Zookeeper modules at 5.1.1, with the release-train BOM at 2026.0.1.

Maven BOM:
```xml
<dependencyManagement>
  <dependencies>
    <dependency>
      <groupId>org.springframework.cloud</groupId>
      <artifactId>spring-cloud-dependencies</artifactId>
      <version>2026.0.1</version>
      <type>pom</type>
      <scope>import</scope>
    </dependency>
  </dependencies>
</dependencyManagement>
```

Gradle with the Spring dependency-management plugin:
```groovy
dependencyManagement {
  imports {
    mavenBom 'org.springframework.cloud:spring-cloud-dependencies:2026.0.1'
  }
}
```

**Migration rule:** For Boot 4.2.1, use the Spring Cloud 2026.0.1 train as the documented compatible baseline. Do not assume every Cloud module or third-party integration is automatically safe: inspect the actual modules used, review their 2026.0.1 release notes and security advisories, and run integration tests. For Boot 4.2.0 or another patch, verify the exact matrix and compatibility policy instead of extrapolating from 4.2.1.

Official announcement: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released

### 8.1 Spring Cloud 2026.0.1 security and module notes

The official 2026.0.1 announcement also lists security fixes. Review the linked advisories and the application's exposure before selecting the Cloud patch:

| Area | Advisory | Required review |
|---|---|---|
| Spring Cloud Commons | CVE-2026-123883: environment key allow-list not applied to the Spring Cloud Bus busenv endpoint | Review Bus exposure, environment-key allow-list configuration and authorization. |
| Spring Cloud Config | CVE-2026-59447: webhook signature validation bypass when the monitor endpoint path is customized | Review customized monitor paths and webhook signature verification. |
| Spring Cloud Config | CVE-2026-59453: log injection | Review untrusted input in Config Server logging and log consumers. |
| Spring Cloud Gateway | CVE-2026-123901: LocalResponseCache may expose response data to other clients | Review cache keying, shared-cache behavior and sensitive response caching. |
| Spring Cloud Gateway | CVE-2026-59461: forwarded-header injection through Host header | Review trusted proxy configuration and Host/forwarded-header handling. |
| Spring Cloud Gateway | CVE-2026-59482: privileged-user information exposure | Review privileged endpoint access and information disclosure. |
| Spring Cloud Gateway | CVE-2026-59486: path traversal with gRPC | Review gRPC route matching, path normalization and gateway exposure. |
| Spring Cloud Gateway | CVE-2026-59487: denial of service through excessive memory use | Review request size/rate controls and gateway resource limits. |

This table summarizes the official release announcement only. Follow each linked CVE advisory for affected versions, severity, exploitability and remediation; do not infer exposure from the title alone.

Official release: https://spring.io/blog/2026/12/18/spring-cloud-2026-0-1-has-been-released

### 8.2 Spring Kafka 4.2.1 security and patch note

Spring for Apache Kafka 4.2.1 (2026-12-24) fixes CVE-2026-59498. The official announcement describes a denial-of-service risk in exception-cause classification: repeated traversal of deeply nested causes could grow exponentially and stall a consumer thread. The fix makes cause traversal linear.

**Project check:** Applications using Spring Kafka error handlers should review the advisory's affected-version range, inspect custom exception cause construction and retry/error-handler behavior, and upgrade to a fixed release. Do not assume all Kafka consumers are equally exposed.

Official announcement: https://spring.io/blog/2026/12/24/spring-kafka-4/

## 9. Validation checklist

- [ ] RestTemplate/TestRestTemplate support is migrated to RestClient/RestTestClient or explicitly accepted as deprecated.
- [ ] Correct AMQP starter and protocol are selected; existing RabbitMQ AMQP 0.9 applications use the RabbitMQ starter.
- [ ] RabbitMQ AMQP 1.0 authentication, SSL, health and template defaults are tested.
- [ ] Forwarded headers and reverse-proxy behavior are tested with the real ingress configuration.
- [ ] WebFlux multipart limits are set appropriately for production uploads.
- [ ] Redis master/replica database selection is intentional.
- [ ] Embedded LDAP SSL bundle is configured and client properties are reviewed.
- [ ] Unsupported SSL bundle options are removed or isolated in separate bundles.
- [ ] Kafka listener/template admin configurations are validated independently.
- [ ] Spring Batch MongoDB JobRepository and transaction-manager behavior is tested.
- [ ] Micrometer convention replacements and OpenTelemetry configuration are checked.
- [ ] gRPC reflection is explicitly enabled if required; inbound max-size -1 semantics are understood.
- [ ] Spring Cloud compatibility is verified from an official updated matrix before deployment.

## 10. Evidence limitations

- **SOURCE-VERIFIED:** exact managed versions are from the published Boot 4.1.4 and 4.2.1 BOMs; major changes are from Boot 4.2 release notes and official Spring Cloud compatibility page retrieved 2026-12-29.
- **SOURCE-VERIFIED:** Spring Cloud 2026.0.1 is based on Spring Boot 4.2.1. Exact compatibility for other Boot 4.2 patch versions must be checked independently.
- **NOT-YET-VERIFIED:** full API-level migration inventories for every Spring Security 7.2, Data 2026.1, Batch 6.1, AMQP 4.2, Kafka 4.2 and Integration 7.2 change.
- **IMPLEMENTATION-VALIDATED:** no application-specific code, data migration or integration test is claimed.

## 11. Official sources

- Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Boot 4.2 System Requirements: https://docs.spring.io/spring-boot/4.2/system-requirements.html
- Spring Cloud compatibility: https://spring.io/projects/spring-cloud
- Spring Batch 6.1: https://github.com/spring-projects/spring-batch/releases/tag/v6.1.1
- Spring Data 2026.1: https://github.com/spring-projects/spring-data-bom/releases/tag/2026.1.1
- Spring Security 7.2: https://github.com/spring-projects/spring-security/releases/tag/v7.2.1
- Spring AMQP 4.2: https://github.com/spring-projects/spring-amqp/releases/tag/v4.2.1
- Spring Kafka 4.2: https://github.com/spring-projects/spring-kafka/releases/tag/v4.2.1
- Spring Integration 7.2: https://github.com/spring-projects/spring-integration/releases/tag/v7.2.1

## Individual Spring Cloud security advisories — checked 2026-12-29

Spring Cloud 2026.0.1 is explicitly based on Spring Boot 4.2.1 and updates the Spring Cloud modules listed in its announcement to 5.1.1. The eight advisories below were individually checked. The affected ranges are component versions, not Spring Boot versions; use the resolved Spring Cloud component version from the application's dependency graph.

| CVE | Component | Severity | Affected component versions | OSS fixed version(s) | Enterprise-only backports | Exposure condition / action |
|---|---|---|---|---|---|---|
| CVE-2026-123883 | Spring Cloud Commons | High | 5.1.0; 5.0.3–5.0.5; 4.3.4; 4.2.7; 3.1.11 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.5; 4.2.8; 3.1.12 | Spring Cloud Bus busenv endpoint did not apply the environment key allow-list. If upgrade is blocked, authenticate and authorize busenv/busrefresh and expose only required actuator endpoints. |
| CVE-2026-59447 | Spring Cloud Config | Medium | 5.1.0; 5.0.5–5.0.7; 4.3.5–4.3.6; 4.2.9–4.2.10; 3.1.15–3.1.16 | 5.1.1; 5.0.8 | 5.1.0.1; 5.0.7.1; 4.3.7; 4.2.11; 3.1.17 | Webhook signature validation is bypassed when the monitor endpoint path is customized. Review both current and legacy monitor path properties and verify unsigned requests receive HTTP 403. |
| CVE-2026-59453 | Spring Cloud Config | Medium | 5.1.0; 5.0.0–5.0.7; 4.3.0–4.3.6; 4.0.0–4.2.10; 3.1.0–3.1.16 | 5.1.1; 5.0.8 | 5.1.0.1; 5.0.7.1; 4.3.7; 4.2.11; 3.1.17 | Unsanitized application/profile/label request parameters can forge log entries. Upgrade; verify log output and ensure untrusted values are safely encoded. |
| CVE-2026-123901 | Spring Cloud Gateway | Medium | 5.1.0; 5.0.0–5.0.5; 4.3.0–4.3.7; 4.0.0–4.2.11 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.8; 4.2.12 | LocalResponseCache may return one client's cached response to another. If upgrade is blocked, disable route/global local response caching for client-specific responses or send Cache-Control: no-store. |
| CVE-2026-59461 | Spring Cloud Gateway | Medium | 5.1.0; 5.0.0–5.0.5; 4.3.0–4.3.7; 4.0.0–4.2.11; 3.1.0–3.1.15 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.8; 4.2.12; 3.1.16 | Host-header delimiters can inject Forwarded parameters despite trusted-proxies. Review trusted edge and backend reliance on Forwarded; do not treat trusted-proxies alone as sufficient before the fix. |
| CVE-2026-59482 | Spring Cloud Gateway | Medium | 5.1.0; 5.0.0–5.0.5; 4.3.0–4.3.7; 4.0.0–4.2.11; 3.1.0–3.1.15 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.8; 4.2.12; 3.1.16 | Sensitive information may be exposed to privileged users only when the Gateway actuator endpoint is exposed and enabled. Upgrade or disable/restrict that endpoint. |
| CVE-2026-59486 | Spring Cloud Gateway | High | 5.1.0; 5.0.3–5.0.5; 4.3.6–4.3.7; 4.2.10–4.2.11; 3.1.14–3.1.15 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.8; 4.2.12; 3.1.16 | JsonToGrpcGatewayFilterFactory did not fully validate proto descriptor resource locations. Review use of this filter and restrict descriptor resources to approved locations. |
| CVE-2026-59487 | Spring Cloud Gateway | Medium | 5.1.0; 5.0.0–5.0.5; 4.3.0–4.3.7; 4.0.0–4.2.11; 3.1.0–3.1.15 | 5.1.1; 5.0.6 | 5.1.0.1; 5.0.5.1; 4.3.8; 4.2.12; 3.1.16 | Response-body rewriting can allow excessive memory use when proxying attacker-influenced upstream responses. Review response rewrite filters and upstream trust boundaries. |

**Official individual advisory sources:**
- https://spring.io/security/cve-2026-123883/
- https://spring.io/security/cve-2026-59447/
- https://spring.io/security/cve-2026-59453/
- https://spring.io/security/cve-2026-123901/
- https://spring.io/security/cve-2026-59461/
- https://spring.io/security/cve-2026-59482/
- https://spring.io/security/cve-2026-59486/
- https://spring.io/security/cve-2026-59487/

**Route interpretation:** The selected Spring Cloud 2026.0.1 train uses component version 5.1.1 for the listed modules, which is the OSS fixed version for these eight advisories. This alignment is directly announced for Boot 4.2.1 only. Do not infer compatibility with other Boot 4.2 patches or other Cloud trains. Confirm the actual resolved component version and the modules used by the application.


## 9. Source-verified Spring Security 7.2 changes

**Managed version:** 7.2.1 in the Boot 4.2.1 BOM.  
**Official sources:**
- https://docs.spring.io/spring-security/reference/7.2/whats-new.html
- https://docs.spring.io/spring-security/reference/7.2/migration/index.html

| Area | Change | Project review / validation |
|---|---|---|
| One-Time Token authentication | Account-status checks become opt-in. | If OTT login is used, explicitly enable the required enabled/locked/expired checks and test disabled, locked, expired and valid accounts. Do not assume password-login account checks automatically apply to OTT. |
| Reactive firewall | Spring Framework HttpMethod.valueOf normalizes method casing, so StrictServerWebExchangeFirewall no longer rejects non-canonical-case methods such as lowercase get as a distinct method. | Review custom ServerExchangeRejectedHandler logic; it is no longer invoked for this case. Test canonical and non-canonical method input through the reactive stack. |
| Reactive OAuth2 resource server | authenticationSuccessHandler is added to the Reactive Resource Server DSL. | Review custom success handling, saved-request/redirect behavior and reactive security-chain order. |
| Opaque-token introspection | RestClientOpaqueTokenIntrospector and SpringOpaqueTokenIntrospector now set Content-Type to application/x-www-form-urlencoded; request-body customization is available through setRequestBodyCustomizer. | Check introspection server expectations and custom request bodies; update wiremock/contract tests for the Content-Type. |

The 7.2 migration index retains the Security 7 migration path and Jackson 3 guidance. Do not mistake the short 7.2 What's New list for a complete Security 7 migration guide: complete the major 7.0 migration first, then apply 7.2-specific changes.

## 10. Source-verified Spring Data 2026.1 changes

**Managed version:** 2026.1.1 in the Boot 4.2.1 BOM.  
**Official source:** https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.1-Release-Notes

| Module | Change | Project review / validation |
|---|---|---|
| Spring Data JPA | @Query name/countName references to missing named queries now consistently fail repository initialization with QueryCreationException; previously some missing named queries silently fell back to derived queries. | Verify every named query and count query exists; test application startup and repository initialization. Remove an incorrect countName to use documented derived-count behavior. |
| Spring Data JPA / Hibernate | The train supports Hibernate 8 through JPA 4.0. | Treat this as a provider capability, not an automatic provider override. Verify the exact Hibernate/JPA version selected by Boot's BOM and test provider-specific behavior. |
| Spring Data Redis | Redis JSON support and JedisClusterConnection migration to UnifiedJedis. | Review custom Redis connection and JSON serialization configuration; test cluster operations and transaction/pipeline semantics. |
| Redis listener endpoints | SubscriptionListener callbacks are forwarded to beans implementing SubscriptionListener for topics declared through @RedisListener. | Review duplicate event handling and listener lifecycle; test subscription/unsubscription and callback delivery. |

The 2026.1 release train includes Commons/JPA/Relational/Redis 4.2, MongoDB 5.2, Neo4j 8.2, Elasticsearch 6.2 and related store-module versions. Check the exact module used by the application.

## 11. Source-verified Spring Batch 6.1 changes

**Managed version:** 6.1.1 in the Boot 4.2.1 BOM.  
**Official sources:**
- https://docs.spring.io/spring-batch/reference/6.1/whatsnew.html
- https://spring.io/blog/2026/11/19/spring-batch-6-1-0-available-now

| Area | Change | Project review / validation |
|---|---|---|
| Dependencies | Batch 6.1 aligns with Spring Framework 7.1, Spring Integration 7.2 and Spring AMQP 4.2. | Check any direct overrides and ensure the full portfolio is aligned with Boot 4.2.1. |
| Async processing | AsyncItemProcessor, AsyncItemWriter and ChunkTaskExecutorItemWriter move from spring-batch-integration to spring-batch-core; old integration-package classes remain deprecated subclasses. | Update imports/dependencies and remove unnecessary spring-batch-integration if no other integration is used. Test async execution and chunk boundaries. |
| Builder type safety | Return types change for selected FlatFileItemReaderBuilder, FlatFileItemWriterBuilder and JdbcBatchItemWriterBuilder methods such as targetType, fieldSetMapper, delimited/formatted and columnMapped/beanMapped. | Source/binary incompatible when code stores the intermediate return value in the concrete builder type. Update typed variables and recompile; fluent chains usually need only recompilation. |
| Avro | Reflection-based Avro reader/writer now require trusted item classes for SpecificRecord or plain Java item types. | Add only the intended trusted classes; test native/JVM serialization and reject unexpected types. |
| JSON line mapping | JsonLineMapper becomes agnostic to the JSON library and its raw type changes. | Update assignments and generic signatures; test mapping with the selected JSON implementation. |
| JDBC repository | JDBC DAOs migrate to JdbcClient. | Review custom DAO subclasses, SQL customization and transaction handling. |
| Job parameters | New @JobParameter annotation for injecting job parameters. | Review parameter conversion and binding where custom job components are used. |
| New readers | PageableItemReader and ResourcesItemReaderBuilder/location patterns are added. | Validate paging order, restartability and resource ordering; do not assume all readers have identical restart semantics. |
| Writer flushing | RepositoryItemWriter gains flushing support. | Test flush boundaries, transaction behavior and write throughput. |

The Batch 6.1 release notes identify source/binary breaking changes in builder signatures, Avro trust configuration and JsonLineMapper raw types. Compile and test these paths explicitly; a passing Boot application build alone does not exercise job restartability or metadata compatibility.

## 12. Source-verified Spring AMQP 4.2 and Boot starter alignment

**Managed version:** Spring AMQP 4.2.1 in the Boot 4.2.1 BOM.  
**Official sources:**
- https://docs.spring.io/spring-amqp/reference/appendix/previous-whats-new/changes-in-4-2-since-4-1.html
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes

The protocol/starter split is a migration-breaking change:

| Intended protocol/client | Boot 4.2 starter | Notes |
|---|---|---|
| Generic AMQP 1.0 | spring-boot-starter-amqp | Uses the generic AMQP 1.0 client. |
| RabbitMQ AMQP 0-9-1 | spring-boot-starter-rabbitmq | Replaces the old use of spring-boot-starter-amqp for RabbitMQ 0-9-1. |
| RabbitMQ-specific AMQP 1.0 | spring-boot-starter-amqp-rabbitmq | Use when RabbitMQ-specific AMQP 1.0 client APIs are required. |

Boot classes move from org.springframework.boot.amqp to org.springframework.boot.rabbitmq. The spring.rabbitmq.* properties remain for AMQP 0-9-1; RabbitMQ AMQP 1.0 uses spring.amqp.rabbitmq.*. RabbitMQ AMQP 1.0 username/password have no default; absent credentials can result in anonymous authentication. Do not assume the previous guest credential behavior.

Validation:
- Inspect resolved starters and client libraries; ensure the selected protocol is explicit.
- Test connection authentication, TLS, listener acknowledgement, retry, topology recovery and health indicators against the actual broker.
- Test each protocol separately; dependency resolution does not prove broker protocol compatibility.

## 13. Source-verified Spring Kafka 4.2 changes

**Managed version:** 4.2.1 in the Boot 4.2.1 BOM.  
**Official source:** https://docs.spring.io/spring-kafka/reference/4.2/whats-new.html

| Area | Change | Project review / validation |
|---|---|---|
| Kafka client/test runtime | Requires kafka-clients 4.4.0. spring-kafka-test adds Kafka test fixtures and BouncyCastle transitively; legacy BouncyCastle artifacts or bc-fips may cause duplicate classes. | Inspect test dependency tree and exclude/align legacy BC artifacts; verify test provider registration. |
| Container lifecycle metrics | Start/stop counters added; ShareKafkaMessageListenerContainer receives them starting in 4.2.1. | Update dashboards and meter assertions; avoid assuming 4.2.0 already has share-container counters. |
| KafkaAdmin | AbstractKafkaListenerContainerFactory.setKafkaAdmin applies a configured KafkaAdmin to every container for cluster ID observation. | Review admin client IDs, SSL, auth, timeouts and template/listener admin separation. |
| Async listener shutdown | awaitAsyncResultsOnStop binds CompletableFuture/Mono/suspend results to container shutdown; false by default. When enabled, outstanding results wait within shutdownTimeout; remaining results are cancelled and redelivered. | Test slow listeners, shutdown timeout, offset commits and redelivery. |
| Partition retry state | CommonErrorHandler.clearThreadStateFor(Collection<TopicPartition>) supports partition-scoped state clearing. | Update custom handlers with per-partition state; test healthy batches do not reset another partition's retry counter. |
| Recovery failure bound | setMaxRecoveryFailures(int) limits repeated recovery failures; default is unlimited. At the limit, the record is logged and treated as recovered so the consumer advances. | Use carefully: setting a limit can advance past a record whose dead-letter/recovery action still fails. Test and alert on recovery failures. |
| Batch dead-letter publishing | DeadLetterPublishingRecoverer checks destination partition existence for batch recovery; subclasses overriding only the two-argument accept method may no longer be invoked on these paths. | Override the three-argument accept method where required; test missing DLT partitions and batch recovery. |
| Delivery attempt header | CommonDelegatingErrorHandler supports KafkaHeaders.DELIVERY_ATTEMPT when the default/delegate handler supports it. | Test the header with each delegate combination. |
| Leader epoch | Committed offsets include leader epoch; with auto.offset.reset=none, truncated logs can produce LogTruncationException instead of silent resume. | Review offset-reset policy and custom OffsetAndMetadataProvider implementations. |
| Observation tags | Batch listeners use observation-based meter tags aligned with non-batch listeners; missing optional tags use none. | Update dashboards/PromQL/recording rules; tag sets and names change for batch listener metrics. |
| Share consumers | Client instance IDs, automatic lock renewal in EXPLICIT mode and RecordMessageConverter support are added. | Test concurrency, lock renewal, dispatch thread behavior, message conversion and acknowledgement semantics. |

## 14. Source-verified Spring Integration 7.2 changes

**Managed version:** 7.2.1 in the Boot 4.2.1 BOM.  
**Official source:** https://docs.spring.io/spring-integration/reference/7.2/whats-new.html

| Area | Change | Project review / validation |
|---|---|---|
| MQTT client | Paho-based spring-integration-mqtt is deprecated for removal in favor of a new HiveMQ client module. | Plan the client/module migration; verify MQTT v3/v5, TLS, reconnect, QoS and broker compatibility. |
| MQTT v5 headers | Inbound user properties are no longer mapped by default; explicit patterns are required to opt in. | Configure only required application header names and test inbound/outbound mapping. |
| Java deserialization | AllowListDeserializingConverter now defaults to framework/JDK types rather than all classes; custom classes must be explicitly trusted with addAllowedPatterns. | Add a narrow allow-list and test legitimate payloads plus rejection of untrusted classes. |
| Error messages | DefaultErrorMessageStrategy preserves original headers when building ErrorMessage. | Review error-channel routing and tests that expected reduced headers; check for sensitive-header propagation. |
| AMQP delayed messages | x-opt-delivery-time is mapped by DefaultAmqpHeaderMapper; delay/delayExpression options are deprecated for removal; AMQP delay headers are no longer mapped by default. | Review delayed-exchange plugin usage and explicitly map required delay headers. |
| JDBC/Derby | PostgreSQL DefaultLockRepository adds ON CONFLICT DO NOTHING; Derby store/query-provider artifacts are deprecated for removal. | Validate custom lock SQL and plan away from Derby where used. |
| HTTP clients | RestTemplate-based HTTP outbound gateway/channel-adapter configuration is deprecated in favor of RestClient, with additional error-handling options. | Migrate endpoint attributes, Java DSL and constructors; test response status mapping, retries, proxy, timeout and body conversion. |
| FTP | FTP session factories can use SOCKS/HTTP proxy; FtpHttpProxySessionFactory supports credentialed HTTP proxy tunneling. | Validate proxy authentication and passive/active data-channel behavior. |
| JMS | A JMS MessageConverter returning null for an empty payload now causes MessageConversionException; DefaultJmsHeaderMapper supports outbound header-name patterns. | Update converters that returned null and explicitly configure outbound header mapping. |

**Evidence boundary:** All eleven portfolio release/migration checks in the 4.0→4.1 and 4.1→4.2 route are now supported by official release notes or migration references. They remain curated migration summaries, not exhaustive public API signature diffs or application-specific compatibility certifications.
