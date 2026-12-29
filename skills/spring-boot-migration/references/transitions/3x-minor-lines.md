# Transitions Within Spring Boot 3.x

## Covered feature releases

3.0 → 3.1 → 3.2 → 3.3 → 3.4 → 3.5.

Review each feature release in order. The summaries below identify migration-sensitive highlights; they are not exhaustive replacements for the official release notes and patch notes.

## 3.0 → 3.1

### Migration-sensitive changes
- Boot 3.1 removes dependency management for Apache HttpClient 4. Spring Framework 6 RestTemplate support is for HttpClient 5; applications still relying on HttpClient 4 should move to HttpClient 5 and verify the request factory.
- ServletRegistrationBean and FilterRegistrationBean now fail with IllegalStateException when registration fails rather than only logging a warning. Use setIgnoreRegistrationFailure(true) only if the prior behavior is deliberately required.
- The spring-boot-starter-parent now uses maven.compiler.release instead of maven.compiler.source and maven.compiler.target. Remove old properties where they conflict and use release configuration.
- Health group membership is validated at startup. Invalid indicator names can now prevent startup; correct the names rather than disabling validation as a first response.
- Review the updated Git Commit ID Maven Plugin version property.
- Dependency generations move across Spring Security 6.1, Spring Data 2023.0, Spring Framework 6.0.x, Hibernate 6.2, Micrometer 1.11 and other libraries. Let the Boot BOM manage versions and test custom overrides.

### New capabilities to assess
- Service Connections and ConnectionDetails.
- Docker Compose development-time service management.
- Improved Testcontainers integration.
- Different console/file logging thresholds.
- ActiveMQ client auto-configuration restored (not embedded broker support).

Official notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes

## 3.1 → 3.2

### Migration-sensitive changes
- Spring Framework 6.1 no longer attempts to infer method parameter names by parsing bytecode. Ensure compilation uses the -parameters option where constructor/method parameter name discovery is required.
- H2 moves to 2.2; assess whether existing local/test database files require export/import migration.
- Jetty 12 is supported and Jetty 11 is no longer supported as an embedded server. Remove older Jetty or Servlet API overrides where appropriate.
- The default OTLP tracing endpoint is removed; configure management.otlp.tracing.endpoint explicitly if an exporter should be auto-configured.
- Oracle UCP no longer defaults validateConnectionOnBorrow to true; configure it explicitly if required.
- Deprecated APIs from Boot 3.0 are removed in 3.2. Resolve them before upgrading.
- Review changes to auto-configured user-details services when OAuth2 client/resource-server or SAML dependencies are present.

### New capabilities and deprecations
- RestClient support.
- Java 21 virtual-thread support, opt-in through spring.threads.virtual.enabled.
- Spring for Apache Pulsar support.
- Micrometer tracing correlation IDs in logs.
- SSL bundle reload support and other observability improvements.
- OkHttp 3 support is deprecated in favor of OkHttp 4.
- Several older executor/listener registration properties and APIs are deprecated; review the exact release notes.

Official notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.2-Release-Notes

## 3.2 → 3.3

### Migration-sensitive changes
- Jersey metrics support in Micrometer moves toward Jersey's jersey-micrometer module. If Jersey observations/metrics are customized, replace old Jersey tag-provider customization with observation conventions as documented.
- Dependency management for Dropwizard Metrics is removed. Declare an explicit version if the application directly uses it.
- Flyway 10 is more modular; database-specific Flyway modules may be required for the database in use.
- Prometheus client support has multiple module choices. Verify the selected Micrometer registry module and Prometheus client generation against the exact Boot 3.3 patch and official notes.
- Review the new Cassandra driver coordinates; the driver moved from com.datastax.oss to org.apache.cassandra.
- Review Jetty starter behavior if JNDI is used; jetty-jndi is no longer included by default.

### New capabilities to assess
- CDS-friendly packaging and tools jarmode support.
- Prometheus 1.x support.
- SBOM Actuator endpoint.
- Base64 resources in properties/YAML.
- SSL SNI for embedded web servers.
- Service connections for Artemis and LDAP.
- WebSocket virtual-thread support.
- Security and observability auto-configuration improvements.

### Deprecations
- Zipkin RestTemplate/WebClient customizers move to ZipkinHttpClientBuilderCustomizer.
- Layertools jarmode commands and related layer-tools configuration move toward tools jarmode.
- Actuator ServletEndpoint, ControllerEndpoint and RestControllerEndpoint annotations are deprecated in favor of the Endpoint/ReadOperation/WriteOperation model.

Official notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.3-Release-Notes

## 3.3 → 3.4

### Migration-sensitive changes
- RestClient and RestTemplate HTTP client factory selection changes. If no client library is present, the JDK HttpClient factory may be selected instead of the previous simple URLConnection factory. Review spring.http.client.factory and request behavior.
- Bean Validation for @ConfigurationProperties now follows cascaded validation rules. Add @Valid to nested properties where validation should cascade.
- @ConditionalOnBean and @ConditionalOnMissingBean behavior changes when annotation matching is specified; make the intended bean type explicit where necessary.
- Graceful shutdown is enabled by default for embedded web servers. Set server.shutdown=immediate only if immediate shutdown is intentionally required.
- The default Cloud Native Buildpacks builder changes to a tiny builder. It has no shell and fewer system libraries; verify startup scripts, diagnostics and native dependencies.
- DynamicPropertyRegistry injection into @Bean methods is deprecated and fails by default. Prefer a DynamicPropertyRegistrar bean.
- Actuator endpoint access is reworked. Replace deprecated enabled-by-default/enabled properties and annotation attributes with the access model.
- Gradle minimum support changes: Gradle 7.6.4+ or Gradle 8.4+; verify wrapper/plugin compatibility.
- Deprecations from Boot 3.2 marked for removal in 3.4 are removed.

### New capabilities to assess
- Structured logging formats.
- @Fallback bean support and refined bean condition behavior.
- Expanded virtual-thread support.
- Improved Docker Compose/Testcontainers support.
- Actuator certificate information and MockMvcTester.

Official notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.4-Release-Notes

## 3.4 → 3.5

### Migration-sensitive changes
- The spring-boot-parent module is no longer published. If a project depended on it, replace it with project-owned dependency management appropriate to the build.
- Actuator heapdump endpoint access defaults to NONE. To use it, explicitly expose the endpoint and configure access.
- Boolean .enabled configuration properties now accept true/false only; values previously treated as enabled may fail or change behavior.
- Profile naming validation is stricter. Review names in profile activation, environment variables, CI and deployment manifests. Patch-level changes relaxed some characters; follow the exact patch notes.
- Only applicationTaskExecutor is registered by default for the auto-configured executor; code injecting the old taskExecutor bean name must be updated or deliberately aliased.
- TestRestTemplate redirect behavior is aligned with RestTemplate; update tests that depended on old redirect handling.
- Bean conditions consider generic return types. Custom @ConditionalOnMissingBean/@ConditionalOnBean declarations may need explicit types.
- Deprecations from Boot 3.3 marked for removal in 3.5 are removed.
- Review any 3.5 patch-level notes for profile validation changes and other fixes.

### New capabilities to assess
- Import multiple properties from a single environment variable using the env: config import.
- Structured logging improvements.
- SSL for selected service connections.
- Additional WebClient connector configuration.
- Task decoration and custom executor behavior.
- Bean background initialization and other framework integration enhancements.

Official notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.5-Release-Notes

## Required process for every 3.x minor transition

For each stage:
1. Move to the latest suitable patch of the current feature line if the version is catalogued and safe.
2. Run baseline compile/tests and record existing failures.
3. Read the official target release notes and all applicable patch notes.
4. Search source, tests, resources and build files for deprecated/removed APIs and properties.
5. Compare Boot-managed dependency versions; avoid manually pinning Spring Framework modules.
6. Check Spring Cloud release-train and third-party integration compatibility.
7. Update only changes relevant to this transition.
8. Review the complete diff, run tests and validate runtime behavior.
9. Do not start the next minor transition until the current one is stable.

## 3.5 bridge requirement

Before Spring Boot 4.0, stabilize on a suitable latest 3.5.x patch. The official 4.0 release notes recommend upgrading earlier 3.x applications to 3.5 before moving to 4.0.

## Official release-note index

https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-Older-Release-Notes

The offline knowledge base must be refreshed with the full release notes and relevant patch notes when this skill is maintained. This summary captures migration-sensitive highlights but is not a complete transcription of every property, dependency or API change.


## Completeness and patch-note status

The transition summaries above are curated migration-sensitive highlights. They are not a complete transcription or exhaustive enumeration of the official 3.1–3.5 release notes. The agent must not assume an unlisted change does not exist.

Before using any transition as a code-change authority:
1. Check its coverage status in documentation-coverage.md.
2. Review the exact official release notes and relevant patch notes in the local source snapshot.
3. Expand the change inventory using the change-record schema.
4. Verify exact dependency and build-tool versions from the matching BOM/system requirements/plugin documentation.
5. Keep the transition PARTIAL until all required topics are reviewed.

Do not copy version numbers from this summary into a build file unless the exact target BOM or official source confirms them.