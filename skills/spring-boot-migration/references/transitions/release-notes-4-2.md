# Spring Boot 4.2 release and migration notes

**Release line:** Boot 4.2.0 GA; latest patch in the reviewed repository release list: 4.2.1 (published 2026-12-18).  
**Sources:** official Boot 4.2 release notes, 4.2.1 GitHub release and system requirements, retrieved 2026-12-29.

## 1. Upgrade from Boot 4.1

### Remove Boot 4.0 deprecations

All classes, methods and properties deprecated in Boot 4.0 are removed in 4.2. Resolve these before upgrading.

### RestTemplate and TestRestTemplate

Boot 4.2 deprecates the supporting infrastructure for RestTemplate/TestRestTemplate in favor of RestClient and RestTestClient. This includes RestTemplate auto-configuration, builders, customizers, observation integration and MockRestServiceServer integration.

Migration:
- Use RestClient.Builder instead of the auto-configured RestTemplateBuilder.
- Replace RestTemplateCustomizer with RestClientCustomizer.
- For tests, use RestTestClient and its test auto-configuration instead of TestRestTemplate.
- Review custom request factories, root URI behavior, cookies, redirects, observability and MockRestServiceServer expectations.
- This is a deprecation in 4.2, not an immediate removal; plan the migration before a future major release removes the support.

### Apache Pulsar

Boot's Apache Pulsar support and starter are deprecated in favor of the Apache Pulsar support for Spring project under the Apache Pulsar organization. Spring for Apache Pulsar 2.0.8 is the final Spring-managed release. Follow the new project's migration guide; do not mechanically rename Boot's spring.pulsar.* properties.

### AMQP starter and module split

Boot 4.2 distinguishes generic AMQP 1.0, RabbitMQ AMQP 1.0 and RabbitMQ AMQP 0.9:
- spring-boot-amqp module becomes spring-boot-rabbitmq.
- Boot classes move from org.springframework.boot.amqp to org.springframework.boot.rabbitmq.
- spring-boot-starter-amqp and its test starter now provide generic AMQP 1.0 support.
- Use spring-boot-starter-rabbitmq for existing RabbitMQ AMQP 0.9 applications.
- Use spring-boot-starter-amqp-rabbitmq for RabbitMQ-specific AMQP 1.0.
- Use spring-boot-starter-amqp for generic AMQP 1.0.
- Existing spring.rabbitmq.* properties remain for AMQP 0.9; new RabbitMQ AMQP 1.0 configuration uses spring.amqp.rabbitmq.*.

Check the exact release guide before changing starter coordinates because AMQP protocol selection changes which client and configuration namespace are used.

## 2. Forwarded headers and web server configuration

- Forwarded-header configuration is unified under server.request.header.forwarded.
- server.forward-headers-strategy is deprecated in favor of server.request.header.forwarded.strategy.
- Strategy values are web-server (formerly native), framework and none. Setting both old and new properties causes startup failure.
- Spring Framework 7.1 requires choosing between RFC 7239 Forwarded and X-Forwarded-* header families. Boot defaults to X-Forwarded-*; set server.request.header.forwarded.naming=rfc-7239 for the standard Forwarded header.
- X-Forwarded-Prefix is ignored by default; review path-prefix behavior behind ingress/reverse proxies.
- Servlet-specific Tomcat properties move under server.tomcat.servlet.*:
  - server.tomcat.additional-tld-skip-patterns → server.tomcat.servlet.additional-tld-skip-patterns
  - server.tomcat.redirect-context-root → server.tomcat.servlet.redirect-context-root
  - server.tomcat.use-relative-redirects → server.tomcat.servlet.use-relative-redirects
- spring.mvc.pathmatch.matching-strategy is deprecated with no replacement because MVC path matching is no longer configurable through that property.
- Relative redirects are now the default for every application running on Tomcat, including applications that do not define a matching property. The effective default is `server.tomcat.servlet.use-relative-redirects=true`.
- Set `server.tomcat.servlet.use-relative-redirects=false` only when clients depend on the previous absolute-redirect behavior. Do not add the property as a blanket migration change; first verify client compatibility and redirect `Location` headers.
- Tomcat supports neither `rfc-7239` naming nor `use-prefix`; Jetty does not support `use-prefix`. Startup fails; use the `framework` strategy.
- Metrics tests no longer add registries to Micrometer's global registry by default.

## 3. Runtime behavior changes

| Area | Boot 4.2 change | Required action |
|---|---|---|
| WebFlux multipart | max-disk-usage-per-part defaults to 1 MB and max-parts to 50 instead of unlimited. | Review upload workload and explicitly set suitable limits; -1 removes the limit but should be a deliberate security/capacity decision. |
| Redis master/replica | spring.data.redis.database (or URL database) is now applied to master/replica connections; previously database 0 was always used. | If the application relied on database 0, remove the property or set it to 0 explicitly. |
| Embedded LDAP SSL | Enabling spring.ldap.embedded.ssl.enabled now requires spring.ldap.embedded.ssl.bundle. | Provide the SSL bundle; do not assume a plain LDAP listener will be started silently. |
| Embedded LDAP client | When an embedded server is used, its connection details come from spring.ldap.embedded; corresponding client connection properties are ignored. | Review test LDAP client settings and server ports. |
| SSL bundle options | Unsupported options.ciphers and options.enabled-protocols now fail startup for gRPC, LDAP and OTLP components. | Remove unsupported options or use a separate SSL bundle without those options for affected clients. |
| Configuration binding | Boot's Set/Map binding preserves configuration-file order consistently. | Review code that reads raw Sets/Maps and relies on a different iteration order. |
| Janino | Boot dependency management for Janino is removed after Logback dropped support. | If the app uses Janino independently, declare and manage its version explicitly. |
| Micrometer conventions | Older JVM meter convention classes are deprecated in favor of smaller focused convention classes. | Replace old conventions; startup fails if an old convention and one of its replacements are both present. |
| LongTaskTimer observations | management.metrics.observations.ignored-meters is removed and LongTaskTimer is no longer configured by default. | Use management.metrics.observations.include-active-long-task-timer to control inclusion. |

## 4. Buildpacks and OCI image behavior

- Default builder changes from paketobuildpacks/builder-noble-java-tiny to paketobuildpacks/ubuntu-resolute-builder (Ubuntu 26.04).
- Default run image changes to paketobuildpacks/ubuntu-resolute-run-tiny:latest when the builder is not configured. This image does not include a shell.
- When a builder is explicitly configured, the run image from its metadata is used; the default Resolute run image includes a shell.
- The run image is no longer pinned to a specific version by the builder. For reproducible images, pin both builder and runImage.
- Paketo Spring Boot buildpack's automatic Spring Cloud Bindings integration is incompatible with Boot 4.2 and can cause startup failure because an old EnvironmentPostProcessor class is missing. Until fixed upstream, set BP_SPRING_CLOUD_BINDINGS_DISABLED=true when building the image.
- Build-image compatibility checks compare OS distribution labels rather than deprecated stack IDs.
- Maven and Gradle plugins add image-based build-cache support. The build workspace and launch cache remain local-cache-only.

## 5. Observability and integrations

- OpenTelemetry semantic conventions can be selected with management.observations.conventions=open-telemetry. Some custom meter-name properties no longer apply under OpenTelemetry conventions.
- Common OTLP endpoint, headers and compression can be configured under management.opentelemetry.otlp and shared by tracing, logging and metrics exporters; signal-specific settings take precedence.
- Trace/span MDC keys can be configured with management.tracing.mdc.trace-id-key and management.tracing.mdc.span-id-key.
- OpenTelemetry baggage tag fields are added to spans for baggage received with a request.
- Kafka auto-configuration supports dedicated KafkaAdmin settings for listener containers and KafkaTemplate under spring.kafka.listener.admin and spring.kafka.template.admin.
- GraphQL HTTP and SSE methods can be configured with spring.graphql.http.methods and spring.graphql.http.sse.methods. POST is the default.
- LDAP client supports LDAPS using SSL bundles; embedded LDAP also supports SSL and configurable authentication requirements.
- RabbitMQ AMQP 1.0 supports anonymous authentication when credentials are not configured; SSL can change the default port to 5671. The health indicator is named amqprabbit to coexist with AMQP 0.9 health.

## 6. Properties migrator

Boot 4.2 adds spring.properties.migrator.fail to configure whether the application should fail when the properties migrator reports keys requiring migration. Use it to turn migration warnings into a controlled gate during testing; remove the migrator after all properties are corrected.

## 7. Maven and Gradle plugin changes

### Maven

- The run/start goals add testClasspath, replacing deprecated useTestClasspath.
- Values: off (default), dependencies (test-scope dependencies only), all (test classes and test-scope dependencies).
- Review scripts and plugin executions that use spring-boot.run.testClasspath or the old flag.

### Maven and Gradle build-image

- Image-based build cache support allows cache layers to be published to and restored from a container image registry.
- Run-image compatibility checks use OS distribution labels rather than old stack IDs.
- Pin builder and runImage when reproducible image inputs are required.

## 8. Dependency generation

Boot 4.2.0 upgrades Spring project generations including Micrometer 1.18, Spring Batch 6.1, Spring Data 2026.1, Spring GraphQL 2.1, Spring Kafka 4.2, Spring REST Docs 4.1, Spring Security 7.2 and Spring Web Services 5.1. The exact versions for Boot 4.2.1 are in the published BOM comparison.

Other notable updates include Kafka 4.4, HikariCP 7.1, Jedis 8, Lettuce 7.8, jOOQ 3.21, Hibernate 7.4, Jackson 3.1, RabbitMQ Stream client 1.12, Logback 1.6 and Native Build Tools 1.1.21.

## 9. Boot 4.2.1 patch-specific changes

The 4.2.1 patch requires explicit review:
- gRPC server reflection is no longer enabled by default. Set spring.grpc.server.reflection.enabled=true if the application requires reflection.
- spring.grpc.server.inbound.message.max-size and spring.grpc.server.inbound.metadata.max-size now accept -1 for unlimited.
- Fixes include SSL PEM keystore password handling, named in-process gRPC channels, non-ASCII JUL log paths, config-tree/buildpack charset decoding, MongoDB URI/database-name encoding, properties migrator coverage for additional Boot 4 renames, and other integration fixes.
- The 4.2.1 BOM updates several dependencies, including Spring Framework 7.1.1, Security 7.2.1, Data 2026.1.1, Batch 6.1.1, AMQP 4.2.1, Kafka 4.2.1, Hibernate 7.4.18, Jackson 3.1.9, Micrometer 1.18.1 and Reactor 2026.0.1. See the exact BOM diff.

## 10. System requirements

Boot 4.2.0 requires:
- Java 17 or later; documented compatibility up to Java 27.
- Spring Framework 7.1.0 or later.
- Maven 3.6.3 or later.
- Gradle 8.14+ (8.x) or 9.x.
- GraalVM 25+ for native images.
- Native Build Tools 1.1.18+ in the versioned system requirements.
- Servlet 6.1+; embedded Tomcat 11.0.x or Jetty 12.1.x.

## 11. Validation checklist

- [ ] Remove all Boot 4.0 deprecations.
- [ ] Migrate RestTemplate/TestRestTemplate infrastructure to RestClient/RestTestClient where used.
- [ ] Replace Boot Pulsar starter and properties with the Apache Pulsar Spring project's supported setup.
- [ ] Select the correct AMQP starter/protocol and update moved module/package references.
- [ ] Migrate forwarded headers and test actual proxy header behavior.
- [ ] Move Tomcat servlet properties to the new namespace where explicitly configured.
- [ ] Account for relative redirects being enabled by default on every Tomcat application, including those with no explicit property; set `server.tomcat.servlet.use-relative-redirects=false` only when compatibility testing shows clients require the previous absolute-redirect behavior.
- [ ] Review MVC path matching assumptions.
- [ ] Set explicit WebFlux multipart limits appropriate for upload workloads.
- [ ] Verify Redis master/replica database selection.
- [ ] Configure embedded LDAP SSL bundle and client properties.
- [ ] Remove unsupported SSL bundle options for gRPC/LDAP/OTLP.
- [ ] Review Sets/Maps ordering assumptions and Micrometer conventions.
- [ ] Pin buildpack builder/run image and disable Spring Cloud Bindings where required.
- [ ] Update Maven useTestClasspath to testClasspath.
- [ ] Update Kafka Admin, GraphQL HTTP methods, OTLP common config and trace MDC keys where used.
- [ ] Explicitly configure gRPC reflection if required.
- [ ] Test all integration paths against production-like databases, brokers, LDAP, identity providers and reverse proxies.

## 12. Official sources

- Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Boot 4.2 Configuration Changelog: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Configuration-Changelog
- Boot 4.2 System Requirements: https://docs.spring.io/spring-boot/4.2/system-requirements.html
- Boot 4.2.1 Release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1
- Apache Pulsar Spring migration: https://pulsar.apache.org/pulsar-spring/reference/migration.html

**Evidence status:** SOURCE-VERIFIED from the official Boot 4.2.0 release notes, configuration changelog, system requirements and 4.2.1 release. No application-specific migration or runtime validation is claimed.
