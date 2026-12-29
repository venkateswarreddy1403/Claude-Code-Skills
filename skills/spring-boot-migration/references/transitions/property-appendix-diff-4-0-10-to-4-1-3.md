# Spring Boot application-properties appendix diff: 4.0.10 → 4.1.3

**Source versions:** Boot 4.0.10 and Boot 4.1.3, verified from the official documentation HTML metadata.
**Retrieved:** 2026-12-29.
**Scope:** documented property keys and displayed defaults.

## Summary

- Property entries parsed: 1,771 in Boot 4.0.10; 1,861 in Boot 4.1.3.
- Added keys in Boot 4.1.3: 97.
- Removed keys after Boot 4.0.10: 7.
- Keys present in both with changed displayed defaults: 1.
- This is a documentation-appendix comparison, not the effective property set of a particular application.

## Added property keys

```text
logging.log4j2.rollingpolicy.cron
logging.log4j2.rollingpolicy.file-name-pattern
logging.log4j2.rollingpolicy.max-file-size
logging.log4j2.rollingpolicy.max-history
logging.log4j2.rollingpolicy.strategy
logging.log4j2.rollingpolicy.time-interval
logging.log4j2.rollingpolicy.time-modulate
management.opentelemetry.enabled
management.opentelemetry.logging.export.max-batch-size
management.opentelemetry.logging.export.max-queue-size
management.opentelemetry.logging.export.otlp.ssl.bundle
management.opentelemetry.logging.export.schedule-delay
management.opentelemetry.logging.export.timeout
management.opentelemetry.logging.limits.max-attribute-value-length
management.opentelemetry.logging.limits.max-attributes
management.opentelemetry.map-environment-variables
management.opentelemetry.tracing.export.otlp.ssl.bundle
management.opentelemetry.tracing.limits.max-attribute-value-length
management.opentelemetry.tracing.limits.max-attributes
management.opentelemetry.tracing.limits.max-attributes-per-event
management.opentelemetry.tracing.limits.max-attributes-per-link
management.opentelemetry.tracing.limits.max-events
management.opentelemetry.tracing.limits.max-links
management.opentelemetry.tracing.sampler
management.otlp.metrics.export.compression-mode
management.otlp.metrics.export.publish-max-gauge-for-histograms
management.otlp.metrics.export.ssl.bundle
management.tracing.exemplars.include
server.compression.additional-mime-types
spring.batch.data.mongodb.isolation-level-for-create
spring.batch.data.mongodb.schema.initialize
spring.batch.data.mongodb.schema.location
spring.batch.data.mongodb.validate-transaction-state
spring.data.redis.listener.auto-startup
spring.data.redis.listener.recovery.delay
spring.data.redis.listener.recovery.jitter
spring.data.redis.listener.recovery.max-delay
spring.data.redis.listener.recovery.max-retries
spring.data.redis.listener.recovery.multiplier
spring.data.redis.listener.subscription-registration-timeout
spring.data.rest.return-body-on-delete
spring.datasource.connection-fetch
spring.grpc.client.channelfactory.enabled
spring.grpc.client.enabled
spring.grpc.client.inprocess.enabled
spring.grpc.client.observation.enabled
spring.grpc.server.address
spring.grpc.server.enabled
spring.grpc.server.factory.enabled
spring.grpc.server.health.enabled
spring.grpc.server.health.include-overall-health
spring.grpc.server.health.schedule.delay
spring.grpc.server.health.schedule.enabled
spring.grpc.server.health.schedule.period
spring.grpc.server.health.services.validate-membership
spring.grpc.server.health.status.order
spring.grpc.server.inbound.message.max-size
spring.grpc.server.inbound.metadata.max-size
spring.grpc.server.inprocess.name
spring.grpc.server.keepalive.connection.grace-period
spring.grpc.server.keepalive.connection.max-age
spring.grpc.server.keepalive.connection.max-idle-time
spring.grpc.server.keepalive.permit.time
spring.grpc.server.keepalive.permit.without-calls
spring.grpc.server.keepalive.time
spring.grpc.server.keepalive.timeout
spring.grpc.server.netty.domain-socket-path
spring.grpc.server.netty.transport
spring.grpc.server.observation.enabled
spring.grpc.server.port
spring.grpc.server.reflection.enabled
spring.grpc.server.security.csrf.enabled
spring.grpc.server.servlet.enabled
spring.grpc.server.servlet.validate-http2
spring.grpc.server.shutdown.grace-period
spring.grpc.server.ssl.bundle
spring.grpc.server.ssl.client-auth
spring.grpc.server.ssl.enabled
spring.grpc.server.ssl.secure
spring.http.clients.cookie-handling
spring.jackson.factory.constraints.read.max-document-length
spring.jackson.factory.constraints.read.max-name-length
spring.jackson.factory.constraints.read.max-nesting-depth
spring.jackson.factory.constraints.read.max-number-length
spring.jackson.factory.constraints.read.max-string-length
spring.jackson.factory.constraints.read.max-token-count
spring.jackson.factory.constraints.write.max-nesting-depth
spring.jpa.bootstrap
spring.kafka.template.allow-non-transactional
spring.kafka.template.close-timeout
spring.ldap.embedded.ssl.bundle
spring.ldap.embedded.ssl.enabled
spring.rabbitmq.stream.ssl.bundle
spring.rabbitmq.stream.ssl.enabled
spring.security.oauth2.resourceserver.jwt.authorities-claim-expressions
spring.task.execution.propagate-context
spring.webflux.default-html-escape
```

## Removed property keys

```text
management.dynatrace.metrics.export.v1.device-id
management.dynatrace.metrics.export.v1.group
management.dynatrace.metrics.export.v1.technology-type
spring.data.redis.lettuce.cluster.refresh.adaptive
spring.devtools.livereload.enabled
spring.devtools.livereload.port
spring.rabbitmq.ssl.verify-hostname
```

## Changed default

| Property | Boot 4.0.10 | Boot 4.1.3 |
|---|---:|---:|
| spring.elasticsearch.socket-keep-alive | false | true |

## Interpretation notes

- Logback rolling-policy properties move from logging.file.* and logging.pattern.rolling-file-name to logging.logback.rollingpolicy.*.
- Redis Lettuce adaptive cluster refresh is enabled by default; the old explicit adaptive property is removed.
- DevTools LiveReload properties are removed/deprecated with no replacement.
- RabbitMQ hostname verification property is removed; validate the supported SSL configuration for the client in use.
- The 4.1.4 patch changes gRPC reflection behavior. Reflection is no longer enabled by default; set spring.grpc.server.reflection.enabled=true if required.
- Many added keys relate to gRPC, OpenTelemetry, Redis listeners, Spring Batch MongoDB, HTTP client cookies, Jackson constraints, LDAP SSL, RabbitMQ Streams SSL and related new features. Their presence does not require an existing app to adopt them.

## Migration procedure

1. Search active property sources and custom binding classes for removed keys used by the application.
2. Apply documented replacements; where no replacement is listed, inspect the feature and owning integration.
3. Review changed defaults and explicitly configure values when the new default is not suitable.
4. Compare exact selected patch metadata and validate the application's actual dependency/classpath combination.
5. Test gRPC reflection, JWT authority extraction, Redis listeners, Batch MongoDB, JPA bootstrap, HTTP cookies, SSL bundles and OpenTelemetry where used.

## Official sources

- Boot 4.0.10 properties: https://docs.spring.io/spring-boot/4.0/appendix/application-properties/index.html
- Boot 4.1.3 properties: https://docs.spring.io/spring-boot/4.1/appendix/application-properties/index.html
- Boot 4.1 configuration changelog: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Configuration-Changelog
- Boot 4.1 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes

**Validation status:** the documentation metadata confirmed Boot 4.0.10 and Boot 4.1.3. The key/default comparison was generated from their versioned Markdown tables. It does not validate the effective property set or runtime binding of a specific application.