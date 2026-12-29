# Spring Boot 4.0 → 4.1 ecosystem compatibility notes

**Snapshot date:** 2026-12-29  
**Exact BOM comparison:** Spring Boot 4.0.11 → 4.1.4.  
**Sources:** official Spring Boot 4.1 release notes and Spring portfolio release references.

## 1. Version alignment from the Boot BOM

| Ecosystem | Boot 4.0.11 | Boot 4.1.4 | Migration significance |
|---|---:|---:|---|
| Spring Framework | 7.0.12 | 7.0.12 | Same Framework patch in the selected BOMs. |
| Spring Security | 7.0.10 | 7.1.4 | Security minor upgrade; review Security 7.1 release notes and tests. |
| Spring Data BOM | 2025.1.10 | 2026.0.4 | Major portfolio train change. |
| Spring Batch | 6.0.7 | 6.0.7 | Same Batch version; Boot 4.1 adds MongoDB Batch integration. |
| Spring AMQP | 4.0.8 | 4.1.4 | Minor upgrade; new generic AMQP 1.0 client module. |
| Spring Kafka | 4.0.10 | 4.1.4 | Minor upgrade; new listener acknowledgement and share-consumer features. |
| Spring Integration | 7.0.9 | 7.1.4 | Minor upgrade; CloudEvents and gRPC modules. |
| Spring GraphQL | 2.0.8 | 2.0.8 | Same managed version in these BOMs. |
| Spring HATEOAS | 3.0.7 | 3.1.4 | Minor upgrade. |
| Spring LDAP | 4.0.8 | 4.1.4 | Minor upgrade. |
| Spring Session | 4.0.6 | 4.1.2 | Minor upgrade. |
| Micrometer | 1.16.10 | 1.17.4 | Metrics API/registry generation change. |
| Micrometer Tracing | 1.6.10 | 1.7.4 | Tracing API/exporter generation change. |
| Reactor BOM | 2025.0.10 | 2025.0.10 | Same managed Reactor train. |
| Hibernate ORM | 7.2.26.Final | 7.4.18.Final | ORM provider minor upgrade. |
| Hibernate Validator | 9.0.3.Final | 9.1.6.Final | Validation provider minor upgrade. |
| Jackson 3 | 3.1.9 | 3.1.9 | Same Jackson 3 patch in the selected BOMs. |
| Kafka client | 4.1.2 | 4.2.2 | Client minor upgrade; review broker/client protocol compatibility. |
| Rabbit AMQP client | 5.27.1 | 5.37.1 | Client minor upgrade. |
| Kotlin | 2.2.21 | 2.3.21 | Kotlin compiler/library generation change. |
| Kotlin serialization | 1.9.0 | 1.11.0 | Serialization plugin/runtime alignment. |
| Tomcat | 11.0.30 | 11.0.30 | Same managed version. |
| Jetty | 12.1.16 | 12.1.16 | Same managed version. |
| Netty | 4.2.22.Final | 4.2.22.Final | Same managed version. |
| Testcontainers | 2.0.5 | 2.0.5 | Same managed version. |

The exact complete managed-coordinate and property comparison is in bom-diff-4-0-11-to-4-1-4.md. Do not override these versions manually unless a documented compatibility need requires it.

## 2. Spring Data 2026.0

**Official source:** https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes

- Review the Spring Data 2026.0 release notes for Commons and each store module actually used; the 2025.1 → 2026.0 transition is not only a Boot BOM update.
- Spring Data Commons adds type-safe property-path support and changes projection discovery: @ProjectedPayload-based projections require explicit opt-in in the relevant configuration.
- Spring Data JPA adds query capabilities and changes query/criteria internals; review custom query enhancers and derived query behavior.
- Spring Data Redis adds annotation-driven pub/sub listeners, compare-and-set operations and cache/flush controls. Check Boot's new Redis listener auto-configuration and avoid duplicate listener-container configuration.
- Spring Data JDBC/R2DBC and MongoDB changes must be reviewed separately when used. Check mapping, identifier quoting, converters, transaction semantics and stored data compatibility.
- Test repository methods, projections, sorting, pagination, query parsing, custom converters and store-specific integration tests.

## 3. Spring Kafka 4.1

**Official source:** https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html

- @KafkaListener gains an ackMode attribute for listener-specific acknowledgement behavior. Review listener container factory defaults and method-level overrides.
- Share consumer support adds share-consumer acknowledgement and error-handling APIs, including ShareAckMode and ShareAcknowledgment renewal.
- Retry-topic configuration gains new strategy options; review custom RetryTopicConfigurationBuilder behavior.
- Kafka Streams adds native dead-letter queue support and updated error handling.
- Review async commits, consumer rebalance protocol, group configuration and FailedBatchProcessor BackOffFunction customizations.
- Kafka client moves from 4.1.2 to 4.2.2 in the selected Boot BOM. Validate broker compatibility and test KRaft-based environments.

## 4. Spring AMQP 4.1

**Official source:** https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html

- Adds a generic AMQP 1.0 client module (spring-amqp-client) for applications that use AMQP 1.0 without RabbitMQ-specific client APIs.
- Boot 4.1 also adds RabbitMQ Streams SSL bundle and service-connection support. Distinguish the generic AMQP 1.0 client from RabbitMQ Streams and the RabbitMQ AMQP 0-9-1 client.
- Review listener container, retry, connection-factory, SSL and message-converter customizations against the 4.1 reference.
- Rabbit client changes from 5.27.1 to 5.37.1 in the selected Boot BOM. Validate authentication, TLS, topology recovery and broker/client compatibility.

## 5. Spring Integration 7.1

**Official source:** https://docs.spring.io/spring-integration/reference/7.1/whats-new.html

- Adds dedicated CloudEvents and gRPC modules.
- Review module coordinates and direct API imports when using those integrations.
- Existing Spring Integration 7.0 migration work still applies: Spring Retry replacement with Framework Core Retry, Jackson 3 transition, JDBC message-store schema migration and JSpecify null-safety.
- The Spring Integration version moves from 7.0.9 to 7.1.4 in the selected Boot BOM. Re-run endpoint, channel, message-store, remote-file, MQTT and transaction tests for the modules actually used.

## 6. Spring Security 7.1

**Official source:** https://docs.spring.io/spring-security/reference/7.1/migration/

- Boot 4.1 manages Spring Security 7.1.4 instead of 7.0.10.
- Apply the Security 7 migration guidance used for the Boot 4.0 stage, then review the 7.1-specific release notes and migration notes.
- Re-test servlet and reactive filter chains, authorization rules, method security, OAuth2/OIDC, resource-server JWT claim mapping, SAML2, LDAP, CSRF, CORS and session behavior.
- Do not assume a successful compile proves security behavior is unchanged. Validate access-denied and unauthenticated paths explicitly.

## 7. Spring gRPC 1.1

Boot 4.1 introduces Boot-managed gRPC starters and test support. Use the dedicated spring-grpc-1-0-to-1-1.md reference for starter coordinates, client/server property restructuring, explicit @ImportGrpcClients scanning, servlet HTTP/2 setup, test annotation renames and health/SSL changes.

Patch-specific behavior: Boot 4.1.4 no longer enables server reflection by default. Set spring.grpc.server.reflection.enabled=true if reflection is required.

## 8. Spring Cloud compatibility

**Official source:** https://spring.io/projects/spring-cloud

The Spring Cloud compatibility table lists the 2025.1.x release train for Boot 4.0.x and Boot 4.1.x starting with 2025.1.2. Use the latest compatible service release of that train for the chosen Boot patch. Do not select a Cloud release train based only on its date or major number.

## 9. Validation checklist

- [ ] Spring Security 7.1 filter chains and OAuth2/JWT behavior are regression-tested.
- [ ] Spring Data 2026.0 repository queries, projections and store-specific mappings are tested.
- [ ] Spring Kafka 4.1 listener acknowledgement and share-consumer behavior are reviewed.
- [ ] AMQP 1.0 vs RabbitMQ-specific clients are distinguished; Rabbit Streams SSL is tested if used.
- [ ] Spring Integration 7.1 module dependencies and existing retry/JDBC schema migrations are validated.
- [ ] Spring gRPC 1.1 starter/property/test changes are complete; reflection is explicitly configured if required.
- [ ] Micrometer 1.17 metrics/tracing and OpenTelemetry exporters are checked for duplicate instrumentation.
- [ ] Hibernate 7.4 and Kotlin 2.3 changes are compatible with the application.
- [ ] Spring Cloud train matches Boot 4.1.x.
- [ ] All relevant integration tests run against production-like brokers, databases and identity providers.

## 10. Evidence limitations

- **SOURCE-VERIFIED:** exact managed versions are from the published Boot 4.0.11 and 4.1.4 BOMs; project change summaries are from official Spring portfolio references retrieved 2026-12-29.
- **NOT-YET-VERIFIED:** every API-level change in Spring Security 7.1, Spring Data 2026.0, Kafka 4.1, AMQP 4.1 and Integration 7.1. Read the exact project's migration guide for each integration present.
- **IMPLEMENTATION-VALIDATED:** no application code or live broker/database migration is claimed.

## 11. Official sources

- Spring Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Data 2026.0 Release Notes: https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes
- Spring Kafka 4.1 What's New: https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html
- Spring AMQP 4.1 What's New: https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html
- Spring Integration 7.1 What's New: https://docs.spring.io/spring-integration/reference/7.1/whats-new.html
- Spring Security 7.1 Migration: https://docs.spring.io/spring-security/reference/7.1/migration/
- Spring Cloud compatibility: https://spring.io/projects/spring-cloud


## 12. Source-verified Spring Security 7.1 changes

**Managed version:** 7.1.4 in the Boot 4.1.4 BOM.  
**Official sources:**  
- https://docs.spring.io/spring-security/reference/7.1/whats-new.html
- https://docs.spring.io/spring-security/reference/7.1/migration/index.html

The 7.1 What's New page adds the following migration-relevant capabilities:

| Area | Change | Project review / validation |
|---|---|---|
| IP-based authorization | New InetAddressMatcher. | Review IP-based request matching and trusted-proxy address handling; test IPv4/IPv6, CIDR/range and spoofed forwarded addresses as relevant. |
| Composable MFA | AllRequiredFactorsAuthorizationManager.anyOf and ConditionalAuthorizationManager. | Review factor-composition logic and access rules; test each allowed factor combination and denied incomplete combinations. |
| Programmatic MFA | when and withWhen conditions for AuthorizationManagerFactories.multiFactor(). | Verify the condition order and factor authorities in existing custom authorization managers. |
| WebAuthn/MFA | MultiFactorCondition.WEBAUTHN_REGISTERED for conditionally requiring MFA for registered WebAuthn users. | Test registered and unregistered users, enrollment transitions and fallback authentication. |
| CORS preflight | PreFlightRequestFilter support. | Review filter-chain ordering; verify OPTIONS preflight requests do not require credentials but actual requests remain protected. |
| OAuth2 opaque token | RestClientOpaqueTokenIntrospector added. | Replace custom RestTemplate-based introspection only after validating endpoint URI, client authentication, timeouts, error handling and response mapping. |
| WWW-Authenticate | charset is included in the WWW-Authenticate header. | Update exact-header tests and any clients/proxies that compare the full header string. |
| WebAuthn events | Authentication event publishing added for WebAuthn. | Review audit/event listeners and ensure event handling is idempotent and does not leak credential details. |

The 7.1 migration index points to the Security 7 migration path, including the Jackson 2 → Jackson 3 transition. It instructs applications to start from the latest compatible Boot 4.0 patch before the Security 7 update. For Boot 4.1, use the 7.1 patch managed by the Boot BOM and re-check servlet/reactive feature-specific migration sections.

## 13. Source-verified Spring Data 2026.0 changes

**Managed version:** 2026.0.4 in the Boot 4.1.4 BOM.  
**Official source:** https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes

| Module | Change | Project review / validation |
|---|---|---|
| Data Commons | Type-safe PropertyPath and PropertyReference APIs. | Prefer method references for new property-path code; compile custom sort/query builders and Kotlin property references. |
| Projection discovery | Projection parameter types require explicit @ProjectedPayload opt-in; the release train initially logs non-annotated usage to ease migration. | Annotate projection interfaces/types or the parameter as documented; run controller and projection integration tests. Do not depend on the temporary warning after the next train. |
| JDBC/R2DBC | Aggregate-root upsert can use one dialect-specific statement when the root identifier is already known. | Test each production dialect. Optimistic locking via @Version is not applied to this upsert path; do not use it where version checks are required. SQL Server may require IDENTITY_INSERT. |
| MongoDB | MongoOperations.bulkWrite supports mixed insert/update/delete operations across multiple collections on MongoDB 8.0+, or one collection on older server versions. | Gate multi-collection use on MongoDB server version and test ordered/unordered semantics and partial failures. |
| Redis | Annotation-driven Pub/Sub listener endpoints and compare-and-set operations for SET/DEL are added. | Review listener-container auto-configuration to avoid duplicate containers; test subscription lifecycle and atomic compare/update behavior. |
| Redis cache | Option to use FLUSHDB for RedisCacheManager.resetCaches(). | Check Redis ACL permissions and whether cache reset is allowed to clear the entire logical database; prefer targeted deletion where required. |
| Jedis | Spring Data Redis uses UnifiedJedis, RedisClient and RedisClusterClient by default instead of older Jedis/JedisCluster types. | Update constructors and custom connection-factory code. UnifiedJedis manages pool state, transactions and pipelines internally; test connection lifecycle, transaction and pipeline behavior. |

The release train contains store-specific module versions (Commons 4.1, JPA/Relational/Redis 4.1, MongoDB 5.1, Neo4j 8.1, Elasticsearch 6.1 and related modules). Review only the modules the application actually uses, but do not treat the train as a single API surface.

## 14. Source-verified Spring AMQP 4.1 changes

**Managed version:** 4.1.4 in the Boot 4.1.4 BOM.  
**Official source:** https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html

Spring AMQP 4.1 adds the generic AMQP 1.0 client module, spring-amqp-client, for applications using AMQP 1.0 without RabbitMQ-specific APIs. This is distinct from RabbitMQ AMQP 0-9-1 and the RabbitMQ-specific AMQP 1.0 client. Boot 4.1's managed RabbitMQ Streams support and SSL-bundle integration are separate again.

Validation:
- Confirm protocol and client implementation from the broker/application configuration, not merely the dependency name.
- Test connection authentication, TLS/SSL bundles, connection recovery, listener acknowledgement, retry and message conversion.
- Ensure only the intended client module is present; do not mix generic AMQP 1.0 and RabbitMQ-specific client APIs accidentally.

## 15. Source-verified Spring Kafka 4.1 changes

**Managed version:** 4.1.4 in the Boot 4.1.4 BOM.  
**Official source:** https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html

| Area | Change | Project review / validation |
|---|---|---|
| Listener acknowledgement | @KafkaListener gains listener-level ackMode, with SpEL/property placeholder support. | Test per-listener overrides against the container factory's default and verify commit timing. |
| Share consumers | Boolean explicit-share-ack setting is replaced by ShareAckMode (EXPLICIT, MANUAL, IMPLICIT); old method remains deprecated. | Migrate custom configuration and test acknowledgement, lock renewal and recovery paths. |
| Share consumer commits | syncShareCommits controls sync vs async acknowledgement commits; sync is default. | Test throughput vs durability expectations and shutdown behavior before opting into async commits. |
| Share consumer recovery | Poll-level and listener-level error handling can ACCEPT, RELEASE or REJECT. | Test corrupt/undeserializable records and custom recoverer decisions. |
| Lifecycle | Share-consumer stopping, stopped and failed-to-start events are published. | Update lifecycle listeners and ensure event handling is idempotent. |
| Retry topics | sameIntervalTopicReuseStrategy default changes to SINGLE_TOPIC. | Review topic naming, retry-topic provisioning, retention and consumer-group behavior. |
| Kafka Streams | Native DLQ handlers and group-protocol configuration are added. | Test dead-letter destination resolution, exception handlers and broker support for the selected protocol. |
| Batch error handling | FailedBatchProcessor adds BackOffFunction and reset-state controls; resetStateOnExceptionChange defaults false for batch processing. | Set true only if matching FailedRecordProcessor behavior is intended; test exception classification and retry state. |
| KafkaAdmin | clusterIdRetryInterval defaults to five minutes after a failed cluster-id lookup. | Set Duration.ZERO only when the old every-call retry behavior is deliberately required; test startup when the broker is unavailable. |

## 16. Source-verified Spring Integration 7.1 changes

**Managed version:** 7.1.4 in the Boot 4.1.4 BOM.  
**Official source:** https://docs.spring.io/spring-integration/reference/7.1/whats-new.html

| Area | Change | Project review / validation |
|---|---|---|
| CloudEvents | New CloudEvents support. | Check module coordinates and payload/header mapping for the CloudEvents version in use. |
| gRPC | New spring-integration-grpc module. | Review generated stubs, channel lifecycle, TLS and error mapping. |
| Transformer | MessageTransformingHandler.requiresReply cannot be modified; setRequiresReply throws UnsupportedOperationException. | Remove runtime mutation of this flag and test transformer output/reply behavior. |
| Test utilities | TestUtils.getPropertyValue with Class argument is deprecated; generic return type is added to the Object overload. | Update tests and helper wrappers to avoid raw casts. |
| Redis | RedisMessageStore removal uses GETDEL rather than GET + UNLINK by default on Redis 6.2+. A Redis Java DSL factory is added. | Verify Redis server version and ACL command permissions; test atomic removal and message-store cleanup. |
| HTTP | RestTemplate-based outbound endpoint configuration is deprecated in favor of RestClient. | Plan a RestClient migration and re-test timeouts, proxy, error handling and message mapping. |
| MQTT v5 | Custom converter invocation order changes to align with Spring Messaging converter contract. | Update custom converters that relied on the reversed method-call order and test inbound/outbound mapping. |

**Evidence boundary:** These are official release-note changes and migration checks, not an exhaustive Javadoc/API diff or a claim that the application's custom integrations have been validated.
