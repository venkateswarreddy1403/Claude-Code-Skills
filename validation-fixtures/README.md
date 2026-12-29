# Spring Boot 4.2.1 migration validation fixtures

These small fixtures are intended to validate documentation examples and representative build configurations, not to simulate a production application.

## Toolchain

- Spring Boot 4.2.1
- Java 25 in CI (the Boot line's minimum is Java 17)
- Maven multi-module parent/child build
- Maven Spring AOT processing
- Gradle 9.2.1 single-project build
- Gradle multi-project build using a version catalog and native BOM platform

## CI

The workflow at .github/workflows/spring-boot-migration-fixtures.yml runs the Maven and Gradle builds on pushes and pull requests that change the fixtures.

A fixture review unit is marked IMPLEMENTATION-VALIDATED only after the corresponding GitHub Actions job completes successfully. A file existing in the repository or a command being documented is not a passing build.

## Scope

The Maven multi-module fixture verifies Boot parent/BOM inheritance, module dependency resolution, web MVC starter/test starter and a live HTTP integration test. The Maven AOT fixture verifies the Boot Maven plugin's process-aot goal. The Gradle fixtures verify plugin/wrapper compatibility, native platform/BOM import, version catalog usage, test starter resolution and a multi-project dependency graph.

These fixtures do not certify every third-party integration, every supported Gradle version or a user's application.
