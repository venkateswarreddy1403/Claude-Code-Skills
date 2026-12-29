# Spring Boot 4.2.x patch-release notes

**Patch range reviewed:** 4.2.0 → 4.2.1  
**Snapshot date:** 2026-12-29

## 4.2.1 — published 2026-12-17

**Official release:** https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1

### Migration-sensitive changes

- gRPC server reflection is no longer enabled by default. Set spring.grpc.server.reflection.enabled=true if the application needs reflection.
- gRPC inbound message and metadata maximum-size properties accept -1 for unlimited.
- SSL key-store password is now applied correctly to PEM-created key stores.
- Named gRPC channels using in-process targets are fixed.
- Java Util Logging no longer corrupts non-ASCII logging.file.path values.
- Config-tree values and buildpack Docker values are decoded with the correct charset.
- MongoDB connection strings now avoid empty options and encode database names correctly.
- Properties migrator handles additional properties renamed in Boot 4.
- Configuration processor excludes static fields correctly when processing Lombok annotations.
- Couchbase templates respect a user-defined TranslationService.
- MessageSource auto-configuration handles list syntax and context classloaders correctly.
- Jetty max-connections configuration works for reactive Jetty and SSL.
- Docker Compose JDBC URL database names and AMQP 1.0 URI values are encoded/decoded correctly.
- OAuth2 client properties remain available with a user-defined ReactiveClientRegistrationRepository.
- EntityManagerFactoryBuilder uses the DataSource passed to it for Hibernate auto-commit handling.

### Dependency updates

The 4.2.1 release updates, among others:
- Spring Framework 7.1.1
- Spring Security 7.2.1
- Spring Data 2026.1.1
- Spring Batch 6.1.1
- Spring AMQP 4.2.1
- Spring Kafka 4.2.1
- Spring Integration 7.2.1
- Spring GraphQL 2.1.1
- Spring LDAP 4.2.1
- Hibernate 7.4.18.Final
- Jackson 2.21.9 and Jackson 3.1.9
- Micrometer 1.18.1 and Micrometer Tracing 1.8.1
- Reactor 2026.0.1
- Kafka client 4.4.0
- Netty 4.2.22.Final
- Jetty 12.1.16
- jOOQ 3.21.10
- Native Build Tools 1.1.21

Use bom-diff-4-1-4-to-4-2-1.md for the complete managed dependency delta.

### Security advisories addressed in 4.2.1

The official Spring Boot 4.2.1 announcement dated 2026-12-17 lists these CVEs as addressed:

| CVE | Affected area | Migration/security action |
|---|---|---|
| CVE-2026-59463 | Anonymous WebFlux Actuator request could expose values under `when-authorized` | Review Actuator endpoint exposure and authorization configuration; upgrade to a fixed patch. |
| CVE-2026-59464 | Spring Boot Cloud Foundry JWT header allowed unauthenticated log injection | Review Cloud Foundry deployment and JWT/header processing; upgrade to a fixed patch. |
| CVE-2026-59465 | Servlet-based gRPC matcher could leak state across application contexts and disable CSRF for a non-gRPC endpoint at the same path in another context | Review servlet gRPC security matchers, context paths and CSRF rules; test multi-context deployments. |
| CVE-2026-59466 | Spring Session cookie could lack the Secure flag when deployed as a WAR | Review WAR deployments, session cookie settings and HTTPS termination; verify Secure is present in the emitted cookie. |

These are release-announcement summaries, not full vulnerability advisories. For each CVE, inspect the linked official advisory for affected versions, severity, exploit preconditions and any workaround before assessing exposure.

Official announcement: https://spring.io/blog/2026/12/17/spring-boot-4-2-1-available-now/

### Additional 4.2.1 fixes requiring targeted regression tests

The official v4.2.1 GitHub release record lists the following additional fixes. These are not all new migration instructions; include the tests only when the corresponding feature is used.

| Area | Fix recorded in v4.2.1 | Suggested regression test |
|---|---|---|
| In-memory HTTP exchange repository | Reversing an active repository no longer leaves existing entries in the old order | Verify actuator HTTP exchange ordering if the repository is used. |
| Property loading | Escaped property keys with whitespace are handled correctly | Test escaped keys in properties/config-tree inputs. |
| Stack traces | Standard stack trace printer no longer truncates at certain length boundaries | Test long exception output in log/diagnostic pipelines. |
| Couchbase | Auto-configured templates honor a user-defined TranslationService | Verify custom translation/conversion behavior. |
| MessageSource | List syntax for spring.messages.basename no longer incorrectly causes auto-configuration to back off; context-classloader behavior corrected | Test multiple message bundles and application/test classloaders. |
| JPA/Hibernate | EntityManagerFactoryBuilder uses the DataSource passed to it for auto-commit handling rather than always the primary DataSource | Test multiple DataSources and transaction/DDL behavior. |
| OAuth2 client | OAuth2ClientProperties remain available when a custom ReactiveClientRegistrationRepository is supplied | Test custom reactive registration repository plus property-based client configuration. |
| Properties migrator | Additional Boot 4 renamed properties are now migrated | Re-run migration diagnostics; remove temporary migrator after resolving all findings. |
| OpenTelemetry | A timeout of zero no longer causes a long-overflow ArithmeticException | Test zero timeout semantics and exporter startup. |
| Binding restrictions | Bindable.withAnnotations preserves bind restrictions | Test configuration binding with validation/allowed-field constraints. |
| Maven plugin | StopMojo closes the file resource after reading the password | Check plugin execution in CI and credential-file lifecycle. |
| Jetty | server.jetty.max-connections applies to reactive Jetty and SSL | Test connection cap with the actual server mode and TLS. |
| Resource chain | A custom ResourceHandlerRegistrationCustomizer no longer creates a NoUniqueBeanDefinitionException with an auto-configured resource chain | Test custom resource handler plus resource chain startup. |
| MongoDB | Database names are encoded correctly in connection strings and empty options are avoided | Test database names containing reserved characters and URI option combinations. |
| Docker Compose | Port mapping selection handles multiple protocols; MySQL and ClickHouse database names in JDBC URLs are encoded | Test compose services with multiple protocols and special characters in database names. |
| AMQP 1.0 | URI values are decoded when no port is specified | Test AMQP 1.0 connection URI parsing with omitted port and escaped values. |
| Caffeine | Async cache mode uses an AsyncCacheLoader bean | Test async cache wiring and loader invocation. |
| OAuth/observability | OpenTelemetry exporter timeout and user-defined reactive registration repository scenarios are fixed | Run focused startup and integration tests with the project's actual beans. |

Official issue-level release record: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1

## Required patch validation

- [ ] Explicitly enable gRPC reflection if required.
- [ ] Review gRPC inbound size limits; -1 means unlimited.
- [ ] Test gRPC named in-process channels.
- [ ] Test PEM SSL bundle passwords and LDAP/gRPC SSL.
- [ ] Test config-tree and environment values containing non-ASCII characters.
- [ ] Test MongoDB URI/database names containing reserved characters.
- [ ] Re-run the properties migrator and verify that no renamed Boot 4 properties remain.
- [ ] Test Couchbase custom TranslationService and MessageSource configuration.
- [ ] Verify Jetty max-connections for reactive and SSL configurations.
- [ ] Re-run Docker Compose database and AMQP 1.0 integration tests.

## Evidence limitation

This file summarizes migration-sensitive items from the 4.2.1 release notes. It is not a full issue-by-issue or CVE inventory. Review the exact release page and official security advisories for the selected deployment patch.

## Security advisory detail: affected and fixed versions

The following affected ranges and fixed OSS versions were checked against the individual official Spring advisories on 2026-12-29. Enterprise-only backports are shown separately and must not be assumed available to OSS users.

| CVE | Severity | Affected Boot versions relevant to this route | OSS fixed version | Enterprise-only backport | Preconditions / migration check |
|---|---|---|---|---|---|
| CVE-2026-59463 | Medium | 4.2.0; 4.1.0–4.1.3; 4.0.0–4.0.10; 3.5.0–3.5.18 | 4.2.1, 4.1.4, 4.0.11; 3.5.19 for 3.5 branch | 4.2.0.1, 4.1.3.1, 4.0.10.1 | WebFlux app, custom security enabling anonymous authentication, Actuator endpoint configured to expose data when authorized without role restrictions. Verify anonymous responses do not expose protected values. |
| CVE-2026-59464 | Medium | 4.2.0; 4.1.0–4.1.3; 4.0.0–4.0.10; 3.5.0–3.5.18 | 4.2.1, 4.1.4, 4.0.11; 3.5.19 for 3.5 branch | 4.2.0.1, 4.1.3.1, 4.0.10.1 | Only when running on Cloud Foundry; unauthenticated request to cloudfoundryapplication/ can cause log injection. Check deployment platform and review relevant servlet/reactive security-interceptor logging if immediate upgrade is blocked. |
| CVE-2026-59465 | Low | 4.2.0; 4.1.0–4.1.3 | 4.2.1, 4.1.4 | 4.2.0.1, 4.1.3.1 | Servlet application using gRPC with multiple application contexts; matcher state can disable CSRF too broadly for matching paths. Test context-path isolation and CSRF on non-gRPC endpoints. Not listed as affecting 4.0.x or 3.5.x. |
| CVE-2026-59466 | Medium | 4.2.0; 4.1.0–4.1.3; 4.0.1–4.0.10 | 4.2.1, 4.1.4, 4.0.11 | 4.2.0.1, 4.1.3.1, 4.0.10.1 | WAR deployment to an external Servlet container with Spring Session. Verify emitted session cookies carry Secure under HTTPS. |

**Official advisory sources:**
- CVE-2026-59463: https://spring.io/security/cve-2026-59463/
- CVE-2026-59464: https://spring.io/security/cve-2026-59464/
- CVE-2026-59465: https://spring.io/security/cve-2026-59465/
- CVE-2026-59466: https://spring.io/security/cve-2026-59466/

**Important:** The route's selected patches (3.5.16 and 4.0.11/4.1.4/4.2.1) are at or beyond the relevant OSS fixed versions for these four Boot CVEs. This does not establish that an application is secure: inspect transitive Spring components, deployment mode, custom security and third-party dependencies, and check for later advisories.

## Spring Kafka CVE-2026-59498 — individual advisory review

**Severity:** LOW  
**Published:** 2026-12-17  
**Affected Spring for Apache Kafka versions:** 4.2.0; 4.1.0–4.1.3; 4.0.0–4.0.9.  
**OSS fixed versions:** 4.2.1, 4.1.4, 4.0.10.  
**Enterprise-only backports:** 4.2.0.1, 4.1.3.1, 4.0.9.1.

The exception classifier used by DefaultErrorHandler and other error handlers could repeatedly traverse nested exception causes, producing exponential classification time. Affected applications require a listener failure with a deeply nested cause chain that can be influenced by attacker-controlled records. The work occurs on the consumer thread and can exceed max.poll.interval.ms, causing repeated group removal and partition rebalances.

**Detection and action:**
- Confirm the resolved Spring Kafka version, not only the Spring Boot version.
- Review listeners that consume attacker-influenced records and wrap exceptions recursively.
- Prefer preserving the root cause or wrapping once rather than building deeply nested cause chains.
- If using a custom exception wrapper, consider classifying it explicitly as retryable only after reviewing the changed retry/recovery semantics. The advisory documents addRetryableExceptions() as one possible mitigation; it changes how nested causes are inspected and can affect whether a record is retried or recovered.

**Validation:** Add a focused listener/error-handler test with a representative nested exception and verify classification latency, retry/backoff behavior and consumer liveness. Do not use an artificial timeout benchmark as a substitute for the actual handler integration test.

**Official advisory:** https://spring.io/security/cve-2026-59498/
