# Spring Boot application-properties appendix diff: 3.5.16 → 4.0.10

**Source versions verified from the official documentation HTML metadata:** Boot 3.5.16 and Boot 4.0.10.
**Retrieved:** 2026-12-29.
**Scope:** property keys and displayed default values in the versioned application-properties appendices.

## Summary

- Property entries parsed: 1771 in Boot 3.5.16; 1771 in Boot 4.0.10.
- Added keys in Boot 4.0.10: 134.
- Removed keys from Boot 3.5.16: 134.
- Keys present in both with a different displayed default: 17.
- The two appendices include properties contributed by Boot and its managed modules; custom application properties are not included.
- This is a documentation-appendix diff, not a guarantee that every key is present in a particular application's classpath. Property descriptions, binding semantics and conditional auto-configuration must still be checked.

## 1. Added property keys in Boot 4.0.10

| Property | Boot 4.0.10 default |
|---|---|
| `logging.console.enabled` | — |
| `management.brave.tracing.span-joining-supported` | `false` |
| `management.endpoints.jackson.isolated-json-mapper` | `true` |
| `management.health.hazelcast.enabled` | `true` |
| `management.health.mongodb.enabled` | `true` |
| `management.health.r2dbc.enabled` | `true` |
| `management.logging.export.otlp.enabled` | `true` |
| `management.metrics.mongodb.command.enabled` | `true` |
| `management.metrics.mongodb.connectionpool.enabled` | `true` |
| `management.metrics.observations.ignored-meters` | — |
| `management.opentelemetry.logging.export.otlp.compression` | `none` |
| `management.opentelemetry.logging.export.otlp.connect-timeout` | `10s` |
| `management.opentelemetry.logging.export.otlp.endpoint` | — |
| `management.opentelemetry.logging.export.otlp.timeout` | `10s` |
| `management.opentelemetry.logging.export.otlp.transport` | `http` |
| `management.opentelemetry.tracing.export.include-unsampled` | `false` |
| `management.opentelemetry.tracing.export.max-batch-size` | `512` |
| `management.opentelemetry.tracing.export.max-queue-size` | `2048` |
| `management.opentelemetry.tracing.export.otlp.compression` | `none` |
| `management.opentelemetry.tracing.export.otlp.connect-timeout` | `10s` |
| `management.opentelemetry.tracing.export.otlp.endpoint` | — |
| `management.opentelemetry.tracing.export.otlp.timeout` | `10s` |
| `management.opentelemetry.tracing.export.otlp.transport` | `http` |
| `management.opentelemetry.tracing.export.schedule-delay` | `5s` |
| `management.opentelemetry.tracing.export.timeout` | `30s` |
| `management.stackdriver.metrics.export.auto-create-metric-descriptors` | `true` |
| `management.tracing.export.enabled` | `true` |
| `management.tracing.export.otlp.enabled` | `true` |
| `management.tracing.export.zipkin.connect-timeout` | `1s` |
| `management.tracing.export.zipkin.enabled` | `true` |
| `management.tracing.export.zipkin.encoding` | `json` |
| `management.tracing.export.zipkin.endpoint` | `http://localhost:9411/api/v2/spans` |
| `management.tracing.export.zipkin.read-timeout` | `10s` |
| `server.tomcat.max-locale-count` | `10` |
| `server.tomcat.resource.cache-max-size` | `10MB` |
| `spring.batch.jdbc.continue-on-error` | `true` |
| `spring.batch.jdbc.database-type` | — |
| `spring.data.mongodb.representation.big-decimal` | `unspecified` |
| `spring.data.redis.masterreplica.nodes` | — |
| `spring.data.redis.ssl.verify-hostname` | `true` |
| `spring.elasticsearch.api-key` | — |
| `spring.elasticsearch.restclient.sniffer.enabled` | `false` |
| `spring.elasticsearch.restclient.ssl.verify-hostname` | `true` |
| `spring.flyway.callback-locations` | — |
| `spring.flyway.dry-run-output` | — |
| `spring.flyway.powershell-executable` | — |
| `spring.graphql.rsocket.preferred-json-mapper` | `jackson` |
| `spring.http.clients.connect-timeout` | — |
| `spring.http.clients.imperative.factory` | — |
| `spring.http.clients.reactive.connector` | — |
| `spring.http.clients.read-timeout` | — |
| `spring.http.clients.redirects` | — |
| `spring.http.clients.ssl.bundle` | — |
| `spring.http.codecs.preferred-json-mapper` | `jackson` |
| `spring.http.converters.string-encoding-charset` | `UTF-8` |
| `spring.integration.jdbc.continue-on-error` | `true` |
| `spring.jackson.find-and-add-modules` | `true` |
| `spring.jackson.use-jackson2-defaults` | `false` |
| `spring.kafka.retry.topic.backoff.jitter` | `0` |
| `spring.kotlinx.serialization.json.allow-comments` | `false` |
| `spring.kotlinx.serialization.json.allow-special-floating-point-values` | `false` |
| `spring.kotlinx.serialization.json.allow-structured-map-keys` | `false` |
| `spring.kotlinx.serialization.json.allow-trailing-comma` | `false` |
| `spring.kotlinx.serialization.json.class-discriminator` | `type` |
| `spring.kotlinx.serialization.json.class-discriminator-mode` | `polymorphic` |
| `spring.kotlinx.serialization.json.coerce-input-values` | `false` |
| `spring.kotlinx.serialization.json.decode-enums-case-insensitive` | `false` |
| `spring.kotlinx.serialization.json.encode-defaults` | `false` |
| `spring.kotlinx.serialization.json.explicit-nulls` | `true` |
| `spring.kotlinx.serialization.json.ignore-unknown-keys` | `false` |
| `spring.kotlinx.serialization.json.lenient` | `false` |
| `spring.kotlinx.serialization.json.naming-strategy` | — |
| `spring.kotlinx.serialization.json.pretty-print` | `false` |
| `spring.kotlinx.serialization.json.use-alternative-names` | `true` |
| `spring.mongodb.additional-hosts` | — |
| `spring.mongodb.authentication-database` | — |
| `spring.mongodb.database` | — |
| `spring.mongodb.host` | — |
| `spring.mongodb.password` | — |
| `spring.mongodb.port` | — |
| `spring.mongodb.protocol` | `mongodb` |
| `spring.mongodb.replica-set-name` | — |
| `spring.mongodb.representation.uuid` | `unspecified` |
| `spring.mongodb.ssl.bundle` | — |
| `spring.mongodb.ssl.enabled` | — |
| `spring.mongodb.uri` | `mongodb://localhost/test` |
| `spring.mongodb.username` | — |
| `spring.mvc.apiversion.default` | — |
| `spring.mvc.apiversion.detect-supported` | — |
| `spring.mvc.apiversion.required` | — |
| `spring.mvc.apiversion.supported` | — |
| `spring.mvc.apiversion.use.header` | — |
| `spring.mvc.apiversion.use.path-segment` | — |
| `spring.mvc.apiversion.use.query-parameter` | — |
| `spring.persistence.exceptiontranslation.enabled` | `true` |
| `spring.quartz.jdbc.continue-on-error` | `true` |
| `spring.rabbitmq.listener.direct.retry.max-retries` | `3` |
| `spring.rabbitmq.listener.simple.retry.max-retries` | `3` |
| `spring.rabbitmq.template.retry.max-retries` | `3` |
| `spring.rsocket.preferred-mapper` | `jackson` |
| `spring.servlet.encoding.charset` | `UTF-8` |
| `spring.servlet.encoding.enabled` | `true` |
| `spring.servlet.encoding.force` | — |
| `spring.servlet.encoding.force-request` | — |
| `spring.servlet.encoding.force-response` | — |
| `spring.session.data.redis.cleanup-cron` | `0 * * * * *` |
| `spring.session.data.redis.configure-action` | `notify-keyspace-events` |
| `spring.session.data.redis.flush-mode` | `on-save` |
| `spring.session.data.redis.namespace` | `spring:session` |
| `spring.session.data.redis.repository-type` | `default` |
| `spring.session.data.redis.save-mode` | `on-set-attribute` |
| `spring.session.jdbc.continue-on-error` | `true` |
| `spring.task.execution.simple.cancel-remaining-tasks-on-close` | `false` |
| `spring.test.metrics.export` | `false` |
| `spring.test.mockmvc.htmlunit.url` | `http://localhost` |
| `spring.test.mockmvc.htmlunit.webclient.enabled` | `true` |
| `spring.test.mockmvc.htmlunit.webdriver.enabled` | `true` |
| `spring.test.restclient.mockrestserviceserver.enabled` | `true` |
| `spring.test.tracing.export` | `false` |
| `spring.web.error.include-binding-errors` | `never` |
| `spring.web.error.include-exception` | `false` |
| `spring.web.error.include-message` | `never` |
| `spring.web.error.include-path` | `always` |
| `spring.web.error.include-stacktrace` | `never` |
| `spring.web.error.path` | `/error` |
| `spring.web.error.whitelabel.enabled` | `true` |
| `spring.webflux.apiversion.default` | — |
| `spring.webflux.apiversion.detect-supported` | — |
| `spring.webflux.apiversion.required` | — |
| `spring.webflux.apiversion.supported` | — |
| `spring.webflux.apiversion.use.header` | — |
| `spring.webflux.apiversion.use.path-segment` | — |
| `spring.webflux.apiversion.use.query-parameter` | — |
| `spring.websocket.messaging.preferred-json-mapper` | `jackson` |

## 2. Removed property keys after Boot 3.5.16

| Property | Boot 3.5.16 default |
|---|---|
| `management.endpoints.jackson.isolated-object-mapper` | `true` |
| `management.health.mongo.enabled` | `true` |
| `management.metrics.mongo.command.enabled` | `true` |
| `management.metrics.mongo.connectionpool.enabled` | `true` |
| `management.observations.long-task-timer.enabled` | `true` |
| `management.otlp.logging.compression` | `none` |
| `management.otlp.logging.connect-timeout` | `10s` |
| `management.otlp.logging.endpoint` | — |
| `management.otlp.logging.export.enabled` | — |
| `management.otlp.logging.timeout` | `10s` |
| `management.otlp.logging.transport` | `http` |
| `management.otlp.tracing.compression` | `none` |
| `management.otlp.tracing.connect-timeout` | `10s` |
| `management.otlp.tracing.endpoint` | — |
| `management.otlp.tracing.export.enabled` | — |
| `management.otlp.tracing.timeout` | `10s` |
| `management.otlp.tracing.transport` | `http` |
| `management.server.undertow.accesslog.prefix` | `management_` |
| `management.tracing.brave.span-joining-supported` | `false` |
| `management.tracing.enabled` | `true` |
| `management.tracing.opentelemetry.export.include-unsampled` | `false` |
| `management.tracing.opentelemetry.export.max-batch-size` | `512` |
| `management.tracing.opentelemetry.export.max-queue-size` | `2048` |
| `management.tracing.opentelemetry.export.schedule-delay` | `5s` |
| `management.tracing.opentelemetry.export.timeout` | `30s` |
| `management.wavefront.api-token` | — |
| `management.wavefront.api-token-type` | — |
| `management.wavefront.application.cluster-name` | — |
| `management.wavefront.application.name` | `unnamed_application` |
| `management.wavefront.application.service-name` | — |
| `management.wavefront.application.shard-name` | — |
| `management.wavefront.metrics.export.batch-size` | `10000` |
| `management.wavefront.metrics.export.connect-timeout` | `1s` |
| `management.wavefront.metrics.export.enabled` | `true` |
| `management.wavefront.metrics.export.global-prefix` | — |
| `management.wavefront.metrics.export.read-timeout` | `10s` |
| `management.wavefront.metrics.export.report-day-distribution` | `false` |
| `management.wavefront.metrics.export.report-hour-distribution` | `false` |
| `management.wavefront.metrics.export.report-minute-distribution` | `true` |
| `management.wavefront.metrics.export.step` | `1m` |
| `management.wavefront.sender.batch-size` | `10000` |
| `management.wavefront.sender.flush-interval` | `1s` |
| `management.wavefront.sender.max-queue-size` | `50000` |
| `management.wavefront.sender.message-size` | — |
| `management.wavefront.source` | — |
| `management.wavefront.trace-derived-custom-tag-keys` | — |
| `management.wavefront.tracing.export.enabled` | — |
| `management.wavefront.uri` | `https://longboard.wavefront.com` |
| `management.zipkin.tracing.connect-timeout` | `1s` |
| `management.zipkin.tracing.encoding` | `[JSON]` |
| `management.zipkin.tracing.endpoint` | `http://localhost:9411/api/v2/spans` |
| `management.zipkin.tracing.export.enabled` | — |
| `management.zipkin.tracing.read-timeout` | `10s` |
| `server.error.include-binding-errors` | `never` |
| `server.error.include-exception` | `false` |
| `server.error.include-message` | `never` |
| `server.error.include-path` | `always` |
| `server.error.include-stacktrace` | `never` |
| `server.error.path` | `/error` |
| `server.error.whitelabel.enabled` | `true` |
| `server.servlet.encoding.charset` | `UTF-8` |
| `server.servlet.encoding.enabled` | `true` |
| `server.servlet.encoding.force` | — |
| `server.servlet.encoding.force-request` | — |
| `server.servlet.encoding.force-response` | — |
| `server.undertow.accesslog.dir` | — |
| `server.undertow.accesslog.enabled` | `false` |
| `server.undertow.accesslog.pattern` | `common` |
| `server.undertow.accesslog.prefix` | `access_log.` |
| `server.undertow.accesslog.rotate` | `true` |
| `server.undertow.accesslog.suffix` | `log` |
| `server.undertow.always-set-keep-alive` | `true` |
| `server.undertow.buffer-size` | — |
| `server.undertow.decode-slash` | — |
| `server.undertow.decode-url` | `true` |
| `server.undertow.direct-buffers` | — |
| `server.undertow.eager-filter-init` | `true` |
| `server.undertow.max-cookies` | `200` |
| `server.undertow.max-headers` | — |
| `server.undertow.max-http-post-size` | `2MB` |
| `server.undertow.max-parameters` | — |
| `server.undertow.no-request-timeout` | — |
| `server.undertow.preserve-path-on-forward` | `false` |
| `server.undertow.threads.io` | — |
| `server.undertow.threads.worker` | — |
| `server.undertow.url-charset` | `UTF-8` |
| `spring.dao.exceptiontranslation.enabled` | `true` |
| `spring.data.mongodb.additional-hosts` | — |
| `spring.data.mongodb.authentication-database` | — |
| `spring.data.mongodb.database` | — |
| `spring.data.mongodb.host` | — |
| `spring.data.mongodb.password` | — |
| `spring.data.mongodb.port` | — |
| `spring.data.mongodb.protocol` | `mongodb` |
| `spring.data.mongodb.replica-set-name` | — |
| `spring.data.mongodb.ssl.bundle` | — |
| `spring.data.mongodb.ssl.enabled` | — |
| `spring.data.mongodb.uri` | `mongodb://localhost/test` |
| `spring.data.mongodb.username` | — |
| `spring.data.mongodb.uuid-representation` | `java-legacy` |
| `spring.freemarker.enabled` | `true` |
| `spring.groovy.template.enabled` | `true` |
| `spring.http.client.connect-timeout` | — |
| `spring.http.client.factory` | — |
| `spring.http.client.read-timeout` | — |
| `spring.http.client.redirects` | — |
| `spring.http.client.ssl.bundle` | — |
| `spring.http.reactiveclient.connect-timeout` | — |
| `spring.http.reactiveclient.connector` | — |
| `spring.http.reactiveclient.read-timeout` | — |
| `spring.http.reactiveclient.redirects` | — |
| `spring.http.reactiveclient.ssl.bundle` | — |
| `spring.kafka.retry.topic.backoff.random` | `false` |
| `spring.mustache.enabled` | `true` |
| `spring.neo4j.pool.metrics-enabled` | `false` |
| `spring.rabbitmq.listener.direct.retry.max-attempts` | `3` |
| `spring.rabbitmq.listener.simple.retry.max-attempts` | `3` |
| `spring.rabbitmq.template.retry.max-attempts` | `3` |
| `spring.session.hazelcast.flush-mode` | `on-save` |
| `spring.session.hazelcast.map-name` | `spring:session:sessions` |
| `spring.session.hazelcast.save-mode` | `on-set-attribute` |
| `spring.session.mongodb.collection-name` | `sessions` |
| `spring.session.redis.cleanup-cron` | `0 * * * * *` |
| `spring.session.redis.configure-action` | `notify-keyspace-events` |
| `spring.session.redis.flush-mode` | `on-save` |
| `spring.session.redis.namespace` | `spring:session` |
| `spring.session.redis.repository-type` | `default` |
| `spring.session.redis.save-mode` | `on-set-attribute` |
| `spring.test.mockmvc.webclient.enabled` | `true` |
| `spring.test.mockmvc.webdriver.enabled` | `true` |
| `spring.test.observability.auto-configure` | `false` |
| `spring.test.webclient.mockrestserviceserver.enabled` | `true` |
| `spring.test.webclient.register-rest-template` | `false` |
| `spring.thymeleaf.enabled` | `true` |

## 3. Changed default values

| Property | Boot 3.5.16 default | Boot 4.0.10 default |
|---|---:|---:|
| `management.endpoint.health.probes.enabled` | `false` | `true` |
| `server.jetty.accesslog.format` | `ncsa` | — |
| `server.jetty.max-http-response-header-size` | `8KB` | `16KB` |
| `server.tomcat.max-parameter-count` | `10000` | `1000` |
| `server.tomcat.remoteip.internal-proxies` | f[cd]\\p{XDigit}{2}:.*+` | `10.0.0.0/8, 192.168.0.0/16, 169.254.0.0/16, 100.64.0.0/10, fc00::/7, 172.16.0.0/12, ::1/128, 127.0.0.0/8, fe80::/10` |
| `spring.batch.jdbc.schema` | `classpath:org/springframework/batch/core/schema-@@platform@@.sql` | — |
| `spring.devtools.livereload.enabled` | `true` | `false` |
| `spring.flyway.community-db-support-enabled` | `false` | — |
| `spring.flyway.locations` | `[classpath:db/migration]` | — |
| `spring.flyway.sql-migration-suffixes` | `[.sql]` | — |
| `spring.groovy.template.request-context-attribute` | — | `spring` |
| `spring.integration.jdbc.schema` | `classpath:org/springframework/integration/jdbc/schema-@@platform@@.sql` | — |
| `spring.kafka.retry.topic.backoff.max-delay` | `0` | `30s` |
| `spring.kafka.retry.topic.backoff.multiplier` | — | `1` |
| `spring.quartz.jdbc.schema` | `classpath:org/quartz/impl/jdbcjobstore/tables_@@platform@@.sql` | — |
| `spring.session.jdbc.schema` | `classpath:org/springframework/session/jdbc/schema-@@platform@@.sql` | — |
| `spring.test.database.replace` | `any` | `non-test` |

## 4. Important interpretation notes

- Several removed keys have direct replacements documented in `config-property-diff-3-5-8-to-4-0-0.md` and `3-5-to-4-0-detailed-inventory.md`. Examples include `spring.dao.exceptiontranslation.enabled` → `spring.persistence.exceptiontranslation.enabled`, MongoDB connection properties moving from `spring.data.mongodb.*` to `spring.mongodb.*`, `spring.kafka.retry.topic.backoff.random` → `spring.kafka.retry.topic.backoff.jitter`, and Session Redis/MongoDB namespaces moving under `spring.session.data.*` where applicable.
- Some removed properties belong to features/integrations no longer supported (for example Undertow or Wavefront exporters). Do not invent a replacement where none exists.
- Some newly added keys expose new Boot 4 features (for example API versioning, HTTP Service Clients, OpenTelemetry logging/tracing and Kotlinx serialization). New properties do not mean existing application code must adopt those features.
- Default changes can alter runtime behavior without compilation errors. Pay particular attention to health probes, Tomcat request parameter limits, DevTools LiveReload, Kafka retry backoff, test database replacement and server error response settings.
- The appendix's own introduction warns that properties can be contributed by additional JARs on the classpath. An application's effective set may differ based on its dependencies.

## 5. Exact application migration workflow

1. Search all property sources and custom binding code for every removed key that the application actually uses.
2. Search for added keys only when they correspond to a feature the application uses or wants to adopt.
3. Review every changed default and explicitly set the desired value if the new default is not appropriate.
4. Compare exact configuration metadata from the actual application classpath; additional starters and libraries can contribute properties not present in the base Boot appendix.
5. Validate binding and runtime behavior under every active profile and deployment environment.
6. Use the properties migrator only as a temporary diagnostic bridge, then remove it.
7. Record each application-relevant property with source file, old/new value, migration action and test evidence.

## 6. Official sources

- Boot 3.5.16 properties: https://docs.spring.io/spring-boot/3.5/appendix/application-properties/index.html
- Boot 4.0.10 properties: https://docs.spring.io/spring-boot/4.0/appendix/application-properties/index.html
- Boot 4.0 configuration changelog (3.5.8 → 4.0.0): https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Configuration-Changelog
- Boot 4.0 migration guide: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide

**Validation status:** both official documentation pages were retrieved; HTML metadata confirmed 3.5.16 and 4.0.10. The property-key/default diff was generated from their versioned Markdown content. No application configuration was available to test.