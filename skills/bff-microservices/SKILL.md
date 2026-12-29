---
name: bff-microservices-engineering
description: Use when designing or implementing a Backend-for-Frontend layer, integrating frontend applications with microservices, building REST endpoints, or changing downstream service communication and API contracts.
---

# BFF and Microservices Engineering

## Goal
Design a BFF that gives a frontend a stable, task-oriented API while keeping domain ownership in backend services. A BFF should reduce frontend orchestration, not become a second domain monolith.

## Understand the request path
Before changing code, map:
1. Frontend page or user action.
2. BFF endpoint and request/response DTOs.
3. Downstream service(s), HTTP method, path, headers, and payload.
4. Authentication/authorization context and identity propagation.
5. Error, timeout, retry, and fallback behavior.
6. Tests and API documentation affected.

Search for existing clients, Feign interfaces, interceptors, DTOs, exception mappers, and endpoint conventions before adding new ones.

## API design
- Shape responses around frontend use cases; avoid exposing internal microservice DTOs without a reason.
- Keep endpoint naming, HTTP semantics, pagination, filtering, and error formats consistent.
- Validate at the BFF boundary, but retain authoritative business validation in the owning service.
- Do not duplicate business rules or access another service's database.
- Preserve backward compatibility where existing clients depend on the contract. Prefer additive changes and document breaking changes.

## Downstream communication
- Reuse configured HTTP clients (such as OpenFeign or the project's WebClient/RestClient) and common configuration.
- Set explicit connection/read/overall timeouts appropriate to the operation.
- Retry only transient, safe operations; never blindly retry non-idempotent writes.
- Use circuit breakers and bulkheads where the project has the relevant resilience stack.
- Propagate correlation/trace identifiers and only the required auth context.
- Avoid forwarding arbitrary incoming headers, cookies, or user-controlled URLs.
- Treat downstream payloads as untrusted input and handle null, empty, malformed, and unexpected responses.

## Aggregation and resilience
- Parallelize independent downstream reads only when it improves latency and resource use.
- Define partial-success behavior explicitly. Do not silently convert a failed dependency into an empty successful result unless the product contract says so.
- Keep aggregation bounded; avoid fan-out across dozens of services per request without measuring impact.
- Make timeout budgets consistent across the call chain. A downstream timeout should not exceed the caller's remaining budget.
- Do not add caches without a clear freshness, invalidation, and authorization strategy.

## Security
- Enforce authorization for every BFF endpoint; frontend visibility is not an access-control boundary.
- Derive user identity and roles from trusted authentication context, not request body fields.
- Avoid logging access tokens, session cookies, PII, and complete request/response bodies.
- Validate identifiers and prevent insecure direct object reference (IDOR).
- Keep CORS narrow and never disable TLS verification to work around connectivity.

## Testing
- Unit-test mapping, orchestration, validation, and error translation.
- Mock downstream clients for deterministic service tests.
- Add integration/contract tests for serialization, status codes, headers, and downstream error shapes.
- Cover timeout, 4xx, 5xx, empty response, malformed payload, and partial-failure cases.
- Verify that every endpoint has a test for authorization and the expected response contract.

## Delivery checklist
Provide an endpoint-to-downstream mapping table, contract changes, failure behavior, security implications, tests executed, and unresolved assumptions. Do not claim the BFF owns business logic that belongs to a domain service.
