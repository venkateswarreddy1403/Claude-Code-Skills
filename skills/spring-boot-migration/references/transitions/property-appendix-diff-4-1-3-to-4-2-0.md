# Spring Boot application-properties appendix diff: 4.1.3 → 4.2.0

**Source versions:** Boot 4.1.3 and Boot 4.2.0, from the official versioned application-properties appendices.
**Retrieved:** 2026-12-29.
**Scope:** documented property keys and displayed defaults.

## Summary

- Property entries parsed: 1,861 in Boot 4.1.3; 1,875 in Boot 4.2.0.
- Added keys: 83.
- Removed keys: 69.
- Changed displayed defaults: 2.
- This is a documentation-appendix diff; an application's effective properties also depend on the selected starters and third-party dependencies.

## 1. Added property keys

```text
management.datadog.metrics.export.compress
management.health.amqprabbit.enabled
management.health.jms.start-timeout
management.metrics.observations.include-active-long-task-timer
management.observations.conventions
management.opentelemetry.otlp.compression
management.opentelemetry.otlp.endpoint
management.tracing.mdc.span-id-key
management.tracing.mdc.trace-id-key
server.request.header.forwarded.naming
server.request.header.forwarded.strategy
server.request.header.forwarded.use-prefix
server.tomcat.servlet.additional-tld-skip-patterns
server.tomcat.servlet.redirect-context-root
server.tomcat.servlet.use-relative-redirects
spring.amqp.client.completion-timeout
spring.amqp.client.default-to-address
spring.amqp.host
spring.amqp.listener.auto-startup
spring.amqp.listener.concurrency
spring.amqp.listener.default-requeue-rejected
spring.amqp.listener.graceful-shutdown-period
spring.amqp.listener.initial-credits
spring.amqp.listener.receive-timeout
spring.amqp.password
spring.amqp.port
spring.amqp.rabbitmq.address
spring.amqp.rabbitmq.host
spring.amqp.rabbitmq.listener.batch.receive-timeout
spring.amqp.rabbitmq.listener.batch.size
spring.amqp.rabbitmq.listener.observation-enabled
spring.amqp.rabbitmq.password
spring.amqp.rabbitmq.port
spring.amqp.rabbitmq.ssl.bundle
spring.amqp.rabbitmq.template.default-receive-queue
spring.amqp.rabbitmq.template.exchange
spring.amqp.rabbitmq.template.routing-key
spring.amqp.rabbitmq.username
spring.amqp.rabbitmq.virtual-host
spring.amqp.username
spring.cache.caffeine.cache-mode
spring.graphql.http.methods
spring.graphql.http.sse.methods
spring.kafka.listener.admin.client-id
spring.kafka.listener.admin.close-timeout
spring.kafka.listener.admin.fail-fast
spring.kafka.listener.admin.operation-timeout
spring.kafka.listener.admin.security.protocol
spring.kafka.listener.admin.ssl.bundle
spring.kafka.listener.admin.ssl.key-password
spring.kafka.listener.admin.ssl.key-store-certificate-chain
spring.kafka.listener.admin.ssl.key-store-key
spring.kafka.listener.admin.ssl.key-store-location
spring.kafka.listener.admin.ssl.key-store-password
spring.kafka.listener.admin.ssl.key-store-type
spring.kafka.listener.admin.ssl.protocol
spring.kafka.listener.admin.ssl.trust-store-certificates
spring.kafka.listener.admin.ssl.trust-store-location
spring.kafka.listener.admin.ssl.trust-store-password
spring.kafka.listener.admin.ssl.trust-store-type
spring.kafka.listener.await-async-results-on-stop
spring.kafka.streams.leave-group-on-close
spring.kafka.template.admin.client-id
spring.kafka.template.admin.close-timeout
spring.kafka.template.admin.fail-fast
spring.kafka.template.admin.operation-timeout
spring.kafka.template.admin.security.protocol
spring.kafka.template.admin.ssl.bundle
spring.kafka.template.admin.ssl.key-password
spring.kafka.template.admin.ssl.key-store-certificate-chain
spring.kafka.template.admin.ssl.key-store-key
spring.kafka.template.admin.ssl.key-store-location
spring.kafka.template.admin.ssl.key-store-password
spring.kafka.template.admin.ssl.key-store-type
spring.kafka.template.admin.ssl.protocol
spring.kafka.template.admin.ssl.trust-store-certificates
spring.kafka.template.admin.ssl.trust-store-location
spring.kafka.template.admin.ssl.trust-store-password
spring.kafka.template.admin.ssl.trust-store-type
spring.ldap.embedded.authentication-required-operation-types
spring.ldap.ssl.bundle
spring.ldap.ssl.enabled
spring.properties.migrator.fail
```

## 2. Removed property keys

```text
management.appoptics.metrics.export.api-token
management.appoptics.metrics.export.batch-size
management.appoptics.metrics.export.connect-timeout
management.appoptics.metrics.export.floor-times
management.appoptics.metrics.export.host-tag
management.appoptics.metrics.export.uri
management.metrics.observations.ignored-meters
server.forward-headers-strategy
server.tomcat.additional-tld-skip-patterns
server.tomcat.redirect-context-root
server.tomcat.use-relative-redirects
spring.mvc.pathmatch.matching-strategy
spring.pulsar.admin.authentication.plugin-class-name
spring.pulsar.admin.connection-timeout
spring.pulsar.admin.read-timeout
spring.pulsar.admin.request-timeout
spring.pulsar.admin.service-url
spring.pulsar.client.authentication.plugin-class-name
spring.pulsar.client.connection-timeout
spring.pulsar.client.failover.backup-clusters
spring.pulsar.client.failover.check-interval
spring.pulsar.client.failover.delay
spring.pulsar.client.failover.policy
spring.pulsar.client.failover.switch-back-delay
spring.pulsar.client.lookup-timeout
spring.pulsar.client.operation-timeout
spring.pulsar.client.service-url
spring.pulsar.client.threads.io
spring.pulsar.client.threads.listener
spring.pulsar.consumer.dead-letter-policy.dead-letter-topic
spring.pulsar.consumer.dead-letter-policy.initial-subscription-name
spring.pulsar.consumer.dead-letter-policy.max-redeliver-count
spring.pulsar.consumer.dead-letter-policy.retry-letter-topic
spring.pulsar.consumer.name
spring.pulsar.consumer.priority-level
spring.pulsar.consumer.read-compacted
spring.pulsar.consumer.retry-enable
spring.pulsar.consumer.subscription.initial-position
spring.pulsar.consumer.subscription.mode
spring.pulsar.consumer.subscription.topics-mode
spring.pulsar.consumer.subscription.type
spring.pulsar.consumer.topics
spring.pulsar.consumer.topics-pattern
spring.pulsar.defaults.topic.namespace
spring.pulsar.defaults.topic.tenant
spring.pulsar.function.fail-fast
spring.pulsar.function.propagate-failures
spring.pulsar.function.propagate-stop-failures
spring.pulsar.listener.concurrency
spring.pulsar.listener.observation-enabled
spring.pulsar.producer.access-mode
spring.pulsar.producer.batching-enabled
spring.pulsar.producer.cache.expire-after-access
spring.pulsar.producer.cache.initial-capacity
spring.pulsar.producer.cache.maximum-size
spring.pulsar.producer.chunking-enabled
spring.pulsar.producer.compression-type
spring.pulsar.producer.hashing-scheme
spring.pulsar.producer.message-routing-mode
spring.pulsar.producer.name
spring.pulsar.producer.send-timeout
spring.pulsar.producer.topic-name
spring.pulsar.reader.name
spring.pulsar.reader.read-compacted
spring.pulsar.reader.subscription-name
spring.pulsar.reader.subscription-role-prefix
spring.pulsar.reader.topics
spring.pulsar.template.observations-enabled
spring.pulsar.transaction.enabled
```

## 3. Changed defaults

| Property | Boot 4.1.3 | Boot 4.2.0 |
|---|---:|---:|
| spring.webflux.multipart.max-disk-usage-per-part | -1B (unlimited) | 1MB |
| spring.webflux.multipart.max-parts | -1 (unlimited) | 50 |

## 4. Interpretation notes

- The removed spring.pulsar.* keys reflect the deprecation and migration away from Boot-managed Apache Pulsar support. Use the Apache Pulsar Spring project migration guide rather than inventing new Boot property names.
- AMQP properties are reorganized around generic AMQP 1.0 and RabbitMQ-specific AMQP 1.0; select the correct starter and namespace.
- Forwarded-header and Tomcat properties move to new namespaces; the 4.2 release notes explain behavior changes for RFC 7239 and X-Forwarded-* headers.
- AppOptics properties disappear because the exporter is retired.
- The 4.2.1 patch adds/changes behavior not reflected in this 4.2.0 appendix snapshot, including gRPC reflection defaults and inbound message/metadata unlimited-size support.

## 5. Application migration procedure

1. Search all active property sources and custom configuration binding code for removed keys.
2. Apply documented replacements and review behavior changes; blank replacement means the old feature may have no Boot replacement.
3. Review multipart limits and explicitly set limits appropriate to the application's upload workload.
4. Validate forwarded headers behind the production reverse proxy, Tomcat servlet settings, Redis master/replica database selection, LDAP SSL and RabbitMQ/AMQP authentication.
5. Check the exact 4.2.1 patch release notes and the application's effective configuration metadata.

## 6. Official sources

- Boot 4.1.3 properties: https://docs.spring.io/spring-boot/4.1/appendix/application-properties/index.html
- Boot 4.2.0 properties: https://docs.spring.io/spring-boot/4.2/appendix/application-properties/index.html
- Boot 4.2 configuration changelog: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Configuration-Changelog
- Boot 4.2 release notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes

**Validation status:** documentation metadata and key/default tables were compared. No application-specific binding or runtime validation is claimed.