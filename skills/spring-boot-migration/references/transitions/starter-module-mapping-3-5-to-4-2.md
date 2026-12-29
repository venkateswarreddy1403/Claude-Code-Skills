# Starter and module mapping: Spring Boot 3.5.16 → 4.2.1

**Checked:** 2026-12-29  
**Route:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Evidence:** SOURCE-VERIFIED against the official Boot 4.0 migration guide, Boot 4.1/4.2 release notes and the Apache Pulsar Spring migration guide.  
**Scope:** six migration-relevant starter/module mapping groups. This is not a generated complete inventory of every application dependency.

## 1. Boot 4.0 modular starter architecture

Boot 4.0 splits the previous large modules into technology-focused modules and aligns starter POM names. The general naming convention is:

- Main modules: spring-boot-<technology>
- Main starters: spring-boot-starter-<technology>
- Test modules: spring-boot-<technology>-test
- Test starters: spring-boot-starter-<technology>-test

A project that previously relied on a single starter to pull in all auto-configuration classes may need several explicit technology starters. A direct third-party library dependency alone may no longer activate the corresponding Boot auto-configuration; the migration guide specifically calls out Flyway and Liquibase as examples requiring their Boot starters.

**Action:** Inventory each used technology, its Boot auto-configuration module and its test support. Do not add every available starter: include only technologies used by the application and tests.

## 2. Boot 4.0 deprecated starter aliases and renames

The official migration guide lists the following deprecated starter names and replacements:

| Previous starter | Boot 4 replacement | Review |
|---|---|---|
| spring-boot-starter-oauth2-authorization-server | spring-boot-starter-security-oauth2-authorization-server | Update build coordinates and security starter tests. |
| spring-boot-starter-oauth2-client | spring-boot-starter-security-oauth2-client | Update build coordinates and OAuth2 client test dependencies. |
| spring-boot-starter-oauth2-resource-server | spring-boot-starter-security-oauth2-resource-server | Update build coordinates and JWT/opaque-token test dependencies. |
| spring-boot-starter-web | spring-boot-starter-webmvc | Use for Servlet MVC; do not confuse with WebFlux. |
| spring-boot-starter-web-services | spring-boot-starter-webservices | Update starter and test companion. |
| spring-boot-starter-aop | spring-boot-starter-aspectj | Add only when the application actually uses AspectJ features. |

The old aliases may remain temporarily but are deprecated and planned for removal. Do not leave old and replacement starters together unless a documented transitional requirement exists.

## 3. Boot 4.0 per-technology test starters and classic migration bridge

Most technology starters now have a corresponding test starter. The migration guide specifically warns that technology-specific test infrastructure should use its matching Boot test starter. For example, Spring Security test support such as @WithMockUser and @WithUserDetails requires spring-boot-starter-security-test.

The old general starters have temporary classic equivalents:

| Previous starter | Temporary classic equivalent |
|---|---|
| spring-boot-starter | spring-boot-starter-classic |
| spring-boot-starter-test | spring-boot-starter-test-classic |

Classic starters provide a broad compatibility classpath similar to the previous Boot generation. They are a migration bridge, not the desired final dependency layout. After imports and auto-configuration are corrected, replace them with the explicit technology starters and test starters.

**Validation:** Inspect effective Maven POM or Gradle dependency insight for duplicate auto-configuration modules and test libraries. Run tests with the technology-specific test starter, not only the classic aggregate.

## 4. Boot 4.0 module/package relocation and removed server support

Boot 4.0 modules and packages follow the technology-oriented module naming convention. The migration guide's module table is authoritative for direct module dependencies. Examples include:

| Previous module or package area | Boot 4 module/package | Scope |
|---|---|---|
| spring-boot-data-mongodb health-indicator support | spring-boot-mongodb | MongoDB health indicators moved to the MongoDB module; update imports for the moved health support only. Spring Data MongoDB repository support remains in its separate spring-boot-data-mongodb module. |
| org.springframework.boot.graphql | spring-boot-graphql | GraphQL module and package are aligned. |
| org.springframework.boot.web.servlet | technology-specific web modules | Check exact imports and auto-configuration ownership rather than applying a global package rewrite. |

Undertow is not a replacement mapping: Boot 4.0 drops Undertow support because it does not meet the Servlet 6.1 baseline. Remove the Undertow starter and choose a supported Servlet 6.1 container (Tomcat or Jetty) if the application is Servlet-based. Do not silently substitute a server without checking operational features, TLS, HTTP/2, WebSocket and deployment behavior.

Boot 4.0 also removes Spring Pulsar Reactive support after the upstream reactive client support was removed. This is separate from the later Boot 4.2 deprecation of the non-reactive Spring Pulsar starter.

## 5. Boot 4.1 Spring Batch MongoDB module

Boot 4.1 introduces MongoDB-backed Spring Batch auto-configuration and the new module/starter:

- spring-boot-batch-data-mongo

The schema can be initialized with spring.batch.data.mongo.schema.initialize=true; the default schema is used unless a custom newline-delimited JSON schema script is supplied.

**Action:** Use the MongoDB Batch module only when the application's Batch JobRepository is MongoDB-backed. Do not add it to an application that uses the JDBC Batch repository. Validate repository initialization, schema, transactions, job restartability and metadata migration.

## 6. Boot 4.2 messaging starter changes: AMQP split and Pulsar ownership transfer

### AMQP 0-9-1 and AMQP 1.0

Boot 4.2 changes what spring-boot-starter-amqp means. The previous RabbitMQ AMQP 0-9-1 support is renamed and moved:

| Intended protocol | Boot 4.2 module/starter | Important details |
|---|---|---|
| RabbitMQ AMQP 0-9-1 | spring-boot-rabbitmq / spring-boot-starter-rabbitmq | Replacement for the old use of spring-boot-starter-amqp. Classes move from org.springframework.boot.amqp to org.springframework.boot.rabbitmq. |
| Generic AMQP 1.0 | spring-boot-starter-amqp | Uses the generic AMQP 1.0 client (Spring AMQP's spring-amqp-client module) and is suitable for AMQP 1.0-compliant brokers. The Boot release notes do not name a separate Boot module coordinate for this starter. |
| RabbitMQ-specific AMQP 1.0 | spring-boot-starter-amqp-rabbitmq | Use when RabbitMQ-specific AMQP 1.0 APIs/features are required. The Boot release notes do not name a separate Boot module coordinate for this starter. |

The spring.rabbitmq.* properties remain for AMQP 0-9-1. RabbitMQ AMQP 1.0 uses spring.amqp.rabbitmq.*. Its username/password properties have no default; verify whether anonymous authentication is allowed by the broker rather than assuming the old guest credentials.

### Apache Pulsar support

Boot 4.2 deprecates Spring Boot's Spring Pulsar integration, including spring-boot-starter-pulsar, because the project moved to the Apache Software Foundation. The official Apache migration table maps:

| Previous Spring coordinates | Apache Pulsar Spring coordinates |
|---|---|
| org.springframework.pulsar:spring-pulsar | org.apache.pulsar:pulsar-spring |
| org.springframework.pulsar:spring-pulsar-bom | org.apache.pulsar:pulsar-spring-bom |
| org.springframework.pulsar:spring-pulsar-test | org.apache.pulsar:pulsar-spring-test |
| org.springframework.boot:spring-boot-pulsar | org.apache.pulsar:pulsar-spring-boot-autoconfigure |
| org.springframework.boot:spring-boot-starter-pulsar | org.apache.pulsar:pulsar-spring-boot-starter |
| org.springframework.boot:spring-boot-starter-pulsar-test | org.apache.pulsar:pulsar-spring-boot-starter-test |
| org.springframework.cloud:spring-cloud-stream-binder-pulsar | org.apache.pulsar:pulsar-spring-cloud-stream-binder |

Packages move from org.springframework.pulsar / org.springframework.boot.pulsar to org.apache.pulsar.spring / org.apache.pulsar.spring.boot. Replace old dependencies rather than adding the new ones alongside them. Boot does not manage the new Apache Pulsar artifact versions; import pulsar-spring-bom or specify compatible versions and set pulsar.version as required by the upstream migration guide.

**Validation:** Verify the exact external starter/BOM versions, binder compatibility, authentication, schema registry/serialization, listener concurrency, retry and acknowledgement behavior. The new artifacts are not managed by the Boot 4.2.1 BOM.

## 7. Required dependency inspection

For Maven:
- Inspect dependency:tree and help:effective-pom before and after the starter changes.
- Verify parent/BOM import order, dependencyManagement, exclusions and test scopes.
- Ensure old and replacement starters are not both present.
- Verify plugin management separately from dependencies.

For Gradle:
- Inspect version catalogs, platform/BOM constraints, pluginManagement, convention plugins and dependency locks.
- Use dependencyInsight for each changed starter and module.
- Verify test-specific dependencies are in the correct source set.
- Check that a platform/BOM does not reintroduce an old starter transitively.

## 8. Official sources

- Spring Boot 4.0 Migration Guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide
- Spring Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Apache Pulsar Spring migration guide: https://pulsar.apache.org/pulsar-spring/reference/migration.html

**Evidence boundary:** The six groups above are source-verified mapping categories. The document does not prove that a particular application's starter set is complete; that requires inspecting its effective Maven/Gradle dependency graph.
