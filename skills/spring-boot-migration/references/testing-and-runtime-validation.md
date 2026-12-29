# Testing and Runtime Validation Reference

A successful compile does not prove a successful Spring Boot migration. Select behavioral validation based on the application's inventory.

## Test inventory
Inspect unit tests/fixtures; @SpringBootTest and test slices; MockMvc/WebTestClient/RestTestClient/MockRestServiceServer; @MockBean/@SpyBean and target replacements; TestRestTemplate/RestTemplate/RestClient; Mockito/JUnit versions/extensions; Testcontainers and embedded databases/brokers; dynamic properties and profiles; contract tests; integration and end-to-end tests; test AOT/native test configuration.

## Behavioral regression areas
Select applicable tests for:
- Application context startup, bean creation and auto-configuration conditions.
- HTTP routes, status codes, headers, cookies, redirects and error bodies.
- JSON/XML serialization, deserialization, null handling and date/time formats.
- Authentication, authorization, CSRF, CORS, sessions and OAuth2 flows.
- Database schema migration, SQL generation, ORM mappings and transactions.
- Messaging payloads, acknowledgements, retries, ordering and dead-letter behavior.
- Scheduled jobs, async execution, thread pools and virtual threads.
- Cache keys, serialization and TTL.
- Actuator exposure, health groups, metrics, tracing and sanitization.
- Graceful shutdown, readiness/liveness and deployment.
- File upload/download, multipart and resource handling.

## Validation sequence
1. Record baseline build/test failures before migration.
2. Add focused regression tests for changed behavior.
3. Run focused tests while changing a module.
4. Run module integration tests and package the module.
5. Run full reactor/multi-project build after module gates.
6. Run application startup and health smoke tests.
7. Run API/contract and integration tests against representative dependencies.
8. Run deployment/container/native checks only if those modes are used.
9. Compare logs, metrics, startup behavior and resource assumptions where relevant.
10. Record commands, environment, exit status, skipped tests and unresolved failures.

## Test annotation/framework migrations
When a release changes test modules, annotations or auto-configuration, verify target annotation availability, imports/dependencies, context configuration and bean override semantics. Ensure test slices still load the intended context. Do not replace annotations mechanically or weaken assertions.

## Result labels
- PASS: command/test actually ran and succeeded.
- FAIL: command/test ran and failed.
- BLOCKED: could not run because of a named environment/dependency/tool issue.
- SKIPPED: intentionally not run, with reason.
- NOT-RUN: not attempted.

Never report BLOCKED, SKIPPED or NOT-RUN as PASS.