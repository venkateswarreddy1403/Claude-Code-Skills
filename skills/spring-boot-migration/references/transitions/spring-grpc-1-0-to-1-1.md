# Spring gRPC 1.0 → 1.1 migration reference for Spring Boot 4.1

**Source:** https://github.com/spring-projects/spring-grpc/wiki/Spring-gRPC-1.1-Migration-Guide  
**Retrieved:** 2026-12-29. The wiki page still labels itself a preview draft; verify the linked Spring Boot 4.1 gRPC reference before applying every detail.

## 1. Starter coordinates

| Previous dependency | Spring Boot 4.1 dependency |
|---|---|
| org.springframework.grpc:spring-grpc-server-spring-boot-starter | org.springframework.boot:spring-boot-starter-grpc-server |
| org.springframework.grpc:spring-grpc-client-spring-boot-starter | org.springframework.boot:spring-boot-starter-grpc-client |
| org.springframework.grpc:spring-grpc-spring-boot-starter | Removed; include both client and server starters when both are needed. |
| org.springframework.grpc:spring-grpc-server-web-spring-boot-starter | Removed; follow the Servlet server setup in the Boot reference. |

Test starters are provided by Boot:
- org.springframework.boot:spring-boot-starter-grpc-client-test
- org.springframework.boot:spring-boot-starter-grpc-server-test

The optional com.salesforce.servicelibs:reactor-grpc-stub dependency is no longer version-managed by the Spring Boot parent. Declare an explicit version if it is used.

## 2. Servlet server and server configuration

- Servlet-based gRPC requires server.http2.enabled=true and explicit required dependencies; the old Spring gRPC web starter is removed.
- Server address and port are separate settings. Use an IP/hostname in address and the numeric port in port; the previous combined address:port form is not the new model.
- Server properties are reorganized under spring.grpc.server, including inbound message/metadata limits, keepalive, in-process name, shutdown grace period, SSL bundle/client-auth, servlet integration and health settings.
- DynamicRegistrationBean is no longer the preferred servlet registration hook. Use GrpcServletRegistration so Boot auto-configuration can detect it.
- ServerInterceptorFilter and ServerServiceDefinitionFilter bean behavior changed. Use GrpcServerFactoryCustomizer to apply filters consistently to regular and in-process servers.

## 3. Client configuration

- Spring Boot no longer scans generated .proto client classes automatically. Add explicit @ImportGrpcClients annotations.
- Use GrpcClientDefaultServiceConfigCustomizer when several customizers must contribute to a channel's default service configuration; a single last-wins factory customizer is insufficient for composition.
- Client properties are reorganized under spring.grpc.client.channel.<name>, including target, user-agent, inbound size limits, default service config, idle timeout, keepalive and health configuration.
- Service-config properties are now strongly typed. Review custom configuration that previously relied on coercion from arbitrary application-property values.

## 4. Test migration

| Old test API | New test API |
|---|---|
| @AutoConfigureInProcessTransport | @AutoConfigureTestGrpcTransport |
| @LocalGrpcPort | @LocalGrpcServerPort |

Tests use a test-specific GrpcServerFactory for in-process transport. InProcessTransportContextCustomizerFactory is not migrated to Boot and should be removed from the test setup.

## 5. Health, security and SSL

- gRPC health checks now build directly on Boot HealthIndicator classes and do not require the Actuator HTTP endpoints. Update service-specific health include/exclude properties when needed.
- The health scheduler uses Boot's shared scheduler.
- Review server/client SSL property changes and use the Boot 4.1 gRPC SSL reference for the exact current property names.
- Re-check security filters, interceptors, authorization and TLS after replacing starters and property namespaces.

## 6. Migration checklist

- [ ] Replace old Spring gRPC starter coordinates with Boot gRPC starters.
- [ ] Add client/server test starters where required.
- [ ] Pin reactor-grpc-stub explicitly if used.
- [ ] Enable HTTP/2 and configure servlet server dependencies if using servlet integration.
- [ ] Split address and port settings; migrate server/client property trees.
- [ ] Replace generated-client scanning with @ImportGrpcClients.
- [ ] Replace filter beans/customizers and servlet registration APIs as needed.
- [ ] Rename test annotations and remove the obsolete context customizer factory.
- [ ] Reconfigure health indicators, security and SSL bundles.
- [ ] Verify gRPC reflection explicitly; Boot 4.1.4 no longer enables server reflection by default. Set spring.grpc.server.reflection.enabled=true if the application requires it.
- [ ] Test unary/streaming calls, deadlines, load balancing, TLS, auth, health and in-process tests.

## 7. Official references

- Spring gRPC 1.1 Migration Guide: https://github.com/spring-projects/spring-grpc/wiki/Spring-gRPC-1.1-Migration-Guide
- Spring Boot 4.1 gRPC reference: https://docs.spring.io/spring-boot/4.1/reference/io/grpc.html
- Spring Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Spring Boot 4.1.4 release: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.4
