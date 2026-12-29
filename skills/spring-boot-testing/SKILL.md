---
name: spring-boot-testing
description: Use when creating or improving tests for Java and Spring Boot applications, including unit tests, MVC/API tests, Feign clients, integration tests, database tests, and regression coverage.
---

# Spring Boot Testing

## Choose the right test level
- Plain unit test for business logic with no Spring context.
- Mockito-based service test when collaborators need isolation.
- `@WebMvcTest` for MVC controller behavior, request validation, serialization, and exception mapping.
- `@SpringBootTest` only when the full application context or real wiring is part of the behavior being tested.
- Use Testcontainers when a real database or infrastructure behavior matters and the project supports it.
- Use WireMock or the project's HTTP mock server for downstream HTTP contracts.

## Test design
- Follow the repository's JUnit Jupiter, Mockito, AssertJ, and Spring Test versions.
- Name tests by behavior: given/when/then or method_condition_expectedResult.
- Assert observable behavior, not private implementation details.
- Cover success, invalid input, missing data, authorization failure, downstream 4xx/5xx, timeout, malformed payload, and boundary values as relevant.
- Verify error status and response body, not merely that an exception was thrown.
- Keep tests deterministic: no real external network, current-time dependency, random uncontrolled data, or shared mutable fixtures.

## Mockito
- Mock external collaborators, not the class under test.
- Avoid excessive stubbing and deep mocks.
- Use argument captors when verifying the actual outbound request matters.
- Ensure stubs are strict enough to expose unexpected calls.
- Do not mock repositories or framework internals in a test whose purpose is to verify their integration.

## API and BFF tests
- Verify HTTP method, path, query parameters, headers, validation, status, and JSON shape.
- Test DTO mapping and null/empty downstream responses.
- Verify authentication and authorization boundaries.
- Test that retries are limited to safe transient failures and that timeout/circuit-breaker behavior matches configuration.
- For Feign clients, verify URL, method, headers, serialization, decoder/error handling, and request interceptors.

## Database tests
- Use the real database engine for dialect-specific SQL, migrations, constraints, and transaction behavior when practical.
- Test migrations from a representative prior schema, not only a clean database.
- Check rollback behavior and unique/foreign-key constraints.
- Avoid asserting generated IDs or timestamps unless those are part of the contract.

## Keep tests maintainable
- Prefer focused tests with clear setup and assertions.
- Do not test framework behavior already covered by Spring.
- Do not make a test pass by weakening assertions or catching all exceptions.
- Run the narrow test first, then the relevant module suite. Report the exact commands and outcomes.
