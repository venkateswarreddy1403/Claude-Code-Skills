# Dependency, BOM and Plugin Migration Reference

## Objective
Migrate dependency management as a coherent platform. Spring Boot's BOM is tested as a set; manually overriding individual Spring modules can create incompatible combinations. Exact versions must be sourced from the matching Boot BOM and official compatibility documentation.

## Maven inspection
Inspect parent inheritance and version; imported spring-boot-dependencies BOMs and their order; dependencyManagement; direct dependencies and explicit versions; exclusions/optionality/scopes; PluginManagement and build/plugins; Maven profiles/properties/repositories; Enforcer/toolchain configuration; annotation processors/generated sources; Compiler, Surefire, Failsafe, JaCoCo, Checkstyle, SpotBugs and packaging plugins; wrapper and runtime JDK.

Useful read-only commands, adapted to the repository:
```bash
./mvnw -version
./mvnw help:effective-pom
./mvnw dependency:tree
./mvnw help:active-profiles
```
Do not assume plugins are available offline; distinguish plugin resolution failures from project failures.

## Gradle inspection
Inspect settings.gradle(.kts), root/subproject build files; Boot and dependency-management plugins; pluginManagement and repositories; version catalogs; platforms/BOMs and constraints; dependency locking/verification; convention plugins and included builds; Java toolchains; Kotlin/Groovy; test/AOT/native/packaging tasks; wrapper and runtime JDK.

Useful read-only commands:
```bash
./gradlew --version
./gradlew projects
./gradlew dependencies
./gradlew buildEnvironment
```

## Dependency comparison workflow
1. Capture current effective dependency graph.
2. Capture current Boot BOM-managed versions and explicit overrides.
3. Identify changed, added, removed, relocated and no-longer-managed dependencies.
4. Identify major-version changes and integration-specific modules.
5. Check Spring Cloud and separately versioned Spring portfolio projects against official matrices.
6. Check vendor libraries against their own compatibility docs.
7. Resolve duplicate classes, split packages, incompatible transitives and logging conflicts.
8. Prefer Boot-managed versions unless a documented exception exists.
9. Record every intentional override with owner, reason, evidence and test.
10. Re-run dependency insight/tree and compile/test.

## Plugin compatibility is separate
Verify Boot Maven/Gradle plugin; Maven Compiler/Surefire/Failsafe/Enforcer and lifecycle plugins; Gradle wrapper and plugin API; AOT/native-image plugins and GraalVM; code generators/annotation processors/test plugins; container/buildpack tooling and CI images.

## Version data rules
Do not copy versions from another Boot feature line; do not manually align Spring Framework modules from memory; do not infer Spring Cloud compatibility; do not remove exclusions without understanding their purpose; do not claim support merely because resolution succeeds. Record source URL, exact line, checked date and whether an actual build validated the combination.

## Dependency migration record
For each material change, record coordinate, old/new version, management source, reason, API/behavior impact, transitive impact, required configuration, validation command, test coverage and exception status.

## Route-specific starter/module mapping

Use the source-verified six-group mapping inventory for Boot 3.5.16 → 4.2.1:
- transitions/starter-module-mapping-3-5-to-4-2.md

It covers the Boot 4.0 modular starter architecture, renamed starter aliases, per-technology test starters, classic transitional starters, module/package moves and Undertow removal, the Boot 4.1 Batch Mongo module, and the Boot 4.2 AMQP/Pulsar starter changes. Confirm the actual application's dependency graph before changing coordinates.


## Route-specific Gradle dependency alignment

Use the six-check reference for version catalogs, platform/BOM import, convention plugins, dependency locking, plugin management and resolution strategy:
- transitions/gradle-dependency-alignment-3-5-to-4-2.md

The guide includes the Boot 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1 plugin/wrapper alignment. It is a documentation checklist; inspect the actual project's settings, catalogs, lockfiles and dependency graph before claiming implementation validation.
