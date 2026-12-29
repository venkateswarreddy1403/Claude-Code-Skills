# Transition: Spring Boot 2.x → 3.0

## Required preparation

The official migration guide recommends first upgrading to the latest available 2.7.x version. Stabilize and test that application before crossing to 3.0.

Review:
- Current 2.x deprecations; Boot 2.x deprecated classes, methods and properties are removed in 3.0.
- Third-party dependencies and Spring Cloud compatibility.
- Spring Security 5.8 preparation and the Spring Security 6.0 migration.
- Java 17+ runtime, compiler and CI availability.
- Spring Framework 6.0 compatibility.
- Jakarta EE 10 APIs and javax.* → jakarta.* namespace changes for Jakarta EE packages.
- Hibernate 6, Spring Data, validation, servlet APIs and database drivers.
- Auto-configuration registration metadata.
- Configuration properties renamed or removed.
- Build plugins and custom Maven/Gradle configuration.

## Key changes to check

### Java and Jakarta
- Java 17 is the minimum; Java 8 is no longer supported.
- Jakarta EE APIs use jakarta.* packages. Update imports and dependencies for servlet, persistence, validation and other affected APIs.
- Do not blindly replace every javax.* package: Java SE packages and unrelated libraries may still legitimately use javax.

### Auto-configuration
- Boot 2.7 introduced META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports.
- Boot 3 removes registration of auto-configurations through the EnableAutoConfiguration key in spring.factories. Move auto-configuration class registrations to the imports file; other spring.factories keys are not generally removed by this specific change.

### Web and HTTP
- Spring Framework 6 changes trailing-slash matching defaults; routes ending in slash may no longer match automatically.
- server.max-http-header-size is deprecated in favor of server.max-http-request-header-size for request headers.
- Apache HttpClient 4 support is removed from Spring Framework's RestTemplate integration; use HttpClient 5 coordinates and verify the configured request factory.

### Actuator and observability
- httptrace is renamed to httpexchanges.
- JMX endpoint exposure defaults are tightened.
- /env and /configprops values are sanitized by default; review authorization and show-values settings.
- Older metrics tag providers/contributors and instrumentation extension points are superseded by Observation conventions.

### Data and integrations
- Redis properties move from spring.redis.* to spring.data.redis.*.
- Cassandra properties move from spring.data.cassandra.* to spring.cassandra.*.
- Hibernate 6 changes may affect HQL/JPQL, custom types, dialects, ID generation and query behavior.
- MySQL driver coordinates change to com.mysql:mysql-connector-j.
- Review Flyway, Liquibase, Elasticsearch client and Spring Batch behavior against their migration notes.

### Configuration and core
- Use spring-boot-properties-migrator temporarily to identify renamed/removed properties; remove it after migration.
- Review logging date format changes.
- Remove type-level @ConstructorBinding where no longer needed.
- Update custom auto-configuration and deep Boot integrations.

## Validation gate

Before leaving 3.0:
- Full compile and test suite pass.
- Jakarta imports/dependencies are consistent.
- No Boot 2.x deprecated APIs remain.
- Security filter/authorization behavior is tested.
- Actuator exposure and sanitization are explicitly tested.
- Database and ORM behavior is regression-tested.
- Configuration migrator findings are resolved and the migrator is removed.

## Official guide

https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.0-Migration-Guide

For any 2.x starting version, also read the 2.x release notes for every intervening minor release and use the official 2.7 bridge before 3.0 where possible.


## Completeness status

This transition guide records important 2.x-to-3.0 migration themes, but is not an exhaustive offline capture of every 2.x patch and 3.0 migration-guide section. Consult release-coverage-status.md and documentation-coverage.md. In particular, do not assume that every 2.x feature line has the same configuration, dependency, Java, build-plugin or servlet-container requirements. Review every intervening 2.x release line and the exact 2.7 bridge patch before applying changes. Any missing source-backed replacement or compatibility fact blocks the affected edit.