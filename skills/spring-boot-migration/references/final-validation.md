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

## Acceptance decision

Report one of:
- PASS: all required checks passed; migration can be considered complete within the tested scope.
- PASS WITH DOCUMENTED EXCEPTIONS: application is validated, but explicitly accepted non-blocking third-party/baseline limitations remain.
- BLOCKED: one or more required checks failed or could not be performed.

Do not use “fully migrated”, “production ready” or “zero deprecations” unless the evidence supports the exact claim.
