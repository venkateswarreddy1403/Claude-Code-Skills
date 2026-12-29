# Final Repository Validation and Acceptance

Run this after the parent/root build and every module have passed their individual gates.

## Build and dependency integrity
- Full Maven reactor clean verify or full Gradle multi-project build succeeds.
- Dependency tree has no unintended mixed Spring Framework generations, duplicate classes or conflicting Jakarta/Java EE APIs.
- Spring Boot BOM and plugin versions align with the exact target.
- Third-party Spring integrations and Spring Cloud train are verified.
- Maven/Gradle wrappers and CI use supported JDK/build-tool versions.

## Code and configuration
- No removed Spring Boot APIs remain.
- No deprecations introduced before or in the target remain where a supported replacement exists.
- Any unavoidable third-party deprecations are listed with owner, version, impact and follow-up.
- Application properties/YAML, environment variables, config server, Helm/Kubernetes and deployment manifests are reviewed.
- Temporary properties migrator dependencies are removed after findings are resolved.
- Custom auto-configuration metadata and imports are valid.

## Behavior and security
- Application starts using production-like configuration.
- Health/readiness/liveness behavior is checked.
- Authentication, authorization, CSRF/CORS, filter chains and error handling are regression-tested.
- REST endpoints, serialization and validation contracts are checked.
- Database schema migration, ORM behavior, transactions and queries are tested.
- Messaging producers/consumers, retries, acknowledgements and schemas are tested.
- Scheduled jobs, batch jobs, caches, sessions and external clients are tested where used.
- Logging, metrics, tracing and forwarded headers are reviewed.
- Graceful shutdown and container/server compatibility are checked.

## Deployment
- JAR/WAR packaging is validated.
- Container base images/buildpacks and runtime JDK are compatible.
- External servlet container meets target Servlet baseline.
- Native image is validated if used.
- Rolling deployment and database/message compatibility are assessed.
- Rollback plan is documented; schema changes must not make rollback unsafe.

## Application-wide coverage gate

Before the acceptance decision, reconcile the application's migration inventory and ledger using [application-migration-coverage.md](application-migration-coverage.md). The generic documentation coverage percentage is not an application migration score. Require at least 95% risk-weighted application coverage, 100% of Critical obligations validated or evidenced as not applicable, all mandatory breaking/security/data/contract obligations resolved, every module gate passed, and no unresolved Critical or High finding. If any condition is unmet, report NOT ACCEPTED or BLOCKED even when the numeric score exceeds 95%.

## Endpoint parity and zero-blocker gate

Before the acceptance decision, require the endpoint compatibility ledger from [application-migration-coverage.md](application-migration-coverage.md):
- Reconcile static and runtime route inventories, OpenAPI/API gateway/ingress definitions, Actuator/management routes and internal clients.
- Every route must be retained and tested, intentionally removed with documented consumer approval, or proven NOT-APPLICABLE. No unexplained or orphaned endpoints.
- Verify method/path, request and response schema, status/error behavior, serialization, authentication/authorization, CSRF/CORS, routing/proxy/forwarded headers and downstream consumers.
- Critical/public endpoints must have passing contract and security tests. No critical route may be untested.
- Require zero unresolved Critical/High findings, zero unexplained endpoint differences and zero unresolved mandatory breaking changes/security advisories.
- If route enumeration, external configuration, production-like runtime, vendor support or a critical integration cannot be verified, mark BLOCKED. Do not infer safety from compilation or a successful unit-test subset.

The final statement may say **No known blockers** only when all required inventories and validation gates have completed. It must never claim that zero breakage is guaranteed.

## Acceptance decision

Report one of:
- PASS: all required checks passed; migration can be considered complete within the tested scope.
- PASS WITH DOCUMENTED EXCEPTIONS: application is validated, but explicitly accepted non-blocking third-party/baseline limitations remain.
- BLOCKED: one or more required checks failed or could not be performed.

Do not use “fully migrated”, “production ready” or “zero deprecations” unless the evidence supports the exact claim.


## Scenario-based breakage review

Complete [scenario-based-breakage-review.md](scenario-based-breakage-review.md) before final acceptance. Map each applicable scenario to the migration ledger and retain evidence for profile-specific routes, conditional/programmatic registrations, security matcher ordering, gateway/proxy behavior, historical payload compatibility, database/message coexistence, restartability, packaging, AOT/reflection, graceful shutdown and rollback. If a critical scenario cannot be reproduced or validated, mark it BLOCKED; do not infer a pass from compilation, context startup or unit tests alone. Validate the actual deployment sequence, including old/new coexistence where applicable.
