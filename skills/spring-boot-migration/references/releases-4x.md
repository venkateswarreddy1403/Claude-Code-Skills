# Spring Boot 4.x Release-Line Reference

## Feature lines covered

- 4.0 — major platform and module-structure transition.
- 4.1 — subsequent feature line; review its official release notes and migration instructions.
- 4.2 — target feature line for this skill.

The target 4.2.0 is a GA release announced 2026-11-19. The official GitHub releases page lists 4.2.1 as a later patch observed on 2026-12-29. This skill defaults to 4.2.0 because that is the requested target; do not silently replace it with 4.2.1.

## Spring Boot 4.0 — major boundary

The 4.0 generation is based on Spring Framework 7 and Jakarta EE 11 (Servlet 6.1 baseline). It requires Java 17 or later. Important migration areas include:

- New modular architecture: technology-specific Boot modules and more focused starters.
- Starter renames, including spring-boot-starter-web to spring-boot-starter-webmvc and OAuth2 starter renames.
- Jackson 3 as the preferred JSON stack, including tools.jackson packages and changed property namespaces.
- Removal of Boot 3.x deprecated APIs.
- Removal of Undertow support because of the Servlet 6.1 baseline.
- Removal of selected integrations and old test support, including Boot's @MockBean/@SpyBean in favor of Spring Framework's @MockitoBean/@MockitoSpyBean.
- New module-specific test starters and package changes.
- Properties migrator support for renamed/removed configuration.
- Spring portfolio major updates; verify each separately versioned Spring project.

For details and exact replacements, follow the official 4.0 migration guide. Do not rely on this summary alone.

## Spring Boot 4.1

Treat 4.1 as a distinct feature release:
- Read its release notes and migration guide before crossing from 4.0.
- Review deprecations, property changes, dependency upgrades, default changes and behavior changes.
- Remove deprecations that are removed in 4.1 before moving to 4.2.
- Do not assume that a 4.0-compatible third-party integration remains compatible with 4.1.

Official release notes index: https://github.com/spring-projects/spring-boot/releases

## Spring Boot 4.2.0 — known migration notes

The official 4.2 release notes identify, among other things:
- Classes, methods and properties deprecated in 4.0 are removed in 4.2; review 4.0 deprecations before upgrading.
- RestTemplate and TestRestTemplate support is deprecated in favor of RestClient and RestTestClient.
- Apache Pulsar support is deprecated.
- server.forward-headers-strategy is deprecated in favor of server.request.header.forwarded.strategy.
- Jetty and Reactor Netty forwarded-header factory methods have updated alternatives.
- Several Tomcat properties are deprecated in favor of server.tomcat.servlet.* equivalents.
- spring.mvc.pathmatch.matching-strategy is deprecated with no replacement.
- Some Kafka and Rabbit properties builder/determine methods are deprecated.
- AppOptics metrics export support is deprecated with no replacement.
- The Maven plugin's useTestClasspath parameter is deprecated in favor of testClasspath.

Spring Boot 4.2.0 announcement highlights include AMQP 1.0 support, opt-in OpenTelemetry semantic conventions, LDAP SSL bundle support, build-cache improvements and faster executable JAR startup. Review the complete release notes for details and additional behavior changes.

## Official references

- 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- 4.0 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Release-Notes
- 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- 4.2.0 announcement: https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/
- Release list: https://github.com/spring-projects/spring-boot/releases
- System requirements: https://docs.spring.io/spring-boot/system-requirements.html


## Completeness warning

The 4.x material in this repository is a migration-oriented summary. It is not a complete local mirror of all 4.0, 4.1 or 4.2 release notes, patch notes, API references, plugin documentation or dependency BOM changes. Treat every 4.x line as PARTIAL until the coverage checklist is completed.

In particular, the current transition notes should be treated as a starting inventory for:
- starter/module coordinates and optional integration modules;
- Jackson 3 and serialization behavior;
- Jakarta EE/Servlet and embedded-container compatibility;
- test starter and mock annotation changes;
- Spring Security, Data, Batch, Integration, Kafka, AMQP and Cloud compatibility;
- configuration property rename/deprecation/removal/default changes;
- Maven/Gradle plugin parameter and task changes;
- executable archive, classloader, buildpack and native-image behavior;
- exact patch-level dependency/security/behavior fixes.

Never treat a highlight list as an exhaustive change list.