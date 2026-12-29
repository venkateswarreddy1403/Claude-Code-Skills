# Spring Boot 4.1 release and migration notes

**Source reviewed:** Spring Boot 4.1.0 Release Notes, retrieved 2026-12-29.  
**Official source:** https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes

## 1. Upgrade from Boot 4.0

### Removed 4.0 deprecations

All classes, methods and configuration properties deprecated in Boot 4.0 are removed in 4.1. Resolve 4.0 deprecations before attempting this step. Use compiler warnings, IDE inspections, configuration changelog and source searches; do not assume only the deprecations highlighted in the release notes apply.

### Specific migration changes

| Area | Boot 4.1 change | Action |
|---|---|---|
| Derby | Boot integration is deprecated because Apache Derby is retired. | Plan migration to H2/HSQL or another supported database; do not introduce new Derby usage. |
| Layertools | Deprecated layertools JAR mode is removed. | Move extraction/layer tooling workflows to the Boot tools mode. |
| Maven test skipping | -DskipTests no longer skips AOT processing of tests; the Maven plugin reacts to maven.test.skip. | Review CI profiles and command-line flags. Test both ordinary test skipping and AOT processing. |
| Spring Data JPA bootstrap | deferred mode now fails if no suitable AsyncTaskExecutor is available; lazy no longer sets the bootstrap executor. | Verify custom executor beans and repository bootstrap timing. |
| Tomcat temporary directory | The temporary base directory is cleaned up when the application context closes. | Configure server.tomcat.basedir if the directory must persist beyond context shutdown. |
| Reactor HTTP client defaults | Reactor client request-factory/connector builders now apply system proxy properties by default. | Review proxy routing; use builder customization to override or remove defaults if necessary. |
| jOOQ | Supported jOOQ line moves to 3.20, requiring Java 21+. | Applications using jOOQ must run on Java 21+ or choose another supported integration/version path. |

## 2. New features and behavior

| Area | Boot 4.1 capability/change | Application review |
|---|---|---|
| Spring gRPC | Adds Boot-managed gRPC server/client/test support, including standalone Netty and Servlet/HTTP2 server modes. | Migrate Spring gRPC 1.0 starters/configuration to the Boot 4.1 integration; check the Spring gRPC 1.1 migration guide. |
| Jackson | Adds common spring.jackson.read.* and spring.jackson.write.* configuration and factory-level constraints/customizers. | Review JSON/CBOR/XML mapper configuration and handler instantiation from application beans. |
| Config import encoding | spring.config.import supports an explicit encoding suffix such as [encoding=utf-8]; ISO-8859-1 remains the default. | Set encoding explicitly for imported files containing non-ASCII content. |
| HTTP client cookies | Cookie handling can be configured for TestRestTemplate, RestTemplateBuilder, HttpClientSettings and auto-configured clients via spring.http.clients.cookie-handling. | Test cookie persistence/isolation and redirect flows in integration tests. |
| SSRF protection | Blocking and reactive HTTP clients can use InetAddressFilter to reject requests to configured addresses. | Review outbound HTTP security and internal-network access rules. |
| Async context propagation | Observation/context can be propagated to methods executed through @Async. | Verify tracing/MDC context across executor boundaries. |
| Observability | Adds more auto-configured Kafka/Rabbit observation conventions and OpenTelemetry environment-variable mapping/export options. | Check duplicate instrumentation, exporter config, metrics and tracing. |
| RabbitMQ Streams | Adds SSL bundle and service-connection support for RabbitMQ Streams. | Configure the stream plugin/ports and SSL bundle where used. |
| Embedded LDAP | Supports LDAPS using spring.ldap.embedded.ssl.bundle. | Validate test LDAP trust and certificate setup. |
| Docker Compose | Failure logs from docker compose up/start can be included; log level is configurable. | Review local-development logs and sensitive output handling. |
| OAuth2 resource server | Supports JWT authority extraction using one or more SpEL expressions. | Use only when the claim mapping requires it; this is mutually exclusive with the old claim-name/delimiter properties. |
| Spring Batch + MongoDB | Adds MongoDB Batch metadata support and spring-boot-batch-data-mongo. | Choose MongoDB repository mode deliberately; initialize/migrate the required schema. |
| JDBC | Adds spring.datasource.connection-fetch (eager/lazy) to wrap the pooled datasource with LazyConnectionDataSourceProxy. | Check transaction/connection acquisition timing and pool metrics before enabling. |
| Redis | Adds @RedisListener auto-configuration and spring.data.redis.listener.*; Redis starter now includes spring-messaging. | Review listener container customizers and listener lifecycle. |
| Actuator info | Adds process uptime, start time, current time, timezone, locale and working-directory fields. | Review information exposure and dashboards consuming the endpoint. |

## 3. Build-plugin changes

### Gradle

- bootBuildImage supports command-line --environment options; repeated options set multiple environment variables and command-line values take precedence over build-script values.
- BuildInfo now writes META-INF/build-info.properties by default rather than build-info.properties. The filename property can restore the previous name.
- Review any custom task dependencies and output paths that consume the build-info file.

### Maven

- The Maven plugin can load custom layers configuration from the classpath. Place custom layer XML under META-INF/spring/layers/<name>.xml and add the containing artifact as a plugin dependency.
- Check Maven plugin configuration in parent POMs and multi-module projects.

### Spock

Spock support is restored with a compatible Spock 2.4 / Groovy 5 generation. Re-evaluate test dependency and plugin setup if Spock was removed during the Boot 4.0 transition.

## 4. Deprecations introduced in Boot 4.1

- Derby enum/constants and embedded Derby integration.
- Dynatrace V1 API properties/classes in favor of the V2 API.
- DevTools LiveReload, deprecated with no replacement.

Also consult the 4.1 configuration changelog for all deprecated properties; the release notes are not a substitute for that table.

## 5. Dependency generation

Boot 4.1.0 moves to the Spring project generations listed in its release notes, including Micrometer 1.17, Micrometer Tracing 1.7, Spring AMQP 4.1, Spring Data 2026.0, Framework 7.0, GraphQL 2.0, gRPC 1.1, HATEOAS 3.1, Integration 7.1, Kafka 4.1, LDAP 4.1, Security 7.1 and Session 4.1. The exact versions for a chosen 4.1.x patch are in its BOM; see the phase-two BOM comparison.

## 6. Validation checklist

- [ ] No Boot 4.0 deprecated classes, methods or properties remain.
- [ ] Derby and layertools usage is removed or replaced.
- [ ] Maven -DskipTests / maven.test.skip behavior is verified for both tests and AOT.
- [ ] JPA deferred/lazy bootstrap modes and executor configuration are tested.
- [ ] Tomcat base directory lifecycle is intentional.
- [ ] Reactor client proxy defaults are reviewed.
- [ ] jOOQ 3.20 users run on Java 21+.
- [ ] gRPC 1.0 to 1.1 migration is completed if used.
- [ ] Jackson read/write/factory settings and config-import encodings are tested.
- [ ] HTTP cookies and SSRF filtering are tested for both blocking/reactive clients where used.
- [ ] OpenTelemetry/context propagation, Rabbit Streams SSL, LDAP SSL and Redis listeners are tested if used.
- [ ] MongoDB Batch repository mode and schema are validated if used.
- [ ] Gradle BuildInfo output path and BuildImage environment options are checked.
- [ ] Maven custom layers configuration is validated if used.

## 7. Official sources

- Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Boot 4.1 Configuration Changelog: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Configuration-Changelog
- Boot 4.1 System Requirements: https://docs.spring.io/spring-boot/4.1/system-requirements.html
- Spring gRPC 1.1 Migration Guide: https://github.com/spring-projects/spring-grpc/wiki/Spring-gRPC-1.1-Migration-Guide
