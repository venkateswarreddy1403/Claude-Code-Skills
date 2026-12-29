# Spring Boot 4.0.x patch-release migration notes

**Patch range reviewed:** 4.0.0 through 4.0.11  
**Snapshot date:** 2026-12-29  
**Source:** official Spring Boot GitHub Releases API and linked release pages. Each patch has its own source link below.

This file records migration-sensitive themes from patch notes. Patch releases are primarily bug fixes and dependency upgrades; not every fix is repeated here. Before choosing an exact patch, read its linked release page and inspect the application's use of affected areas.

## Patch index

| Patch | Published | Migration-sensitive themes to inspect |
|---|---|---|
| 4.0.0 | 2025-11-20 | Major-release baseline. Review the full 4.0 migration guide, modularization/starter changes, Jackson 3, Servlet 6.1, test changes and new dependency generations. The 4.0.0 notes also mention Tomcat/Jetty runtime modules becoming starters and Kotlin serialization starter naming. |
| 4.0.1 | 2025-12-18 | Hibernate moved to 7.2.0; Kotlin serialization starter names were aligned with the Kotlinx module; TestRestTemplate requires the RestClient dependency; fixes touched WAR deployment, Spring Session, security matchers, AOT profiles and Actuator/OTel integration. |
| 4.0.2 | 2026-01-22 | Jetty EE11 servlet dependency was removed from the Boot Jetty module; Kafka transaction auto-configuration, SameSite session cookie defaults, native-image behavior, AOT test processing and management-server test behavior received fixes. Verify direct Jetty API usage and test/build assumptions. |
| 4.0.3 | 2026-02-19 | Jackson properties for RestClient and Jackson 2/3 interoperability received fixes; OTel/Zipkin starter combination and Actuator health module behavior were corrected; the release notes delayed removal of Jackson 2 compatibility until 4.3 at the earliest. Do not assume the deprecated bridge is already removed in 4.0. |
| 4.0.4 | 2026-03-19 | OpenTelemetry ZipkinSpanExporter support was deprecated with removal planned for 4.2; Tomcat's default max multipart part count increased from 10 to 50; Maven AOT plugin parameter handling, native HTTP Service Client behavior, SSL/Docker Compose and WAR error-page behavior received fixes. |
| 4.0.5 | 2026-03-26 | Spring Integration's test starter, sliced test imports, WebSocket/Jackson setup, configuration metadata processing, external property overrides and native-image Flyway resource discovery received fixes. |
| 4.0.6 | 2026-04-23 | Security auto-configuration behavior when Actuator modules are split, Elasticsearch Rest5Client, classic starter module coverage, RestTestClient classic test support, Jackson 2 compatibility, reactive MongoDB dependencies and native-image behavior received fixes. |
| 4.0.7 | 2026-06-10 | Mail hostname verification, SSL bundle handling, RabbitMQ SSL, OAuth2 resource-server validation, test integration with Spring Security/HtmlUnit, Actuator endpoint behavior and configuration metadata received fixes. |
| 4.0.8 | 2026-08-21 | Kafka consumer security protocol, Servlet API transitive dependency in H2 console, Cloud Foundry/Actuator module combinations, GraphQL customizer ordering, session cookie partitioning, Mongo health connection usage and Flyway native-image paths received fixes. |
| 4.0.9 | 2026-10-22 | Graceful shutdown behavior for Tomcat/Jetty/Netty, MongoDB and Elasticsearch URI credentials, config/property parsing, logging during paused test contexts, DevTools with JDBC/R2DBC modules, RabbitMQ SSL and Kotlinx Serialization codec customization received fixes. Java 27 was added to the JavaVersion enum. |
| 4.0.10 | 2026-11-19 | The properties migrator received fixes for some renamed Boot 4 properties; config-tree imports/binding, AMQP/RabbitMQ URI encoding, SAML2 metadata, PostgreSQL JDBC URL encoding, Gradle custom layers, transaction manager customizers and structured logging received fixes. |
| 4.0.11 | 2026-12-18 | SSL PEM keystore password handling, config-tree/buildpack charset decoding, non-ASCII JUL log paths, MongoDB URI/database-name encoding, configuration processor/Lombok handling, Couchbase template customization, Jetty max connections and message-source property parsing received fixes. |

## Cross-patch checks

When moving from 3.5 to 4.0, or moving through 4.0 before continuing to 4.1/4.2, check whether the application uses:

- Hibernate/JPA and generated metamodel/annotation processing.
- Kotlin serialization, Jackson 2 compatibility, Jackson 3 customizations, XML/JSON converters and RestClient.
- TestRestTemplate, RestTestClient, test slices, classic test starters, Spring Security/HtmlUnit and AOT/native tests.
- WAR deployment, Spring Session, Servlet 6.1 containers, Tomcat/Jetty/Netty graceful shutdown and session cookie behavior.
- Kafka transactions/security, RabbitMQ URI/SSL/retry configuration, Pulsar transaction management and Spring Integration test support.
- MongoDB credentials/URI encoding, health indicators, Couchbase customization and Elasticsearch Rest5Client.
- SSL bundles, certificate metrics, mail hostname verification and forwarded-header/proxy behavior.
- Configuration trees, properties migrator, configuration metadata processor, external property overrides and profile-specific settings.
- Buildpack/container image construction, Gradle custom layers, Maven AOT plugin and native-image resource discovery.
- Actuator module splitting, health endpoint dependencies and security defaults.
- Logging formats, JUL/Logback/Log4j2 behavior and non-ASCII file paths.

## Support lifecycle

Spring Boot 4.0.11 was announced as the end of open-source support for the 4.0.x line. When 4.0 is used as an intermediate migration checkpoint on the way to 4.1/4.2, treat it as a temporary stabilization stage, not a long-term open-source production target. Review the support policy before planning a production landing version.

## Official release sources

- 4.0.0: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.0
- 4.0.1: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.1
- 4.0.2: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.2
- 4.0.3: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.3
- 4.0.4: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.4
- 4.0.5: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.5
- 4.0.6: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.6
- 4.0.7: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.7
- 4.0.8: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.8
- 4.0.9: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.9
- 4.0.10: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.10
- 4.0.11: https://github.com/spring-projects/spring-boot/releases/tag/v4.0.11
- 4.0.11 end-of-open-source-support announcement: https://spring.io/blog/2026/12/17/spring-boot-4-0-11-available-now/

## Evidence limitations

- This is a concise migration-sensitive summary of patch release notes, not a complete issue-by-issue copy.
- It does not establish that an application is affected by any listed fix; inspect the application code, configuration, runtime and test usage.
- Security fixes and CVEs must be checked against the exact release note and official security advisories before selecting a production patch.
- The Boot 4.0.x patch line is only one stage of a route to 4.2; continue with the 4.1 and 4.2 release notes and migration transitions.
