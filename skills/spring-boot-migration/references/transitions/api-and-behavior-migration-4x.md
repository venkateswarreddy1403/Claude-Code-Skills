# Spring Boot 4.x API and Behavior Migration Inventory

**Scope:** Spring Boot 3.5 → 4.0 → 4.1 → 4.2, with Framework 7.0/7.1 changes where they affect Boot-managed applications.  
**Checked:** 2026-12-29.  
**Status:** PARTIAL — this is a curated, source-verified inventory, not an exhaustive API signature database. Do not treat absence from this file as proof that an API is unchanged.

## How to use this inventory

1. Search application source, tests, configuration, build files and generated code for every old symbol/property listed below.
2. Confirm the actual resolved Spring Boot and Spring Framework patch versions before applying a change.
3. For removals, compile against the exact target dependency set and fix every affected usage. Do not replace symbols mechanically where semantics differ.
4. Run focused behavior tests for the listed behavior changes.
5. Keep compiler/deprecation warnings visible. An API not listed here may still be deprecated or removed; inspect compiler output and the exact official release notes.
6. Record project-specific matches and validation results separately. This document does not claim any application has been migrated or tested.

## Spring Boot 4.1

### Deprecations introduced in 4.1.0

| API/feature | Status/change | Migration guidance | Detection |
|---|---|---|---|
| `org.springframework.boot.jdbc.DatabaseDriver.DERBY` | Deprecated | Derby support is deprecated because the Apache Derby project was retired. If Derby is still required, treat continued use as an explicit exception; otherwise assess migration to H2 or HSQLDB and validate SQL/dialect behavior. | Search imports/usages of `DatabaseDriver.DERBY`, Derby JDBC driver coordinates and JDBC URLs. |
| `org.springframework.boot.jdbc.EmbeddedDatabaseConnection.DERBY` | Deprecated | Same Derby retirement caveat; no automatic database migration is implied. | Search enum references and embedded database test configuration. |
| Dynatrace V1 API configuration properties/classes | Deprecated in favor of Dynatrace V2 | Migrate to the V2 integration and its exact version-specific configuration. Do not guess property names; inspect the installed integration and official Dynatrace/Spring documentation. | Search configuration and code for Dynatrace V1 identifiers and old property prefixes. |
| Devtools LiveReload feature | Deprecated, no replacement documented | Remove reliance on LiveReload or document an explicit exception; do not invent a replacement within Spring Boot. | Search Devtools configuration and developer workflow documentation for LiveReload. |

**Official evidence:** Spring Boot 4.1 Release Notes, “Upgrading from Spring Boot 4.0” and “Deprecations in Spring Boot 4.1.0”:  
https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes

### Removal rule in 4.1

Spring Boot 4.1 removes classes, methods and properties deprecated in Spring Boot 4.0. The exact set must be recovered from the 4.0 release notes, compiler/build diagnostics and the target artifacts. This inventory does not enumerate every such symbol.

**Required action:** Before upgrading to 4.1, compile and test the application against the latest applicable 4.0 line with deprecation warnings enabled, search for Boot 4.0 deprecated symbols, and resolve them. Do not assume a successful dependency resolution means source compatibility.

## Spring Boot 4.2

### Deprecations inherited from 4.0 and removed in 4.2

Spring Boot 4.2 removes classes, methods and properties deprecated in Boot 4.0. The 4.2 release notes explicitly require checking for calls to deprecated methods before upgrading. The complete removed-symbol list is not reproduced in the release-note summary; therefore use source compilation, IDE/compiler deprecation diagnostics, and the exact 4.0/4.2 API artifacts to discover project-specific usage.

**Gate:** A project that still compiles against 4.0 but reports Boot 4.0 deprecations is not ready to move to 4.2 until each relevant deprecation is resolved or documented as a justified exception.

### (Test)RestTemplate support

Spring Framework 7.1 deprecates `RestTemplate` for removal; Boot 4.2 consequently deprecates its supporting infrastructure in favor of `RestClient`.

| Deprecated Boot type | Preferred direction |
|---|---|
| `RestTemplateAutoConfiguration` | Configure/use `RestClient` infrastructure |
| `RestTemplateObservationAutoConfiguration` | Use the corresponding RestClient observation support |
| `RestTemplateBuilder` | `RestClient.Builder` |
| `RestTemplateBuilderConfigurer` | Configure the RestClient builder path |
| `RestTemplateBuilderClientHttpRequestInitializer` | Rework initialization for RestClient |
| `RestTemplateCustomizer` | `RestClientCustomizer` |
| `RestTemplateRequestCustomizer` | Rework request customization for RestClient |
| `ObservationRestTemplateCustomizer` | Use RestClient observation customization |
| `MockRestServiceServerAutoConfiguration`, `MockServerRestTemplateCustomizer`, `RootUriRequestExpectationManager` | Configure tests around RestClient; verify the exact test module/API |
| `TestRestTemplate` | Consider `RestTestClient`; choose mock or live-server transport according to test intent |

**Migration notes:**
- Replace auto-configured `RestTemplateBuilder` usage with `RestClient.Builder`, then review interceptors, message converters, request factories, URI handling, error handling, timeouts and observations. Similar-looking APIs are not proof of identical behavior.
- Replace `RestTemplateCustomizer` beans with `RestClientCustomizer` only after reviewing every customization.
- For tests, Boot documents `@AutoConfigureRestTestClient` and injected `RestTestClient` as an option. Validate whether the test should use mock transport or a live server.
- Framework 7.1 deprecates `RestTemplate`; the Framework release notes state actual removal is scheduled for Framework 8.0, not a scheduled Boot 4.2 removal. Do not describe it as already removed in Framework 7.1.

**Detection:** Search production and test sources for `RestTemplate`, `TestRestTemplate`, `RestTemplateBuilder`, `RestTemplateCustomizer`, `MockRestServiceServer`, and the Boot auto-configuration/customizer types above.

### Apache Pulsar support

Boot's Apache Pulsar support, including `spring-boot-starter-pulsar`, is deprecated following the project's move to the Apache Software Foundation. Migrate using the new project's official migration guide; do not assume starter coordinates, package names or configuration are unchanged.

**Detection:** Search POM/Gradle files for `spring-boot-starter-pulsar`, Pulsar-related Boot modules, imports and `spring.pulsar.*` configuration.

Official migration guide: https://pulsar.apache.org/pulsar-spring/reference/migration.html

### AMQP module and starter split

Boot 4.2 separates RabbitMQ AMQP 0.9 support from generic AMQP 1.0 support.

| Previous | New choice |
|---|---|
| `spring-boot-amqp` module | `spring-boot-rabbitmq` for RabbitMQ AMQP 0.9 |
| Classes under `org.springframework.boot.amqp` | Classes move to `org.springframework.boot.rabbitmq` for RabbitMQ AMQP 0.9 |
| `spring-boot-starter-amqp` (old RabbitMQ AMQP 0.9 usage) | `spring-boot-starter-rabbitmq` to stay on AMQP 0.9 |
| Same old starter when selecting RabbitMQ AMQP 1.0 | `spring-boot-starter-amqp-rabbitmq` |
| Generic AMQP 1.0 | `spring-boot-starter-amqp` |

The existing `spring.rabbitmq.*` properties are unchanged according to the Boot 4.2 release notes. Select the intended protocol and broker integration explicitly; do not rename every AMQP dependency to the generic starter.

**Detection:** Inspect dependency coordinates, imports under `org.springframework.boot.amqp`, RabbitMQ configuration and broker protocol requirements.

### Boot 4.2 property deprecations

| Deprecated property | Replacement/meaning |
|---|---|
| `server.forward-headers-strategy` | `server.request.header.forwarded.strategy` |
| `server.tomcat.additional-tld-skip-patterns` | `server.tomcat.servlet.additional-tld-skip-patterns` |
| `server.tomcat.redirect-context-root` | `server.tomcat.servlet.redirect-context-root` |
| `server.tomcat.use-relative-redirects` | `server.tomcat.servlet.use-relative-redirects` |
| `spring.mvc.pathmatch.matching-strategy` | No replacement; path matching is no longer configurable |
| `RabbitProperties` `determine…` methods | No replacement documented in the release-note summary |

The forwarded-header strategy values also change terminology: `native` becomes `web-server`; `framework` and `none` remain. Setting both old and new properties causes startup failure. The `X-Forwarded-Prefix` header is ignored by default; explicitly enable prefix handling if the application depends on it, after checking the selected server's capabilities.

For Tomcat, `server.tomcat.servlet.use-relative-redirects` now defaults to `true`. If the application depended on the prior behavior, set it to `false` explicitly.

**Detection:** Search YAML, properties, environment variables, Helm/Kubernetes manifests, deployment templates and code that reads these properties. Review effective configuration, not only the main application file.

### Additional Boot 4.2 behavior changes to test

| Area | Changed behavior | Project impact check |
|---|---|---|
| Tomcat redirects | Relative redirects default to `true` | Test redirects behind proxies and with context paths. |
| Buildpacks | Default builder changes to `paketobuildpacks/ubuntu-resolute-builder`; image base changes to Ubuntu 26.04 | Pin builder and run image versions when reproducible images are required; verify native OS packages and deployment policy. |
| Spring Cloud Bindings | The Paketo Spring Boot buildpack's automatic Spring Cloud Bindings integration is documented as incompatible with Boot 4.2 at this snapshot | If using that buildpack, verify the current fix status; documented workaround is `BP_SPRING_CLOUD_BINDINGS_DISABLED=true`. |
| Embedded LDAP SSL | Enabling embedded LDAP SSL now requires an SSL bundle | Add and validate the bundle; do not assume SSL enabled alone produces a TLS listener. |
| Embedded LDAP client settings | Embedded-server connection details are taken from `spring.ldap.embedded`; several general `spring.ldap.*` client properties are ignored while embedded server is active | Review tests and custom `LdapConnectionDetails` beans. |
| Redis master/replica | `spring.data.redis.database` is now applied instead of silently ignored | Check whether data is expected in database 0; test reads and writes against the configured database. |
| WebFlux multipart | Defaults are 1 MB max disk usage per part and 50 parts; previously unlimited | Test large uploads and multi-part forms; configure explicit limits or `-1` only where justified. |
| SSL bundle options | Unsupported cipher/protocol options now fail startup for gRPC, LDAP and OTLP exporters | Split bundles or remove unsupported options after confirming each component's TLS requirements. |
| Configuration binding | Boot configuration Set/Map binding consistently preserves configuration order | Test code that reads raw Set/Map iteration order. |
| Janino | Boot dependency management no longer manages Janino | If directly used, explicitly manage a compatible version; do not add it without confirming need. |
| Micrometer conventions | Several JVM meter convention types are deprecated in favor of more specific convention types | Search custom meter convention beans and replace each deliberately; Boot fails fast if deprecated and replacement conventions coexist. |
| Observation metrics | `management.metrics.observations.ignored-meters` removed; auto-configured `LongTaskTimer` no longer created by default | Review custom metrics and dashboards; use documented `management.metrics.observations.include-active-long-task-timer=true` only if prior behavior is required. |
| Metrics tests | Test registry no longer joins Micrometer global registry by default | If tests rely on global registry, opt in with `@AutoConfigureMetrics(useGlobalRegistry = true)` or the documented property. |

## Spring Framework 7.1 changes relevant to Boot 4.2

Boot 4.2 manages Framework 7.1. Framework changes can affect applications even when Boot-specific classes are unchanged.

| Framework API/behavior | Change | Migration action |
|---|---|---|
| `HandlerMappingIntrospector` | Removed in Framework 7.1 | Remove direct references. It was intended for internal Spring Security path checks and is not a general-purpose CORS source. No direct replacement is documented. Review custom security/CORS integrations; MVC continues to expose a `PreFlightRequestHandler` for early preflight handling. |
| `RestTemplate` and related types | Deprecated for removal | Plan migration to `RestClient`; Boot 4.2 support types are also deprecated. |
| `AllEncompassingFormHttpMessageConverter` | Deprecated in favor of `MultipartHttpMessageConverter`; no longer configured by default in HTTP clients/server apps | Review multipart form handling and explicitly configure the intended converter if required. |
| `PropertyAccessorUtils` | Deprecated in favor of `PropertyPath` and its parser | Review custom property-path parsing; the new grammar is tighter. |
| `DataBinder.disallowedFields` | Deprecated | Prefer constructor binding, a model designed for expected input, or `allowedFields`. |
| JAXB server converter detection | JAXB converters are no longer auto-detected for server applications | If XML endpoints require JAXB, explicitly register `Jaxb2RootElementHttpMessageConverter` through MVC configuration and test content negotiation. |
| `ProblemDetail.instance` | No longer set automatically to request path | Set an occurrence-specific URI explicitly or configure an `ErrorResponse.Interceptor`; test API error payload contracts. |
| WebFlux multipart parser | Defaults to 1 MB per part and 50 parts | Check Boot/Framework version-specific effective limits and test large multipart requests. |
| HTTP client timeout values | Zero consistently means no timeout; negative and truncated sub-millisecond durations are rejected | Audit timeout configuration and test connect/read/block behavior. |
| `RestClient.Builder.configureMessageConverters` | Starts from default converters in Framework 7.1 | If a minimal converter set is required, call `disableDefaults()` explicitly; test converter order and content negotiation. |
| MVC/WebFlux data binding | Maximum nested property-path depth is enforced; 7.1.1 web binding default is 5 | Test deeply nested request parameter names; configure a justified limit if needed. |
| MIME parsing | Duplicate or valueless MIME parameters are rejected | Correct invalid upstream headers; test Accept and Content-Type edge cases. |
| Static resource locations | Classpath root (`classpath:` or `classpath:/`) is rejected | Use a dedicated resource directory such as `classpath:/static/`. |

**Important patch qualification:** Framework 7.1.1 changed the web data-binding depth default to 5 and the over-depth response behavior. Do not apply that exact behavior to Framework 7.1.0 without checking the resolved patch.

Official Framework evidence:  
https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes

## Required source searches for an application

Run focused searches (adapt syntax to the repository and include generated/test sources):

```bash
# Boot/Framework API candidates
rg -n 'RestTemplate|TestRestTemplate|RestTemplateBuilder|RestTemplateCustomizer|MockRestServiceServer|HandlerMappingIntrospector|PropertyAccessorUtils|disallowedFields|AllEncompassingFormHttpMessageConverter' .

# Boot 4.1/4.2 properties and integrations
rg -n 'server\.forward-headers-strategy|server\.tomcat\.(additional-tld-skip-patterns|redirect-context-root|use-relative-redirects)|spring\.mvc\.pathmatch\.matching-strategy|spring\.pulsar\.|spring\.ldap\.|spring\.data\.redis\.(database|masterreplica)|spring\.webflux\.multipart\.' .

# Dependencies and build configuration
rg -n 'spring-boot-starter-(pulsar|amqp|rabbitmq|amqp-rabbitmq)|spring-boot-amqp|spring-boot-rabbitmq|janino|derby' pom.xml '**/pom.xml' build.gradle* settings.gradle* gradle.properties
```

Search results are candidates, not proof of impact. Review code semantics and effective runtime configuration.

## Official sources reviewed

- Spring Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Boot 4.2 Configuration Changelog: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Configuration-Changelog
- Spring Framework 7.1 Release Notes: https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes
- Apache Pulsar for Spring migration: https://pulsar.apache.org/pulsar-spring/reference/migration.html

## Remaining work

- Exhaustively enumerate Boot 4.0-deprecated APIs removed in 4.1/4.2 from versioned source/Javadoc artifacts.
- Add exact class/member signatures and package coordinates for all Spring portfolio projects used by applications.
- Review all patch issues and CVEs, not only release-note highlights.
- Build representative Maven and Gradle fixtures and mark only observed tests as IMPLEMENTATION-VALIDATED.
- Perform an independent technical review.

Until those tasks are complete, Boot 3.5 → 4.2 API coverage remains **PARTIAL**.
