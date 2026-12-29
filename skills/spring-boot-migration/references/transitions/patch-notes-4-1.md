# Spring Boot 4.1.x patch-release migration notes

**Patch range reviewed:** 4.1.0 through 4.1.4  
**Snapshot date:** 2026-12-29  
**Sources:** official Spring Boot GitHub release pages.

This index highlights changes that can affect applications or builds. It is not a complete issue-by-issue release note mirror.

| Patch | Published | Migration-sensitive themes |
|---|---|---|
| 4.1.0 | 2026-06-10 | Major 4.1 release. Removes deprecations introduced in 4.0; removes layertools; changes Maven AOT test skipping to use maven.test.skip; adds Spring gRPC, Jackson factory customization, config import encoding, cookie controls, SSRF filtering, OpenTelemetry environment variables, Rabbit Streams SSL, embedded LDAP SSL, MongoDB Batch, lazy JDBC connection fetching and Redis listener auto-configuration. |
| 4.1.1 | 2026-08-20 | Gradle plugin no longer automatically configures gRPC merely because the Protobuf plugin is applied. Opt in by configuring the Protobuf extension with the gRPC plugin. Also includes Kafka consumer security-protocol and structured logging fixes. |
| 4.1.2 | 2026-10-22 | Adds Java 27 to the JavaVersion enum; fixes configuration property parsing, JWT issuer/JWK configuration, nested-JAR manifest handling and logging behavior. |
| 4.1.3 | 2026-11-19 | Fixes properties migrator handling of some Boot 4-renamed properties; addresses classloader cache concurrency, Pulsar transaction manager customizers and encoded PostgreSQL/AMQP/Docker Compose URLs. |
| 4.1.4 | 2026-12-18 | gRPC server reflection is no longer enabled by default; explicitly set spring.grpc.server.reflection.enabled=true if the application requires reflection. Also fixes SSL keystore password handling with PEM, JUL log paths containing non-ASCII characters and buildpack Docker-value charset decoding. |

## Exact release sources

- 4.1.0: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.0
- 4.1.1: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.1
- 4.1.2: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.2
- 4.1.3: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.3
- 4.1.4: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.4

## Required checks

- [ ] Explicitly configure gRPC reflection if required; do not rely on the old default.
- [ ] Review Protobuf/Gradle plugin configuration after 4.1.1.
- [ ] Re-test configuration property binding and the properties migrator.
- [ ] Check JWT issuer/JWK behavior, URL-encoded database/broker credentials and nested-JAR packaging.
- [ ] Verify SSL PEM keystore handling, non-ASCII logging paths and buildpack charset behavior.
