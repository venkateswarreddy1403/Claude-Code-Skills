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

## Additional 4.2 migration-sensitive source changes (release-note cross-check)

The following changes were cross-checked against the official Boot 4.2 release notes and the v4.2.1 release record on 2026-12-29. They are added here as explicit review units so they are not hidden in general prose.

| Change unit | Source-backed change | Detection / action | Validation |
|---|---|---|---|
| AMQP protocol selection | Boot 4.2 adds generic AMQP 1.0 support and RabbitMQ-specific AMQP 1.0 support, while RabbitMQ AMQP 0.9 moves to the RabbitMQ-specific module/starter. | Identify broker protocol and starter/module coordinates; select the RabbitMQ 0.9, RabbitMQ 1.0, or generic AMQP 1.0 starter intentionally. | Start the actual broker integration and test connection, credentials, TLS, health and message round-trip. |
| Forwarded header naming | Framework 7.1 requires choosing standard Forwarded versus X-Forwarded-*; Boot defaults to X-Forwarded-*. | Check reverse-proxy header contract and set server.request.header.forwarded.naming only when RFC 7239 is required. | Test scheme, host, port, prefix and redirect generation through the production proxy. |
| Forwarded prefix | X-Forwarded-Prefix is ignored by default; prefix handling is opt-in and server-dependent. | If proxy routing depends on prefix, set server.request.header.forwarded.use-prefix=true only with a supported server/strategy. | Test context path, generated links, redirects and actuator paths behind the proxy. |
| SSL bundle option enforcement | Unsupported cipher/protocol options now fail startup for gRPC, LDAP and OTLP components rather than being silently ignored. | Inventory SSL bundles and their consumers; split bundles when a consumer cannot apply the requested options. | Start each affected client/server/exporter with the exact bundle and verify negotiated TLS settings. |
| Set/Map binding order | Boot-managed configuration property Set/Map binding now consistently preserves configuration-file order. | Search code that relies on raw Set/Map iteration or ordering side effects. | Add deterministic binding and downstream behavior tests. |
| Janino management | Boot no longer manages Janino's dependency version after upstream Logback support removal. | If Janino is used directly, add an explicit compatible version and owner; otherwise remove unused direct/transitive assumptions. | Inspect resolved dependency tree and test the feature that required Janino. |
| Micrometer meter conventions | Several JVM meter convention classes are deprecated in favor of narrower convention classes; Boot fails fast if deprecated and replacement conventions coexist. | Search custom convention beans and replace them one by one. | Start with the complete metrics configuration and assert expected meter names/tags. |
| LongTaskTimer behavior | management.metrics.observations.ignored-meters is removed and auto-configured LongTaskTimer creation is no longer the default. | Review dashboards/alerts and use management.metrics.observations.include-active-long-task-timer=true only when the old behavior is required. | Assert the meter registry contains the expected timer and verify dashboard queries. |
| Metrics test registry | Test registry no longer joins Micrometer's global registry by default. | Find tests reading Metrics.globalRegistry; opt in explicitly via @AutoConfigureMetrics(useGlobalRegistry = true) or the documented property if intended. | Run tests in isolation and as a suite to detect registry leakage/order dependence. |
| gRPC reflection default | Boot 4.2.1 no longer enables gRPC server reflection by default. | If tools/clients depend on reflection, set spring.grpc.server.reflection.enabled=true explicitly. | Query server reflection in an integration test or with the team's normal diagnostic client. |
| gRPC inbound size limit | gRPC inbound message and metadata max-size properties accept -1 for unlimited in 4.2.1. | Review any configured size values; do not set unlimited without a documented security/resource rationale. | Test boundary payloads and rejection behavior at the configured limit. |
| Relative redirects | server.tomcat.servlet.use-relative-redirects defaults to true in Boot 4.2. | Review redirects and absolute URL assumptions; explicitly set false only if required by the application's contract. | Test redirect Location headers with and without context path and proxy headers. |
| Multipart limits | WebFlux multipart defaults to 1 MB disk usage per part and 50 parts. | Compare upload requirements and set explicit bounded values appropriate to the application. | Test one part above/below the limit and requests at/above the part-count boundary. |
| Redis database selection | spring.data.redis.database is now applied to master/replica connections. | Check whether previous deployments accidentally used database 0 despite a configured index. | Verify actual selected database and read/write isolation with the configured topology. |
| Buildpacks base image | Default builder changes to an Ubuntu Resolute-based builder. | Pin builder/run images when reproducibility, native packages or organizational base-image policies require it. | Build image in CI and inspect OS/base image, packages, CVE scan and startup. |

**Evidence:**
- Spring Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Spring Boot v4.2.1 release: https://github.com/spring-projects/spring-boot/releases/tag/v4.2.1

## Scope still not exhaustive

This table expands the 4.2 source-backed behavior set; it does not close the complete Boot 4.0 deprecation-removal inventory, Framework 7.0 API inventory, or exact public member/signature comparisons for every Spring portfolio project. Those remain explicit NOT-COVERED units in the route audit. Absence from this table is not evidence that an API is unchanged.


## Spring Framework 7.0 changes relevant to the Boot 4.0 waypoint

**Evidence:** SOURCE-VERIFIED against the official Spring Framework 7.0 Release Notes, checked 2026-12-29. Boot 4.0 manages Framework 7.0; these changes are therefore part of the 3.5.16 → 4.0.11 waypoint and remain relevant when proceeding to Boot 4.2.1. The table is a migration-oriented selection from the official release notes, not a complete Javadoc/API signature diff.

| Change unit | Framework 7.0 change | Migration action / detection | Validation |
|---|---|---|---|
| Spring JCL module | spring-jcl module removed in favor of Apache Commons Logging 1.3.0. | Remove direct dependency assumptions on spring-jcl; inspect logging bridges and dependency convergence. Spring logging calls generally remain source-compatible. | Inspect resolved logging graph and verify application logging initialization/levels. |
| javax.annotation support | javax.annotation annotations such as @Resource and @PostConstruct are no longer supported. | Replace Java EE namespace imports with jakarta.annotation equivalents; check transitive libraries and generated code. | Compile and test injection and lifecycle callbacks. |
| javax.inject support | javax.inject annotations such as @Inject are no longer supported. | Migrate to jakarta.inject and confirm all injection points and qualifier behavior. | Compile and start the application; test qualified injection. |
| MVC suffix path matching | suffixPatternMatch and registeredSuffixPatternMatch removed. | Remove obsolete path-matching configuration and define explicit route mappings/content negotiation. | Test routes with suffixes, dots and encoded path segments. |
| Trailing-slash matching | trailingSlashMatch removed from AbstractHandlerMapping extensions. | Make slash variants explicit in mappings or normalize URLs at the edge. | Test both slash and no-slash routes and redirects. |
| Path-extension content negotiation | favorPathExtension, ignoreUnknownPathExtensions, PathExtensionContentNegotiationStrategy and ServletPathExtensionContentNegotiationStrategy removed. | Use header-based negotiation or explicit application routing; remove references from MVC config and custom strategies. | Test Accept negotiation, 406 behavior and legacy .json/.xml URLs. |
| Optional trailing separator | PathPatternParser.matchOptionalTrailingSeparator removed. | Replace implicit optional-separator behavior with explicit route patterns or redirects. | Exercise route matching for both forms. |
| Undertow-specific support | Undertow-specific WebSocket and low-level WebFlux HTTP support removed because Undertow did not meet Servlet 6.1 baseline at this release. | If using Undertow, verify current server compatibility separately; do not assume the old Spring Undertow integration remains. | Run startup and HTTP/WebSocket integration tests on the selected supported container. |
| ListenableFuture | Spring's ListenableFuture removed in favor of CompletableFuture. | Replace callbacks/adapters with CompletableFuture composition; inspect cancellation and exception propagation semantics. | Test success, failure, cancellation and timeout paths. |
| WebJars locator | org.webjars:webjars-locator-core support removed in favor of org.webjars:webjars-locator-lite. | Replace the dependency and verify resource-version resolution. | Request representative versioned WebJar resources in integration tests. |
| OkHttp 3 support | Framework support for OkHttp3 removed. | Replace old request-factory/client integration with a supported HTTP client; confirm the exact Boot-managed alternative. | Test TLS, proxy, pooling, timeout and redirect behavior. |
| Theme support | Framework Theme support removed. | Remove use of the old theme abstraction; no replacement is documented in the release-note summary. | Compile and test any view-rendering/custom theme integration. |
| HttpHeaders collection contract | HttpHeaders no longer implements MultiValueMap; several map-like methods were removed and asMultiValueMap is deprecated. | Replace assumptions about inheritance/casting and use the dedicated HttpHeaders accessors. Review generic method signatures and adapters. | Compile callers and test case-insensitive header reads/writes, duplicates and iteration. |
| SpEL operation limit | Since Framework 7.0.8, expression evaluation is limited to 10,000 operations by default. | Identify generated or user-configurable complex SpEL. Prefer reducing expression complexity; raise maxOperations only with a security/performance justification using SpelParserConfiguration or spring.expression.maxOperations. | Test representative maximum-complexity expressions and verify limit failures are handled safely. |
| SimpleEvaluationContext compilation | Since Framework 7.0.9, expression compilation is disabled by default for SimpleEvaluationContext. | If trusted expressions intentionally require compilation, opt in using withCompilationSupported() and assess the safety trade-off. | Test evaluation results and performance with compilation disabled/enabled. |
| Spring test extension scope | SpringExtension now uses a test-method-scoped ExtensionContext. | Review custom TestExecutionListener implementations and nested test hierarchies. Use the documented scope compatibility option only when required. | Run nested tests, custom listeners and context caching tests. |
| WebSocket origin policy | Directly configured WebSocketHttpRequestHandler enforces same-origin checks by default. | Configure an OriginHandshakeInterceptor for explicitly trusted cross-origin clients; do not broadly disable origin checks. | Test allowed and disallowed Origin headers in handshake requests. |
| Nullness annotations | Spring's JSR-305-style nullness annotations are deprecated in favor of JSpecify; generic, array and vararg nullness is more precise. | Review Kotlin callers, Java nullness tooling and overrides; update annotations/imports where the application directly uses Spring nullness metadata. | Compile with Kotlin and nullness analysis; test null boundary behavior. |
| Jackson 2 support | Jackson 2 support deprecated in favor of Jackson 3; Framework uses Jackson 3 by default with Jackson 2 fallback at this stage. | Plan migration to tools.jackson APIs and review custom serializers/modules. Jackson2ObjectMapperBuilder has no direct Jackson 3 equivalent; use Jackson mapper builders as documented. | Test serialization compatibility, polymorphism, modules, date/time and error payloads. |
| JUnit 4 integration | Spring TestContext JUnit 4 support deprecated in favor of JUnit Jupiter SpringExtension. | Migrate runners/rules and related base classes; align test engine and build plugin. | Run the full test suite under JUnit Platform and verify transactional/context behavior. |
| MVC PathMatcher | Use of PathMatcher in Spring MVC deprecated. | Prefer the supported path-pattern model; review custom interceptors and mappings. | Test route precedence, encoded paths and custom handler mappings. |
| MVC XML namespace | mvc XML namespace deprecated in favor of Java configuration; not removed in 7.0. | Plan migration where XML MVC configuration needs future feature support; do not treat bean namespace as deprecated. | Compare handler mappings, converters, interceptors and CORS configuration before/after. |
| HTTP client connect timeout API | HttpComponentsClientHttpRequestFactory#setConnectTimeout methods removed. | Configure timeout through the supported HttpComponents client/request configuration for the exact client generation. Do not copy old setter calls. | Test connection timeout and pool-acquisition timeout independently. |
| JDBC Kotlin extension signatures | JdbcOperations.queryForObject and queryForList Kotlin extensions now use varargs rather than array parameters. | Update Kotlin call sites and overload resolution; check empty-argument and array-spread behavior. | Compile Kotlin callers and test zero, one and multiple bind arguments. |
| CORS preflight behavior | CORS preflight requests are no longer rejected when CORS configuration is empty. | Review custom security filters and assumptions that an empty CORS config rejects preflight; configure explicit CORS policy where needed. | Test OPTIONS preflight with allowed, disallowed and absent Origin values. |
| JMS destination resolution | Default resolver changed to SimpleDestinationResolver, caching Session-resolved Queue/Topic instances; JmsTemplate and listener containers follow it. | If fresh destination resolution on every call is required, explicitly configure DynamicDestinationResolver. | Test dynamic destination creation/deletion and listener behavior with the production broker. |
| JPA persistence-unit adapter | MutablePersistenceUnitInfo no longer implements the standard PersistenceUnitInfo contract directly; use public SpringPersistenceUnitInfo and asStandardPersistenceUnitInfo() for custom bootstrapping. | Search custom PersistenceUnitPostProcessor and persistence bootstrap code for casts/assignments to PersistenceUnitInfo. | Compile and test multi-persistence-unit bootstrapping against the selected JPA provider. |
| Resource pattern semantics | kotlinx.serialization resource-hint wildcard matching no longer descends across nested directories for *; exclusions removed. | Change recursive patterns to ** where nested matching is intended; remove excluded-resource hint logic and reassess reachability. | Build a native image and verify resources at direct and nested paths. |
| Reflection hint registration | Registering a reflection hint for a type now implies methods, constructors and fields introspection; several MemberCategory values and ExecutableMode.INTROSPECT are deprecated. | Simplify type hints where appropriate; preserve explicit INVOKE_* categories when invocation is required. | Run native-image tests for reflection-heavy serializers, binders and frameworks. |

**Official source:** Spring Framework 7.0 Release Notes, including “Upgrading From Spring Framework 6.2”, “Removed APIs”, “Breaking Changes”, “Deprecations”, “Null Safety”, “JMS destination handling” and “kotlinx.serialization support”:  
https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.0-Release-Notes

**Patch qualification:** The SpEL operation limit is documented from 7.0.8 and the SimpleEvaluationContext compilation default from 7.0.9. Do not attribute those two patch-specific behaviors to 7.0.0. Confirm the Framework patch resolved by the Boot BOM before applying them.

## Framework 7.0 evidence boundary

The above 25 rows complete the migration-relevant Framework 7.0 source inventory unit in the route audit. They do not constitute a full API signature diff for every Framework package. Application-specific usages still require compilation against the exact target BOM and focused behavior tests.


## Additional Spring Framework 7.1 API and behavior inventory

**Evidence:** SOURCE-VERIFIED against the official Spring Framework 7.1 Release Notes, checked 2026-12-29. The selected Boot 4.2.1 BOM manages Framework 7.1.1. These entries supplement the Framework 7.1 table above; they are not a complete Javadoc signature comparison.

| Change unit | Framework 7.1 change | Migration action / detection | Validation |
|---|---|---|---|
| PropertySource diagnostic output | PropertySource.toString() now consistently emits concise class/name output and no longer includes verbose source details based on DEBUG logging. | Search log parsers, tests or support tooling that parse PropertySource.toString(); use getSource() or getPropertyNames() for diagnostics. | Test diagnostics with DEBUG on/off and ensure no tooling depends on the former format. |
| Server-side JAXB converter detection | HttpMessageConverters no longer auto-detect JAXB converters for server applications because the converter can impose CPU cost even when XML is unused. | If server endpoints require JAXB XML, register Jaxb2RootElementHttpMessageConverter explicitly through MVC configuration. Client-side RestTemplate/RestClient detection remains. | Test XML request/response content negotiation and ensure JSON endpoints are unaffected. |
| HTTP server observation error tagging | Exceptions translated to 5xx by ResponseEntityExceptionHandler, ResponseStatusExceptionResolver and DefaultHandlerExceptionResolver are now recorded as the error of the current HTTP server observation. | Review metrics dashboards, trace status and alert rules that interpret http.server.requests error tags; 4xx behavior is unchanged. | Compare metrics and traces for handled 5xx and 4xx requests before/after. |
| RestClient converter customization | RestClient.Builder.configureMessageConverters and RestTestClient equivalent now start with default converters; previously custom configuration could replace the set. | If a deliberately minimal converter set is required, call disableDefaults() explicitly. Review custom converter ordering and deprecated messageConverters APIs separately. | Assert the effective converter list and test JSON, form, multipart and custom media types. |
| HTTP client timeout semantics | Zero consistently means no timeout for connect/read/block/response timeouts. Negative values are rejected; sub-millisecond Duration values that truncate to zero are rejected. | Replace negative or sub-millisecond sentinel values with an omitted timeout or explicit zero as appropriate. Check Reactor, Jetty, HTTP interface and RSocket clients. | Test zero, positive, negative and sub-millisecond values for each configured client type. |
| WebClient proxy defaults | Reactor Netty WebClient connector now applies JVM proxy system properties by default. | Review deployments that set https.proxyHost/https.proxyPort and applications that previously expected WebClient to bypass them. Use a custom HttpClient with noProxy() when bypass is intentional. | Run an integration test with a controlled proxy and verify direct/proxied routing. |
| Test context hierarchy discovery | TestContext now reliably discovers default context configuration in superclass and enclosing/nested test hierarchies; previously some default nested/static configurations were ignored. | Review static nested @Configuration classes, inherited test fixtures and @Nested tests. Move configuration to top-level classes or declare @ContextConfiguration where appropriate. | Run full integration tests and inspect ApplicationContext bean sets for unexpected additions. |
| MIME parameter parsing | MimeType/MediaType parsing now rejects duplicate parameters (including case-only duplicates) and parameters without values. | Correct invalid Accept and Content-Type headers at the producer; if an upstream cannot be fixed, normalize with a narrowly scoped Servlet Filter/WebFilter. | Test duplicate/valueless parameters; verify server 406 and client InvalidMediaTypeException behavior. |
| Classpath root static resources | Configuring classpath: or classpath:/ as an MVC/WebFlux static resource location now fails at startup. | Replace root exposure with a dedicated resource directory such as classpath:/static/. | Start the application and verify intended resources are served while application classes/configuration are not exposed. |
| ResourceLoader classpath-star lookup | ResourceLoader.getResource() supports classpath*: for a fully specified resource path and can return a merged Resource handle across matching classpath entries. | Review code that assumes a single JAR resource when using fully specified classpath* paths; consume the merged Resource API as documented. | Test duplicate resource names contributed by separate dependencies and verify all expected content is read. |
| BeanRegistrar presence checks | BeanRegistry adds containsBean checks for custom BeanRegistrar implementations. | Custom registrars can use these checks for conditional registration; review duplicate-bean handling and ordering assumptions. | Test registration with bean present, absent and registered by another registrar. |
| JPA 4.0/Hibernate 8 integration | Framework 7.1 adds optional JPA 4.0 and Hibernate ORM 8.0 support, including PersistenceAgent injection and updated PersistenceUnitInfo callbacks; SpringBeanContainer aligns with Hibernate 8 SPI. | Treat these as opt-in provider capabilities, not the Boot 4.2.1 default. Verify exact Hibernate/JPA artifacts and do not infer that a Boot BOM manages Hibernate 8. | If explicitly overriding the provider, test persistence-unit bootstrap, multi-tenancy and managed bean access. |
| JdbcClient batch update API | JdbcClient gains a fluent batch update API, reducing one reason to use JdbcTemplate directly for batch operations. | Consider JdbcClient for new batch work; do not mechanically replace JdbcTemplate where callbacks, generated keys or vendor-specific behavior differ. | Test batch parameter binding, update counts, transaction boundaries and generated-key requirements. |
| HTTP QUERY method support | MVC/WebFlux HTTP method support includes QUERY, an idempotent request method with a body; no @QueryMapping annotation or dedicated DSL is provided in this release. | Use explicit request mappings only where clients, proxies, gateways and security infrastructure support QUERY. Do not substitute it for GET without checking interoperability. | Test routing, body binding, idempotency, CORS, gateway forwarding and observability across the full request path. |
| Multipart read/write support | Framework 7.1 adds MultipartHttpMessageConverter for reading and writing multipart payloads; FormHttpMessageConverter is focused on URL-encoded forms. RestTestClient can exercise multipart endpoints. | Review custom converter registration and test clients that assumed FormHttpMessageConverter handled multipart. | Test multipart request and response conversion, file limits and RestTestClient mock/live-server paths. |
| MVC unhandled exception Problem Details | MVC can opt in to render otherwise unhandled exceptions as RFC 9457 problem details through WebMvcConfigurer.configureProblemDetails and ProblemDetailsConfigurer. | Enable only if desired; review information disclosure, content negotiation, error views and existing @ControllerAdvice precedence. | Test handled framework exceptions, unhandled exceptions, HTML clients and JSON clients; verify internal exception messages are not exposed. |

**Official source:** Spring Framework 7.1 Release Notes, sections “Breaking Changes”, “Deprecations” and “New and Noteworthy”:  
https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-7.1-Release-Notes

**Patch qualification:** The selected Boot 4.2.1 BOM manages Framework 7.1.1. Some capabilities above are first present in 7.1.1 rather than 7.1.0; check the exact row's originating issue/release note and the resolved Framework patch before applying.


## Boot 4.0 deprecated API reconciliation against Boot 4.1 and 4.2 Javadocs

**Evidence:** SOURCE-VERIFIED against the versioned Spring Boot 4.0, 4.1 and 4.2 Javadoc deprecated lists and individual target API pages, checked 2026-12-29. The selected target is Boot 4.2.1. This section records the actual symbol status, not just the general release-note statement that Boot 4.0 deprecations are removed in later lines.

| Review unit | Boot 4.0 / 4.1 evidence | Boot 4.2.1 target status | Migration guidance |
|---|---|---|---|
| Legacy EnvironmentPostProcessor package | org.springframework.boot.env.EnvironmentPostProcessor is deprecated since 4.0.0 for removal in 4.2.0. | Legacy package interface page is not found; org.springframework.boot.EnvironmentPostProcessor exists. | Update imports and META-INF/spring.factories implementation references to the root-package interface. Check SPI registrations and third-party processors. |
| SessionProperties.determineTimeout | Deprecated since 4.0.1 for removal in 4.2.0 in favor of SessionTimeout. | Method is absent from the Boot 4.2.1 SessionProperties API; SessionTimeout interface exists. | Inject/use SessionTimeout and preserve the distinction between an explicitly configured timeout and no configured timeout. |
| Zipkin OpenTelemetry auto-configuration | ZipkinWithOpenTelemetryTracingAutoConfiguration deprecated since 4.0.4 for removal in 4.2.0. | Boot 4.2 target class page is not found and the type is absent from the target deprecated list. | Remove direct imports/auto-configuration exclusions or custom imports. Reconfigure tracing with the supported Zipkin exporter path in the resolved Micrometer/OpenTelemetry stack; do not retain the removed class name in imports. |
| MVC ANT_PATH_MATCHER enum constant | WebMvcProperties.MatchingStrategy.ANT_PATH_MATCHER deprecated since 4.0.0 for removal in 4.2.0 in favor of PATH_PATTERN_PARSER. | MatchingStrategy type remains, but ANT_PATH_MATCHER is absent from the target enum constants. | Remove the obsolete enum/property selection; path matching is no longer configurable. Review any route assumptions that relied on Ant matching. |
| HttpMessageConverters auto-configuration type | Deprecated since 4.0 for removal in 4.2.0 in favor of ClientHttpMessageConvertersCustomizer and ServerHttpMessageConvertersCustomizer. | Boot 4.2.1 class page is not found and the type is absent from the target deprecated list. | Replace direct references/customization with the client/server-specific customizer APIs. Review whether the application customizes client converters, server converters or both. |
| Jackson2JmxOperationResponseMapper | Deprecated since 4.0.0 for removal in 4.2.0 in favor of JacksonJmxOperationResponseMapper. | The class still exists in Boot 4.2.1 Javadocs and remains deprecated. Its Javadoc still says “for removal in 4.2.0”; the removal did not occur in the selected 4.2.1 API. | Do not assume the type is absent. Prefer JacksonJmxOperationResponseMapper for new code, but keep an explicit compatibility check if existing code still uses the deprecated type. Record this as a release-note/Javadoc mismatch. |
| Jackson2 integration family | Boot 4.0 deprecates Jackson2 support. Boot 4.1 Javadocs mark Jackson2 auto-configuration, properties, serializers/mixins and Jackson2Tester for removal in 4.3.0. | The Boot 4.2.1 Javadocs still list the Jackson2 API family as deprecated for removal in 4.3.0. | Jackson2 support is not fully removed in Boot 4.2.1. Plan migration to Jackson 3 (tools.jackson packages and Boot Jackson 3 APIs); do not label all Jackson2 symbols as removed in 4.2. |
| OperationMethod two-argument constructor | Boot 4.0 release notes say OperationMethod(Method, OperationType) is deprecated in favor of the three-argument constructor. | Boot 4.1 and 4.2 Javadocs still expose the two-argument constructor, do not mark it deprecated, and show no three-argument constructor. | Source disagreement: do not mechanically replace this constructor or claim it is removed. Inspect the exact compile-time artifact and verify with a minimal compile test before changing custom endpoint infrastructure. |
| OutputCaptureRule | Boot 4.0 Javadocs deprecate OutputCaptureRule in favor of JUnit 5 and OutputCaptureExtension, without a scheduled removal version. | OutputCaptureRule remains in Boot 4.2.1 deprecated API. | Migrate JUnit 4 Rule usage to JUnit Jupiter OutputCaptureExtension when moving tests to JUnit 5. Do not call it a Boot 4.2 removal. |
| Graceful shutdown lifecycle constant | WebServerGracefulShutdownLifecycle.SMART_LIFECYCLE_PHASE is deprecated as of 4.0.0 in favor of WebServerApplicationContext.GRACEFUL_SHUTDOWN_PHASE. | The old field remains listed as deprecated in Boot 4.2.1. | Update custom lifecycle ordering code to the replacement constant; the old field is not shown as removed in this target Javadoc. |

**Official versioned API sources:**
- Boot 4.0 deprecated API: https://docs.spring.io/spring-boot/4.0/api/java/deprecated-list.html
- Boot 4.1 deprecated API: https://docs.spring.io/spring-boot/4.1/api/java/deprecated-list.html
- Boot 4.2 deprecated API: https://docs.spring.io/spring-boot/4.2/api/java/deprecated-list.html
- Boot 4.2 EnvironmentPostProcessor: https://docs.spring.io/spring-boot/4.2/api/java/org/springframework/boot/EnvironmentPostProcessor.html
- Boot 4.2 SessionProperties: https://docs.spring.io/spring-boot/4.2/api/java/org/springframework/boot/session/autoconfigure/SessionProperties.html
- Boot 4.2 SessionTimeout: https://docs.spring.io/spring-boot/4.2/api/java/org/springframework/boot/session/autoconfigure/SessionTimeout.html
- Boot 4.2 OperationMethod: https://docs.spring.io/spring-boot/4.2/api/java/org/springframework/boot/actuate/endpoint/invoke/reflect/OperationMethod.html
- Boot 4.2 Jackson2JmxOperationResponseMapper: https://docs.spring.io/spring-boot/4.2/api/java/org/springframework/boot/actuate/endpoint/jmx/Jackson2JmxOperationResponseMapper.html

**Important reconciliation:** Do not apply the sentence “deprecations from Spring Boot 4.0 have been removed” as a blanket statement for every API. The target Javadocs show that some APIs marked for removal in 4.2.0 remain in 4.2.1 (notably Jackson2JmxOperationResponseMapper), while other APIs are absent. The exact versioned Javadoc status above takes precedence for symbol-level migration decisions. The OperationMethod discrepancy remains explicitly unresolved pending compile-level verification.


## Boot 4.0 deprecation inventory at the Boot 4.1.4 waypoint

**Evidence:** SOURCE-VERIFIED by comparing the Boot 4.0 and Boot 4.1 versioned Javadoc deprecated lists, checked 2026-12-29. The selected intermediate target is Boot 4.1.4, whose Framework and Boot patch versions are taken from the route BOM.

The Boot 4.1 release notes contain broad language about removing Boot 4.0 deprecations. The versioned Boot 4.1 Javadocs nevertheless continue to list the following APIs deprecated since 4.0, with their stated future removal versions. For migration decisions, the exact versioned API list is more actionable than a blanket release-note sentence.

| Review unit | Boot 4.1.4 Javadoc status | Removal target shown by Javadoc | Action at the 4.1 waypoint |
|---|---|---|---|
| Legacy org.springframework.boot.env.EnvironmentPostProcessor | Still present and deprecated; replacement is org.springframework.boot.EnvironmentPostProcessor. | 4.2.0 | Keep the replacement import in code and service registrations. The legacy type is still present at 4.1; remove reliance before Boot 4.2. |
| SessionProperties.determineTimeout(Supplier<Duration>) | Still present and deprecated; replacement is SessionTimeout. | 4.2.0 | Migrate custom session timeout resolution to SessionTimeout before moving to Boot 4.2. |
| ZipkinWithOpenTelemetryTracingAutoConfiguration | Still present and deprecated. | 4.2.0 | Remove direct imports/exclusions and configure tracing through the supported Micrometer/OpenTelemetry path before Boot 4.2. |
| WebMvcProperties.MatchingStrategy.ANT_PATH_MATCHER | Still present and deprecated; PATH_PATTERN_PARSER is the replacement. | 4.2.0 | Remove the Ant matcher selection before Boot 4.2; review route behavior rather than relying on the old strategy. |
| HttpMessageConverters | Still present and deprecated; client/server converter customizers are replacements. | 4.2.0 | Migrate converter customization to ClientHttpMessageConvertersCustomizer and ServerHttpMessageConvertersCustomizer before Boot 4.2. |
| Jackson2JmxOperationResponseMapper | Still present and deprecated; replacement is JacksonJmxOperationResponseMapper. | 4.2.0 | Prefer the Jackson 3 mapper in new code; the old type remains in the 4.1 API. |
| Jackson2 integration family | Jackson2 auto-configuration, properties, endpoint mapper, JsonComponent/JsonMixin types, serializer/deserializer helpers and Jackson2Tester remain deprecated. | 4.3.0 | Plan the Jackson 3 migration separately; these are not Boot 4.1 removals. |
| JettyVirtualThreadsWebServerFactoryCustomizer() constructor | Still present and deprecated in favor of the constructor accepting JettyServerProperties. | 4.3.0 | Use the constructor accepting JettyServerProperties in custom Jetty configuration. |
| OutputCaptureRule | Still present and deprecated in favor of JUnit 5 OutputCaptureExtension. | No removal version stated in the Javadoc entry. | Migrate JUnit 4 Rule usage to the JUnit Jupiter extension; do not claim it was removed in 4.1. |
| WebServerGracefulShutdownLifecycle.SMART_LIFECYCLE_PHASE | Still present and deprecated in favor of WebServerApplicationContext.GRACEFUL_SHUTDOWN_PHASE. | No removal version stated in the Javadoc entry. | Replace the constant in custom lifecycle ordering; the old constant remains in the 4.1 API. |
| OperationMethod(Method, OperationType) constructor | Boot 4.0 release notes call it deprecated, but Boot 4.1 Javadocs still expose the two-argument constructor without a Deprecated marker and do not show the stated three-argument replacement. | Not stated consistently in the versioned Javadoc. | Record as a source discrepancy; do not automate a constructor replacement or claim it was removed. Verify the exact compile-time artifact and test custom endpoint infrastructure. |

**Official sources:**
- Boot 4.0 deprecated API list: https://docs.spring.io/spring-boot/4.0/api/java/deprecated-list.html
- Boot 4.1 deprecated API list: https://docs.spring.io/spring-boot/4.1/api/java/deprecated-list.html
- Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes

**Conclusion for the route:** The Boot 4.0 deprecated API inventory has now been checked at the Boot 4.1.4 waypoint. The Javadoc-listed APIs above remain present in 4.1.4; the ones marked for removal in 4.2.0 are handled separately in the Boot 4.2.1 reconciliation table above. The OperationMethod statement remains a documented source discrepancy, not a confirmed removal.


## Boot 4.2 Javadoc deprecation inventory — target 4.2.1

**Evidence:** SOURCE-VERIFIED against the Boot 4.2 versioned Javadoc deprecated list, checked 2026-12-29. The following eight review units group related deprecated APIs by migration family. They are deprecated in the Boot 4.2 line for removal in 4.4.0 unless otherwise noted; deprecation does not mean the API is already removed in Boot 4.2.1.

| Review unit | Deprecated API family | Replacement / migration action | Validation |
|---|---|---|---|
| Forwarded-header customization | ConfigurableWebServerFactory.setForwardedRequestHeaders, AbstractConfigurableWebServerFactory.setForwardedRequestHeaders, Jetty/Netty setUseForwardHeaders methods, ForwardHeadersCustomizer and ServerProperties.ForwardHeadersStrategy. | Move to the ForwardedHeaderStrategy model and the newer forwarded-request-header configuration APIs; review proxy trust configuration and server-specific customizers. | Test forwarded scheme/host/port/prefix and trusted proxy behavior on the selected servlet/reactive server. |
| Kafka property builders | KafkaProperties.buildAdminProperties, buildConsumerProperties, buildProducerProperties, buildStreamsProperties and nested buildProperties methods. | Use KafkaConfigBuilder to construct admin, consumer, producer and streams configuration. | Compare generated property maps, custom overrides, security properties and serializer/deserializer settings. |
| AppOptics metrics export | AppOpticsMetricsExportAutoConfiguration and AppOpticsProperties. | No replacement: AppOptics has retired. Remove the exporter dependency/configuration and select a supported metrics backend if the application still requires export. | Verify no AppOptics exporter beans or credentials remain; test the replacement registry/export path. |
| Spring Pulsar Boot integration | PulsarAutoConfiguration, PulsarConnectionDetails, PulsarContainerFactoryCustomizer and PulsarProperties. | Migrate to the Apache Pulsar Spring project (pulsar-spring) and its new coordinates/package names. Boot 4.2 deprecates its integration because the project moved to Apache ownership. | Test client configuration, authentication, schema handling, listener lifecycle, retry and acknowledgement behavior. |
| RabbitProperties helper methods | determineAddresses, determineHost, determinePassword, determinePort, determineUsername, determineVirtualHost and SSL determineEnabled helpers. | No replacement is stated in the Boot 4.2 Javadoc. Treat these as deprecated helper APIs; do not invent replacements. Prefer the public configuration properties and supported connection factory APIs. | Compile custom RabbitProperties callers and test connection URI/credentials/TLS resolution. |
| RestTemplate infrastructure | RestTemplateAutoConfiguration, RestTemplateBuilderConfigurer, RestTemplateObservationAutoConfiguration, ObservationRestTemplateCustomizer, RestTemplateBuilder, RestTemplateCustomizer and RestTemplateRequestCustomizer. | Migrate toward RestClientAutoConfiguration, RestClientBuilderConfigurer, RestClientObservationAutoConfiguration, ObservationRestClientCustomizer, RestClient.Builder and RestClientCustomizer. | Test request factories, timeouts, proxy, interceptors, observations, error handling and URI building. |
| RestTemplate test support | MockServerRestTemplateCustomizer, RootUriRequestExpectationManager, AutoConfigureTestRestTemplate and TestRestTemplate. | Use MockServerRestClientCustomizer, AutoConfigureRestTestClient and RestTestClient where appropriate. Some old helpers have no direct replacement. | Rework test setup and verify request expectations, root URI, error responses and client lifecycle. |
| Jetty virtual-thread customizer constructor | JettyVirtualThreadsWebServerFactoryCustomizer() no-argument constructor. | Use the constructor accepting JettyServerProperties. | Compile custom Jetty factory customizers and test virtual-thread enablement/configuration. |

**Official source:** https://docs.spring.io/spring-boot/4.2/api/java/deprecated-list.html

**Important:** These eight units complete the curated Boot 4.2 Javadoc deprecation-family review. They do not complete a full Boot 4.2 public API additions/removals signature diff. The separate audit unit for that broader diff remains open. The RestTemplate/Pulsar/forwarded-header changes are also described in the release-note and ecosystem sections above; this table adds the exact versioned Javadoc deprecation status and future removal horizon.


## Spring Security 7.1 API and behavior inventory — route target 4.1.4

**Managed line:** Spring Security 7.1.x in the Boot 4.1.4 dependency set.  
**Official source:** https://docs.spring.io/spring-security/reference/7.1/whats-new.html  
**Evidence:** SOURCE-VERIFIED against the versioned 7.1 What's New page on 2026-12-29.

| Area | Exact change | Migration impact and validation |
|---|---|---|
| Core IP matching | Adds `InetAddressMatcher`. | Use the supported matcher rather than custom string-based IP matching where appropriate. Test IPv4, IPv6, CIDR and malformed address behavior in authorization rules. |
| Multi-factor authorization | Adds `AllRequiredFactorsAuthorizationManager.anyOf`. | Review factor-combination semantics in custom MFA authorization. Test users with each required factor and partial factor completion. |
| Conditional authorization | Adds `ConditionalAuthorizationManager`. | Can express authorization conditions through the new manager abstraction. Test both condition-true and condition-false paths and ensure denial remains the default. |
| Programmatic MFA | Adds `when` and `withWhen` conditions to `AuthorizationManagerFactories.multiFactor()`; adds `MultiFactorCondition.WEBAUTHN_REGISTERED` for conditional MFA. | Review programmatic MFA policies and WebAuthn enrollment state. Test enrolled and non-enrolled users, step-up authentication and session transitions. |
| CORS preflight | Adds `PreFlightRequestFilter` support. | Revisit custom CORS/security filter ordering. Test OPTIONS preflight through the actual SecurityFilterChain and confirm it does not bypass unrelated authorization rules. |
| OAuth opaque-token introspection | Adds `RestClientOpaqueTokenIntrospector`. | Review HTTP client customization, timeouts, proxy, TLS and form request behavior. Test token introspection against the real authorization server or a representative stub. |
| WebAuthn events | Adds authentication event publication for WebAuthn. | Update audit/event listeners only if they need WebAuthn-specific outcomes. Test successful, failed and registration/authentication lifecycle events. |
| Authentication challenge header | Includes charset in the `WWW-Authenticate` header. | Tests or clients asserting the exact header string may need adjustment. Validate challenge parsing with supported clients and character encodings. |

## Spring Security 7.2 API and behavior inventory — route target 4.2.1

**Managed line:** Spring Security 7.2.x in the Boot 4.2.1 dependency set.  
**Official source:** https://docs.spring.io/spring-security/reference/7.2/whats-new.html  
**Evidence:** SOURCE-VERIFIED against the versioned 7.2 What's New page on 2026-12-29.

| Area | Exact change | Migration impact and validation |
|---|---|---|
| One-Time Token authentication | Account-status checks become opt-in. | This is a security-relevant default change. Explicitly configure account-status validation if the application requires disabled/locked/expired account checks during OTT authentication. Test enabled, disabled, locked and expired accounts; do not assume prior checks still run. |
| Reactive firewall HTTP methods | Spring Framework `HttpMethod.valueOf` now normalizes casing. `StrictServerWebExchangeFirewall` therefore no longer treats lower-case variants such as `get` as a distinct non-canonical method; such requests are processed as the canonical method. | Applications relying on rejection of non-canonical method casing must add an explicit validation layer if that policy is required. A custom `ServerExchangeRejectedHandler` is no longer invoked for this case. Test uppercase, lowercase and mixed-case methods. |
| Reactive OAuth resource server | Adds `authenticationSuccessHandler` to the reactive Resource Server DSL. | Review success-handler customization and preserve the intended reactive security context/session behavior. Test successful authentication and failure paths in WebFlux. |
| Opaque-token introspection request | `RestClientOpaqueTokenIntrospector` and `SpringOpaqueTokenIntrospector` now set `Content-Type: application/x-www-form-urlencoded`; adds `setRequestBodyCustomizer` to `RestClientOpaqueTokenIntrospector`. | Introspection endpoints or test stubs asserting prior headers/body encoding may need updates. Verify form encoding, custom body parameters, content type and authorization-server interoperability. |

## Spring for Apache Kafka 4.1 API and behavior inventory — route target 4.1.4

**Managed line:** Spring Kafka 4.1.4 in the Boot 4.1.4 BOM.  
**Official source:** https://docs.spring.io/spring-kafka/reference/4.1/whats-new.html  
**Evidence:** SOURCE-VERIFIED against the versioned 4.1 What's New page on 2026-12-29.

| Area | Exact change | Migration impact and validation |
|---|---|---|
| Listener acknowledgment | `@KafkaListener.ackMode` overrides the factory default and supports SpEL/property placeholders. | Test per-listener commit mode and ensure it does not unintentionally change transaction/offset timing. |
| Share acknowledgment | Boolean explicit-share-ack setting is superseded by `ShareAckMode` (`EXPLICIT`, `MANUAL`, `IMPLICIT`); deprecated boolean maps true to MANUAL and false to EXPLICIT. | Migrate custom configuration to the enum; test each mode, lock duration and recovery semantics. |
| Share consumer commits | Adds `syncShareCommits`; synchronous commit remains default, false selects asynchronous commit. | Only opt into async after validating throughput and acceptable acknowledgment durability lag. |
| Share consumer error handling | Adds poll-level deserialization/corrupt-record handling and listener recoverer decisions ACCEPT, RELEASE or REJECT. | Test malformed records and listener exceptions; ensure rejected/released records behave as intended and the consumer remains live. |
| Share consumer lifecycle | Adds share-consumer stopping and failed-to-start lifecycle events; stopped event carries NORMAL, ABNORMAL or ERROR reason. | Update lifecycle observers if they manage resources or operational alerts. Test startup failure cleanup and idempotent event handling. |
| Share lock renewal | Adds `ShareAcknowledgment.renew()`. | Use only when processing may exceed broker acquisition-lock duration. Test lock renewal, duplicate delivery and acknowledgment boundaries. |
| Retry-topic naming | Default `sameIntervalTopicReuseStrategy` changes from MULTIPLE_TOPICS to SINGLE_TOPIC. | Review pre-provisioned retry topics, retention, consumer groups and deployment automation; explicitly set the old strategy only if required. |
| Kafka Streams DLQ | Adds native recovering deserialization/processing/production exception handlers and `KafkaStreamsDeadLetterDestinationResolver`; deprecates the old recoverer constant in favor of `RECOVERER`. | Review DLQ destination strategy and update deprecated constant use. Test each failure class and dead-letter routing. |
| Kafka Streams group protocol | `StreamsBuilderFactoryBean` supports `groupProtocol` selection. | Keep the default unless the broker and application intentionally adopt the newer streams protocol; test rebalance and rolling-upgrade behavior. |
| Batch error handling | `FailedBatchProcessor` adds `setBackOffFunction` and `setResetStateOnExceptionChange`; reset-state default remains false for batch processing. | Explicitly set the desired reset behavior and test transitions between exception types. |
| KafkaAdmin cluster lookup | Adds `clusterIdRetryInterval`, default five minutes after a failed lookup; `Duration.ZERO` restores per-call retry. | Review startup/offline-broker and observation behavior; avoid repeated blocking cluster-id lookups on every record unless deliberate. |

## Spring for Apache Kafka 4.2 API and behavior inventory — route target 4.2.1

**Managed line:** Spring Kafka 4.2.1 in the Boot 4.2.1 BOM.  
**Official source:** https://docs.spring.io/spring-kafka/reference/4.2/whats-new.html  
**Evidence:** SOURCE-VERIFIED against the versioned 4.2 What's New page on 2026-12-29.

| Area | Exact change | Migration impact and validation |
|---|---|---|
| Kafka client and tests | Requires Kafka clients 4.4.0. `spring-kafka-test` now transitively includes Kafka test fixtures and BouncyCastle `bcpkix-jdk18on`; embedded broker registers BouncyCastle as a JCA provider. | Align direct Kafka client overrides and inspect test classpaths for legacy `bcprov-jdk15on`, `bcpkix-jdk15on` or `bc-fips` duplicates. Test embedded broker startup and cryptographic provider selection. |
| Container lifecycle metrics | Adds Micrometer start/stop counters; 4.2.1 adds counters for share containers, once per container regardless of concurrency. | Update dashboards/alerts to consume the new counters and avoid assuming counts equal consumer-thread starts. |
| KafkaAdmin on factory | `AbstractKafkaListenerContainerFactory.setKafkaAdmin(KafkaAdmin)` applies the configured admin to created containers for cluster-id observation. | Review factory-level admin configuration and test cluster-id observation with unavailable brokers. |
| Async listener shutdown | Adds `awaitAsyncResultsOnStop` for `CompletableFuture`, `Mono` and Kotlin suspend results; default false. Outstanding work is awaited within shutdown timeout, then cancelled/unacknowledged work is redelivered. | If enabling, test graceful shutdown, timeout, offset commit and redelivery semantics under slow async handlers. |
| Partition-scoped error state | Adds `CommonErrorHandler.clearThreadStateFor(Collection<TopicPartition>)`; successful batches clear only the affected partitions' retry state. | Custom stateful error handlers should override the method when they maintain partition-specific state. Test interleaved healthy and failing partitions. |
| Bounded recovery failures | Adds `setMaxRecoveryFailures(int)` to record error recovery paths. At the limit, a record is logged and treated as recovered so the consumer advances even though the recoverer failed. Default is unlimited. | This can skip a record after repeated failed recovery. Configure only with explicit operational acceptance, alert on `recoveryFailed()`, and test DLT outage behavior. |
| Batch dead-letter routing | Batch recovery now checks that the destination partition exists. Custom `DeadLetterPublishingRecoverer` subclasses overriding only the two-argument `accept` method may no longer be called; override the three-argument method for these paths. | Test batch recovery with missing DLT partitions and update custom subclass overrides. |
| Delivery-attempt header | `CommonDelegatingErrorHandler` supports `KafkaHeaders.DELIVERY_ATTEMPT` when its default/delegate handler supports it. | Test header presence across every delegate configuration and downstream retry logic. |
| Leader epoch in offsets | Committed offsets include leader epoch; with `auto.offset.reset=none`, log truncation can raise `LogTruncationException`. | Review custom offset providers and recovery behavior after unclean leader election/log truncation. |
| Listener observation tags | Batch listener observations align with non-batch low-cardinality tags; optional values use `none`. Existing batch metrics change from legacy `name/result/exception` tags to observation `messaging.*`/error tags. | Update Prometheus queries, dashboards, alerts and recording rules. Validate cardinality and label-set assumptions for listeners with and without consumer groups. |
| Share consumer telemetry and renewal | Adds client instance ID lookup and automatic acquisition-lock renewal in EXPLICIT mode; renewal invokes listeners on a separate dispatch thread. | Test telemetry correlation, thread-safety of listener code, ordering, lock expiry and acknowledgment behavior. |
| Share consumer conversion | `ShareKafkaListenerContainerFactory` supports `RecordMessageConverter`. | Validate custom converter selection, header mapping and payload type conversion for share listeners. |

**Kafka 4.2 test-scope warning:** the Kafka 4.2 documentation describes changes that affect both API behavior and operational observability. Do not treat a green compile as sufficient: re-run consumer lifecycle, retry/DLT, offset recovery, metrics and shutdown tests.


## Spring Boot 4.0 and 4.1 public API removal and package-move inventory

**Official sources:**  
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide  
- https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes

**Evidence:** SOURCE-VERIFIED against the 4.0 migration guide and 4.1 release notes on 2026-12-29. This inventory records migration-sensitive public API and integration changes; it is not a generated full-signature diff of every artifact.

| Area | Boot 4.0 / 4.1 change | Required migration and validation |
|---|---|---|
| Boot 3.x deprecated APIs | Classes, methods and properties deprecated in Boot 3.x are removed in Boot 4.0. | Compile against 4.0 with warnings/errors reviewed; search source, reflection, service registrations and test fixtures for removed symbols. Use the 3.5 migration guide and versioned Javadocs rather than assuming binary compatibility. |
| Undertow | Undertow server support and its starter are removed because Boot 4 requires Servlet 6.1 and Undertow was not compatible with that baseline. | Move to a supported Servlet 6.1 server (Tomcat or Jetty) and re-test servlet filters, multipart, sessions, HTTP/2, TLS and container-specific behavior. |
| Reactive Pulsar | Boot no longer manages the reactive Pulsar client; reactive Pulsar auto-configuration is removed. | Remove reactive Pulsar assumptions and use the supported non-reactive client or a separately maintained integration if the application needs reactive semantics. Verify listener lifecycle, backpressure and transaction behavior. |
| Executable archive launch scripts | Embedded executable uber-jar launch scripts are removed. | Keep the Boot executable archive and launch with `java -jar`, or move OS service/container startup to an external launcher such as the Gradle application plugin. Test permissions, service startup and environment propagation. |
| Spring Session integrations | Direct Boot support for Spring Session Hazelcast and Spring Session MongoDB is removed after ownership moved to the respective project teams. | Add the separately maintained integration and configure it explicitly. Test session serialization, expiration, index/collection layout, failover and cleanup. |
| Spock | Boot's Spock integration is removed in Boot 4.0 due to Groovy 5 compatibility at that point. | Use supported JUnit Jupiter integration or a compatible Spock release/integration once verified. Do not retain the old Boot Spock test integration by transitive dependency accident. |
| Bootstrap API packages | `BootstrapRegistry` and related classes move from `org.springframework.boot` to `org.springframework.boot.bootstrap`. | Update imports and any direct type references in custom bootstrap initializers and tests. |
| EnvironmentPostProcessor | The preferred `EnvironmentPostProcessor` type moves from `org.springframework.boot.env` to `org.springframework.boot`; the legacy form remains temporarily deprecated in 4.0. | Update imports and `spring.factories` registrations together. Verify discovery and execution order in a packaged executable jar. |
| PropertyMapper | `alwaysApplyingWhenNonNull()` is removed. Null source values no longer invoke adapter/predicate methods by default; `always()` opts into mapping null. | Replace old calls and test both null and non-null source values. A mapper that previously wrote null to a destination may now leave the destination unchanged unless `always()` is used. |
| Nullability annotations | Boot 4 adds JSpecify nullability annotations and removes support for legacy Spring nullability annotations such as `org.springframework.lang.Nullable` and `javax.annotation.NonNull` in affected integrations. | Update Kotlin and null-checker compilation, imports and annotations. Test Java API null contracts and Kotlin call sites; do not mechanically convert without checking semantics. |
| Message converters | Boot's `HttpMessageConverters` is deprecated; contributing arbitrary `HttpMessageConverter` beans to the context is no longer the supported customization route. | Use `ClientHttpMessageConvertersCustomizer` and `ServerHttpMessageConvertersCustomizer` to configure client/server converters independently. Test converter ordering, media types and request/response serialization. |
| Test bean overrides | Boot `@MockBean` and `@SpyBean` support is removed in favor of Framework `@MockitoBean` and `@MockitoSpyBean`. | Replace annotations and move shared mocks out of `@Configuration` classes because the new annotations are intended for test-class fields/type-level configuration. Re-test context caching and qualifiers. |
| Kafka Streams customization | Boot's `StreamBuilderFactoryBeanCustomizer` is removed in favor of Spring Kafka's `StreamsBuilderFactoryBeanConfigurer`. | Migrate customizers and account for the new configurer's `Ordered` default of 0. Test ordering when several configurers are registered. |
| Retry infrastructure | Spring Kafka and Spring AMQP retry features move from Spring Retry to Spring Framework retry APIs. Boot's retry property `spring.kafka.retry.topic.backoff.random` is removed in favor of `spring.kafka.retry.topic.backoff.jitter`; AMQP customization moves to `RabbitTemplateRetrySettingsCustomizer` and `RabbitListenerRetrySettingsCustomizer`. | Replace property and customizer usage. Test backoff distributions, retry classification, listener/template behavior and exception propagation. |
| Spring Batch metadata default | Boot 4's regular `spring-boot-starter-batch` now selects the simplified in-memory repository mode; JDBC metadata requires `spring-boot-starter-batch-jdbc`. | If the application previously relied on persisted job/step metadata, explicitly migrate to the JDBC starter and verify schema initialization, restartability and operational retention. |
| Boot 4.1 layertools | The deprecated layertools jar mode is removed in Boot 4.1; the `tools` jarmode provides replacement functionality. | Replace layertools extraction scripts with `jarmode=tools` commands and test layered image construction and deployment scripts. |
| Maven test/AOT skipping | Boot Maven plugin no longer treats `-DskipTests` as the switch to skip test AOT processing; it uses `maven.test.skip`. | Update CI commands intentionally. Verify both ordinary test skipping and full test-compilation skipping, and confirm AOT behavior is what the build expects. |
| Spring Data JPA bootstrap | Deferred repository bootstrap now fails if a suitable `AsyncTaskExecutor` is unavailable; lazy mode no longer configures the bootstrap executor by default. | For `deferred`, provide a suitable executor. Re-test startup and lazy/deferred repository initialization under the actual application context. |
| Reactor HTTP client builder defaults | `ReactorClientHttpRequestFactoryBuilder` and `ReactorClientHttpConnectorBuilder` align defaults with Framework, including applying system proxy properties. | Use `withHttpClientDefaults` or `withoutHttpClientDefaults` when custom behavior is required. Re-test proxy, TLS, connection pool and timeout behavior. |

## Spring Boot 4.2 public API and integration migration inventory

**Official source:** https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes  
**Evidence:** SOURCE-VERIFIED against the Boot 4.2.0 release notes and Boot 4.2.1 versioned Javadocs on 2026-12-29.

| Area | Exact change | Migration and validation |
|---|---|---|
| RestTemplate infrastructure | Boot's RestTemplate auto-configuration, builder/customizer and observation infrastructure is deprecated for removal; RestClient is the replacement. | Move to `RestClient.Builder` and `RestClientCustomizer`; update test setup to `RestTestClient` where appropriate. Verify interceptors, request factories, timeouts, proxy, observations and error handling. |
| TestRestTemplate | Boot's `TestRestTemplate` support is deprecated; `RestTestClient` is the recommended test direction. | Use `@AutoConfigureRestTestClient` and validate mock-transport and live-server test behavior. |
| Pulsar integration | Boot's Apache Pulsar integration and starter are deprecated after the project moved to Apache ownership. | Follow the Apache Pulsar Spring migration guide and validate client properties, authentication, transactions, schema and listener lifecycle. |
| AMQP starter and package split | Existing RabbitMQ AMQP 0-9-1 module moves from `spring-boot-amqp` to `spring-boot-rabbitmq`, with package root `org.springframework.boot.rabbitmq`. The `spring-boot-starter-amqp` now means generic AMQP 1.0; dedicated starters distinguish RabbitMQ 0-9-1 and RabbitMQ AMQP 1.0. | Choose the protocol explicitly: `spring-boot-starter-rabbitmq` for RabbitMQ AMQP 0-9-1, `spring-boot-starter-amqp-rabbitmq` for RabbitMQ AMQP 1.0, or generic `spring-boot-starter-amqp`. Keep `spring.rabbitmq.*` properties where applicable; update imports, test starters and module exclusions. |
| Forwarded header API | `server.forward-headers-strategy` is deprecated in favor of `server.request.header.forwarded.strategy`; Jetty/Reactor Netty `setUseForwardHeaders(boolean)` is deprecated in favor of `setForwardedRequestHeaders(ForwardedRequestHeaders)`. | Migrate configuration and custom server-factory code. Explicitly test RFC 7239 versus X-Forwarded headers, trusted proxy boundaries, prefix handling and startup failures on unsupported server combinations. |
| MVC path matching | `spring.mvc.pathmatch.matching-strategy` is deprecated with no replacement because path matching is no longer configurable. | Remove the property and any custom Ant-vs-PathPattern selection. Re-test route patterns, encoded paths, trailing slash behavior and static resources. |
| Tomcat servlet properties | Servlet-specific properties move under `server.tomcat.servlet.*`; relative redirects now default to true. | Rename the three affected properties and set the new value explicitly if old absolute redirect behavior is required. Test redirects behind reverse proxies and context roots. |
| Kafka configuration builders | `KafkaProperties.buildAdminProperties`, `buildConsumerProperties`, `buildProducerProperties`, `buildStreamsProperties` and related builders are deprecated in favor of `KafkaConfigBuilder`. | Migrate custom property assembly and compare the final maps, especially security, serializers, client IDs and listener/template overrides. |
| RabbitProperties helper methods | Several `RabbitProperties.determine…` helpers are deprecated with no replacement stated. | Remove direct calls where possible; use public configuration properties and supported connection-factory APIs. Do not create an assumed replacement method. |
| AppOptics | AppOptics metrics export support is deprecated with no replacement because the service is retired. | Remove exporter configuration/dependencies and select a currently supported metrics backend. |
| Maven plugin test classpath | `useTestClasspath` is deprecated and replaced by `testClasspath` with values `off`, `dependencies`, or `all`. | Update Maven plugin configuration and verify the intended main/test classes and test-scoped dependencies are available for `run` and `start`. |
| Buildpack compatibility | Maven and Gradle plugins compare builder/run-image OS distribution labels rather than deprecated stack IDs. | Review custom builder/run images and ensure distribution labels align. Do not rely on legacy stack IDs to suppress compatibility warnings. |
| JAR metadata | Boot Maven/Gradle plugins exclude application `META-INF/additional-spring-configuration-metadata.json` from executable jars and wars. | If downstream tooling expects this metadata inside the packaged artifact, verify the packaging change and supply metadata through a supported mechanism. |

## Spring Data 2026.0 and 2026.1 API/behavior inventory

**Official sources:**  
- https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.0-Release-Notes  
- https://github.com/spring-projects/spring-data-commons/wiki/Spring-Data-2026.1-Release-Notes

**Managed train mapping:** Boot 4.1.4 uses Spring Data 2026.0 / module generation 4.1.x; Boot 4.2.1 uses Spring Data 2026.1 / module generation 4.2.x. Confirm the exact patch module versions from the selected Boot BOM rather than copying the train label into individual dependencies.

| Train / module | API or behavior change | Migration impact and validation |
|---|---|---|
| 2026.0 — Commons 4.1 | Adds type-safe `PropertyPath.of(…)` and `PropertyReference.of(…)` Java/Kotlin APIs alongside string-based paths. | Prefer method-reference paths for refactor-safe sorting and query paths. Test nested property paths, overloaded accessors and Kotlin property references. |
| 2026.0 — Web projections | Projection method parameters now require `@ProjectedPayload`; the release initially logs non-annotated usage to guide migration. | Annotate intended projection parameters explicitly. Add MVC/WebFlux request tests for annotated and unannotated interfaces so proxying is not assumed. |
| 2026.0 — JDBC/R2DBC | Adds single-statement aggregate-root upsert when the identifier is already known; `@ReadOnlyProperty` insert-only columns remain untouched on update. | Validate dialect-specific SQL and transaction behavior. The API requires an assigned ID, does not apply optimistic locking via `@Version`, and SQL Server requires `IDENTITY_INSERT` enabled. Do not substitute upsert for version-checked update semantics. |
| 2026.0 — MongoDB | Adds `MongoOperations.bulkWrite(…)` supporting mixed insert/update/delete operations across collections in one request; multi-collection bulk writes require MongoDB 8.0+. | Gate multi-collection usage on server version; test ordered/unordered failure handling and partial bulk results. |
| 2026.0 — Redis | Adds annotation-driven Pub/Sub endpoints with `@EnableRedisListeners` and `@RedisListener`; adds value-based compare-and-set/delete command specifications and optional FLUSHDB cache reset behavior. | Test listener container lifecycle, topic/pattern subscriptions, serialization/conversion and authorization. Treat FLUSHDB as destructive and verify database isolation before enabling. |
| 2026.0 — Jedis | Spring Data Redis migrates from `Jedis`/`JedisCluster` to `UnifiedJedis`, `RedisClient` and `RedisClusterClient`; constructors accepting old Jedis types are deprecated for removal in the next major revision. | Update custom connection integrations and constructor calls. Re-test pooling, transaction/pipeline behavior, cluster routing and resource ownership because UnifiedJedis manages its own pool/state. |
| 2026.1 — JPA 4.2 | Explicit `@Query(name=…)` or `@Query(countName=…)` references to missing named queries now fail repository initialization with `QueryCreationException` rather than silently falling back to a derived query. | Validate every explicit named query and count query at startup. Remove `countName` only when derived count generation is intended; the implicit `<name>.count` convention remains distinct. |
| 2026.1 — Redis expiration | `Expiration.from(Duration)` consistently maps zero/sub-millisecond and most negative durations to zero expiry (immediate expiration); exactly -1 second maps to persistent. `Expiration.fromOrPersistent(…)` retains previous behavior. | Audit code that passes zero/negative durations. Add tests for zero, sub-millisecond, -1 second and positive values to prevent keys from expiring unexpectedly. |
| 2026.1 — Redis JSON | Adds `RedisJsonTemplate` with JSONPath v2 support. | Confirm Redis server/module support and test JSON path reads, writes, updates, serialization and error behavior before adopting. |
| 2026.1 — Jedis cluster internals | Internal cluster callback interfaces migrate toward `UnifiedJedis`; applications directly using `JedisMultiKeyClusterCommandCallback` or `JedisClusterCommandCallback` must update. | Search for direct references to these internal callback types; avoid depending on internal interfaces in new code. |
| 2026.1 — Redis listener notifications | Subscription notifications are forwarded to `@RedisListener` beans when the bean implements `SubscriptionListener`. | Validate listener lifecycle and notification handling if the same bean also receives normal message payloads. |

## Spring AMQP 4.1/4.2 and Spring Batch 6.1 API/behavior inventory

**Official sources:**  
- https://docs.spring.io/spring-amqp/reference/4.1/whats-new.html  
- https://docs.spring.io/spring-amqp/reference/4.2/whats-new.html  
- https://docs.spring.io/spring-batch/reference/6.1/whatsnew.html

### Spring AMQP 4.1 and 4.2

| Version | API/behavior change | Migration impact and validation |
|---|---|---|
| 4.1 | Introduces `spring-amqp-client` for generic AMQP 1.0 protocol support. | Distinguish generic AMQP 1.0 from RabbitMQ AMQP 0-9-1 and RabbitMQ-specific AMQP 1.0 clients. Verify protocol, broker, client module, authentication, TLS, delivery and settlement semantics. |
| 4.2 | RabbitMQ 4.4+ quorum queues support producer-scheduled delayed messages through `x-opt-delivery-time`; `MessageProperties` adds `setDeliveryTime(Instant/long)` and corresponding getters. Old delayed-message-exchange plugin APIs are deprecated for removal. | Prefer native delayed delivery when broker support is confirmed. Test queue type, broker version, delivery timing and migration from the delayed-message plugin. |
| 4.2 | `AmqpAdmin` adds `declareExchanges()`, `declareQueues()` and `declareBindings()`; RabbitAdmin declares them on one channel. | Use bulk declaration where it reduces broker round trips; test idempotence, partial declaration failures and permissions. |
| 4.2 | `@RabbitListener` adds per-listener `batchSize()` and `batchReceiveTimeout()` overrides. | Review listener-specific batching against container defaults. Test throughput, latency, partial batches and acknowledgment behavior. |
| 4.2 | Adds `AbstractRoutingAmqpConnectionFactory` and `SimpleRoutingAmqpConnectionFactory` in `spring-rabbitmq-client`. | Test lookup-key resolution, connection lifecycle, cache behavior, routing fallback and shutdown across all configured factories. |
| 4.2 | `RestClientNodeLocator` becomes the default non-reactive node locator; `RestTemplateNodeLocator` is deprecated. | Review custom queue-affinity configuration and RestClient HTTP settings; test management API authentication, TLS, proxy and timeouts. |
| 4.2 | Stateless retry interceptors add `RetryListener` registration. | Add retry event observation only if needed; test listener callbacks for success, recovery and exhausted retries. |
| 4.2 | Listener replies propagate observation trace context when observation is enabled. | Verify trace continuity and baggage across request/reply flows; ensure observation remains opt-in/configured as intended. |

### Spring Batch 6.1

| Area | API/behavior change | Migration impact and validation |
|---|---|---|
| Async processing package | `AsyncItemProcessor`, `AsyncItemWriter` and `ChunkTaskExecutorItemWriter` move into `spring-batch-core` under `org.springframework.batch.core.step.item`; integration-module counterparts remain deprecated subclasses. | Update imports and remove the unnecessary `spring-batch-integration` dependency if it was present only for these classes. Re-test asynchronous item processing and chunk ordering. |
| JDBC DAO constructors | JDBC repository DAOs migrate to `JdbcClient`; direct no-argument DAO construction is removed, making this source/binary breaking for code that instantiates these DAOs. | Pass a `JdbcClient` to the new constructors. Replace `setJdbcTemplate(JdbcOperations)` and `getJdbcTemplate()` with constructor injection and `getJdbcClient()`. |
| Job parameter injection | Adds `@JobParameter` for injecting job parameters into job/step-scoped beans. | Prefer the typed annotation over manual SpEL when it fits; test required/optional values, type conversion and scope activation. |
| Remote chunking | Adds `RemoteChunkingManagerBuilder`; older `RemoteChunkingManagerStepBuilder` and factory are deprecated for removal in Batch 7.0. | Migrate manager construction and test request/reply channels, transaction boundaries, worker failures and restart behavior. |
| JSON line mapping | `JsonLineMapper` becomes generic/library-agnostic; old no-arg and `JsonMapper` constructors are deprecated in favor of `JsonObjectUnmarshaller`. Raw-type direct callers may face source/binary changes; parse errors are wrapped in `ParseException`. | Declare generic types explicitly and supply an unmarshaller. Update exception assertions and test malformed JSON, mapping and line-number diagnostics. |
| Trusted Avro classes | Avro 1.12.2 reflection-based serialization/deserialization requires trusted classes. | Configure a narrow trusted-class policy; test allowed application types and rejection of untrusted classes. |
| Reader/writer builders | Adds `ResourcesItemReaderBuilder` and `PageableItemReader`; resource patterns can be supplied directly to `MultiResourceItemReaderBuilder`. Builders for stateful readers/writers no longer require explicit names when `saveState=true`. | Test resource resolution, paging stability, restart state and generated/default names; retain explicit names if operational metadata compatibility depends on them. |
| Builder compile-time safety | Mutually exclusive builder configuration methods are tightened to prevent invalid combinations. | Recompile custom builder chains and update calls that combined incompatible strategies; add tests for the intended strategy. |
| Repository writer | `RepositoryItemWriter` adds flushing support. | Verify flush behavior with transaction boundaries and persistence context; avoid assuming flush equals commit. |
| MongoDB job repository | Adds configurable collection prefix, default `BATCH_`. | Confirm collection naming and shared-database isolation; use a distinct prefix when multiple applications share the same database. |
| Deprecations scheduled for Batch 7.0 | Derby support; legacy date/time converters; `StepExecution`/ `JobExecution` ID/parameter accessors; reader/writer setter configuration; old async integration package types; JDBC template DAO methods; old remote-chunking builders; old JsonLineMapper constructors; count methods replaced by `countJobInstances` and `countStepExecutions`. | Remove these deprecated calls during the Boot 4.2 migration rather than waiting for Batch 7.0. Use the replacement methods/constructors and verify job restart, metadata, conversion and repository query behavior. |

**Cross-project validation required:** When the application uses Data, AMQP or Batch, test against the actual database/broker/server versions. Release-note API inventories identify compatibility-sensitive behavior; they do not establish that the application's selected vendor/version supports every feature.
