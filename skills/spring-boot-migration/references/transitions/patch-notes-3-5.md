# Spring Boot 3.5.x patch-release migration notes

**Patch range reviewed:** 3.5.0 through 3.5.16  
**Snapshot date:** 2026-12-29  
**Sources:** official Spring Boot GitHub release pages, listed individually below.

This is a concise index of migration-sensitive themes across the 3.5.x patch line. It is not a full issue-by-issue copy. Read the exact patch release notes when the application uses an affected feature or dependency.

## Patch index

| Patch | Published | Migration-sensitive themes to inspect |
|---|---|---|
| 3.5.0 | 2025-05-22 | Feature release baseline. Review the 3.5 release notes and 3.5 configuration changelog, including stricter boolean property values, task executor bean naming, heapdump access, Redis URL behavior, Prometheus Pushgateway migration, Pulsar client major update, Couchbase Capella SSL and generic bean-condition matching. |
| 3.5.1 | 2025-06-19 | Tomcat 10.1.42 introduced multipart part-count/header-size limits; profile validation was adjusted to permit additional characters; other fixes touched executable archives, Actuator heapdump, configuration binding and HTTP client setup. |
| 3.5.2 | 2025-06-19 | A small follow-up fixed property-source filtering when applied repeatedly; review if custom property-source filtering is used. |
| 3.5.3 | 2025-06-20 | A small follow-up fix; inspect the exact release page if upgrading to or from this patch. |
| 3.5.4 | 2025-07-24 | AOT classpaths for Kotlin, structured logging, API validation error shape, Hikari metrics in native images, Gradle development/test configurations and archive packaging received fixes. |
| 3.5.5 | 2025-08-21 | WebClient/Reactor resources, configuration metadata, OAuth2 properties, MockMvc filters and test behavior received fixes. |
| 3.5.6 | 2025-09-18 | Spring AOT system-property handling, nested JAR reads, Flyway properties and dependency updates (including Elasticsearch, Hibernate, Jetty and Maven Failsafe) were included. |
| 3.5.7 | 2025-10-23 | Executable JAR/WAR packaging, virtual-thread behavior, HTTP client runtime hints, Java 25/native-image handling, Maven optional dependency packaging and test-property documentation received attention. |
| 3.5.8 | 2025-11-20 | Testcontainers/Docker compatibility, Gradle WAR packaging, SSL metrics, buildpack behavior and Undertow lifecycle fixes were included. This is the baseline used by the official 4.0.0 configuration changelog. |
| 3.5.9 | 2025-12-18 | Rabbit/Redis health indicators, native-image AOT profiles, Undertow lifecycle and SpringBootTest main-method handling received fixes. |
| 3.5.10 | 2026-01-22 | Java 25 native-image Actuator/DataSource behavior, AOT test execution with skipTests, reproducible extracted JARs and Hibernate upgrades were included. |
| 3.5.11 | 2026-02-19 | Configuration processor Javadoc handling, Jetty virtual threads, Docker Compose SSL capability metadata, Kubernetes probe documentation and Hibernate updates were included. |
| 3.5.12 | 2026-03-19 | Actuator endpoint matchers, Cloud Foundry path exposure, RSocket/WebSocket behavior, WebTestClient timeout, Maven AOT '-parameters' handling and Docker Compose SSL fixes were included. |
| 3.5.13 | 2026-03-26 | Jackson 2.21.2 upgrade, WebSocket/Jackson behavior, external property override, configuration metadata and native-image Flyway resources received fixes. |
| 3.5.14 | 2026-04-23 | RandomValuePropertySource, Cassandra, RabbitMQ SSL verification, service connections and Actuator endpoint matching received fixes. |
| 3.5.15 | 2026-06-10 | Mail hostname verification, SSL bundle handling, RabbitMQ SSL, GraphQL WebSocket origins, buildpack validation and signed-JAR loader support received fixes. |
| 3.5.16 | 2026-06-25 | Dependency-upgrade-only release in the published release notes. Its exact dependency management is compared with Boot 4.0.11 in `bom-diff-3-5-16-to-4-0-11.md`. |

## Baseline checks before moving to Boot 4.0

- Use the selected latest suitable 3.5.x patch and record its exact version.
- Run the full build and test suite before changing the major version.
- Verify profile names, boolean property values, heapdump exposure/access, task executor lookups, Redis URL/database selection and TestRestTemplate redirect behavior.
- Check any app use of Prometheus Pushgateway, Pulsar, Couchbase Capella, native/AOT tests, Testcontainers, Docker Compose, SSL bundles, RabbitMQ, Undertow, Tomcat multipart limits and Gradle WAR packaging.
- Compare the exact application's dependency graph and BOM overrides; the 3.5.16 → 4.0.11 BOM diff is available as a reference snapshot.
- Keep pre-existing failures separate from migration regressions.

## Official release sources

- 3.5.0: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.0
- 3.5.1: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.1
- 3.5.2: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.2
- 3.5.3: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.3
- 3.5.4: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.4
- 3.5.5: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.5
- 3.5.6: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.6
- 3.5.7: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.7
- 3.5.8: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.8
- 3.5.9: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.9
- 3.5.10: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.10
- 3.5.11: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.11
- 3.5.12: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.12
- 3.5.13: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.13
- 3.5.14: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.14
- 3.5.15: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.15
- 3.5.16: https://github.com/spring-projects/spring-boot/releases/tag/v3.5.16

## Evidence limitations

- This is a summary of patch release themes, not an exhaustive copy of every issue, CVE or dependency upgrade.
- Review the exact patch release notes and security advisories for the application’s selected version range.
- The official 3.5.0 configuration changelog compares 3.4.6 → 3.5.0; the official 4.0.0 configuration changelog compares 3.5.8 → 4.0.0. Neither alone provides a full exact-patch property diff for 3.5.16 → 4.0.11.
