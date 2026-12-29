# Spring Boot 4.2.x patch-release notes

**Patch range reviewed:** 4.2.0 → 4.2.1  
**Snapshot date:** 2026-12-29

## 4.2.1 — published 2026-12-18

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
