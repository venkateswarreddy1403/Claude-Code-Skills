---
name: java-spring-boot-engineering
description: Use when implementing, refactoring, debugging, or reviewing Java 17 and Spring Boot backend code. Covers project conventions, REST controllers, service/repository layers, dependency injection, validation, exception handling, persistence, configuration, and safe version-aware implementation.
---

# Java and Spring Boot Engineering

## First inspect the project
- Read `pom.xml` or Gradle files, Java toolchain, Spring Boot version, package layout, tests, application configuration, and existing conventions before proposing changes.
- Follow the repository's actual Spring Boot and Java versions. Never silently upgrade dependencies or use APIs that are unavailable in the configured version.
- Prefer the smallest change consistent with existing architecture. Do not create new abstractions or dependencies without a concrete reason.

## Java practices
- Use constructor injection; avoid field injection.
- Keep classes cohesive and methods focused. Prefer immutable values and defensive copying where appropriate.
- Use meaningful domain types and enums rather than stringly typed state.
- Use `equals` and `hashCode` consistently for value objects. Do not compare strings or boxed values with `==`.
- Handle nullable values deliberately. Use `Optional` mainly for return values where it improves the contract; do not use it indiscriminately for fields or parameters.
- Use try-with-resources for closeable resources.
- Preserve thread safety. Do not store request-specific mutable state in singleton Spring beans.

## Spring Boot structure
- Keep controllers thin: HTTP mapping, request binding, validation trigger, and response mapping.
- Put business rules in services or domain components, not controllers or repositories.
- Keep repositories focused on persistence. Avoid leaking persistence entities directly into public API responses when the project uses DTOs.
- Use explicit request/response DTOs and map them using the project's established approach.
- Use `@ConfigurationProperties` for grouped configuration; validate required configuration at startup.
- Use profiles and environment variables for environment-specific settings. Never commit secrets.
- Use transactions at the service/use-case boundary when multiple persistence operations must be atomic. Understand propagation and rollback rules before changing them.

## REST API design
- Use correct HTTP methods and status codes; make create/update semantics explicit.
- Validate request input at the boundary with Bean Validation and meaningful error responses.
- Keep response contracts stable. Coordinate DTO changes with every known frontend and downstream consumer.
- Use pagination and sorting for potentially large collections; cap page sizes.
- Avoid exposing stack traces, SQL messages, internal hostnames, tokens, or sensitive fields in errors.
- Document endpoint behavior and examples using the project's OpenAPI conventions if present.

## Error handling and observability
- Use centralized exception handling where the project already has it (for example, `@RestControllerAdvice`).
- Preserve the cause when wrapping exceptions. Do not catch and suppress exceptions.
- Log useful context with correlation/trace identifiers, but do not log credentials, tokens, full sensitive payloads, or personal data.
- Distinguish client errors, downstream dependency failures, and unexpected server failures.
- Do not return HTTP 200 for failed operations merely to simplify frontend handling.

## Persistence and performance
- Inspect entity relationships and fetch strategies before changing queries.
- Watch for N+1 queries, unbounded result sets, accidental eager loading, and missing indexes.
- Use parameterized repository queries; never concatenate untrusted input into SQL/JPQL.
- Use optimistic/pessimistic locking only when the concurrency model requires it.
- Make schema migrations backward-compatible with the deployed application during rolling deployments.

## Dependency and version safety
- Check official version-specific documentation before using new Spring APIs or changing major versions.
- Treat Spring Boot 3.x to 4.x as a major migration, not a routine patch. Check Java baseline, Spring Framework changes, Jakarta APIs, starters, testing libraries, observability, and third-party compatibility.
- Do not invent a "compatible version" from memory. Verify against the project's exact Spring Boot release and official compatibility matrix.
- Keep dependency versions managed by the Spring Boot BOM unless the project has a deliberate override.

## Verification checklist
1. Compile using the repository's wrapper and configured JDK.
2. Run focused unit and integration tests, then the full relevant test suite.
3. Check formatting, static analysis, and dependency checks already configured by the project.
4. Inspect the final diff for unrelated changes, secrets, generated files, and accidental API breaks.
5. Summarize files changed, commands run, test outcomes, and remaining risks. Never claim a test passed unless it was actually run.
