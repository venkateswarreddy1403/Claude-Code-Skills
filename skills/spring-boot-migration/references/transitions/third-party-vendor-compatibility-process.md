# Third-party vendor compatibility assessment process

**Purpose:** create an application-specific compatibility matrix for libraries and platform integrations that are not managed or certified by the Spring Boot BOM.  
**Scope:** this is a reusable process for the migration agent; it is not a universal vendor compatibility list.

## 1. Required project evidence

Collect the actual project's:
- Maven effective POM and dependency tree, or Gradle resolved dependency graph and dependencyInsight output.
- Direct dependencies, transitive runtime dependencies, test dependencies and build plugins as separate groups.
- Version catalog, dependency constraints, lockfiles, exclusions, substitutions and forced versions.
- JDK, servlet container, application server, database, broker, cache, identity provider and deployment platform versions.
- Native-image/AOT usage, if any.

Do not infer the dependency graph from the build file alone. Parent POMs, BOMs, Gradle convention plugins and transitive dependencies can change the resolved result.

## 2. Assessment workflow

1. **Inventory:** record group/artifact/module, resolved version, direct/transitive status, scope/configuration, and the application feature that uses it.
2. **Classify ownership:** separate Spring Boot/Spring Framework/Spring portfolio artifacts from independent vendor libraries. A Boot BOM-managed version is not proof that the vendor certifies the combination.
3. **Find authoritative evidence:** prefer the vendor's official compatibility matrix, supported-platform page, release notes, upgrade guide and end-of-life policy. Record the exact document version/date.
4. **Check the full platform tuple:** Java/JDK, Spring Boot, Spring Framework, Jakarta EE/Servlet API, servlet container, database/broker/cache, driver, native image and deployment platform where relevant.
5. **Check behavior and API changes:** review removed/deprecated APIs, default changes, serialization formats, protocol versions, connection/TLS behavior, retry/transaction semantics and observability changes.
6. **Check security and support lifecycle:** record active support, end-of-life, relevant advisories and the fixed version. Do not use a current release number without confirming it supports the target Boot/JDK line.
7. **Resolve conflicts:** compare the vendor's supported version with the Boot BOM and actual resolved graph. Do not silently override Boot-managed Spring dependencies to satisfy a vendor library.
8. **Validate:** build and run the smallest integration test against the actual service/broker/database or a representative test container. For native applications, run the native build and runtime test separately.
9. **Record unknowns:** if no authoritative compatibility evidence is available offline, mark NOT-YET-VERIFIED and block decisions that depend on the unknown. Never infer support from a successful dependency resolution alone.

## 3. Output matrix

| Dependency/vendor | Resolved version | Scope/use | Vendor-supported Boot/Framework/JDK range | Target route status | Security/EOL status | Evidence URL/version/date | Required action | Validation result |
|---|---|---|---|---|---|---|---|---|
| [group:artifact] | [version] | [runtime/test/plugin; feature] | [published range] | COMPATIBLE / INCOMPATIBLE / UNKNOWN | [support/advisory status] | [official source] | [upgrade/replace/none/block] | NOT-RUN / PASS / FAIL |

Use only these statuses:
- **COMPATIBLE:** authoritative vendor evidence explicitly covers the target combination, and required application validation passed.
- **INCOMPATIBLE:** authoritative evidence says the target combination is unsupported or the required runtime test fails.
- **UNKNOWN:** no adequate evidence or required validation is available.
- **NOT-APPLICABLE:** the dependency is not present in the application's resolved graph; include the reason.

## 4. Build-tool discovery commands

Maven:
```bash
mvn -B help:effective-pom
mvn -B dependency:tree -Dverbose
mvn -B dependency:tree -Dscope=runtime
mvn -B dependency:tree -Dscope=test
```

Gradle:
```bash
./gradlew dependencies
./gradlew dependencies --configuration runtimeClasspath
./gradlew dependencies --configuration testRuntimeClasspath
./gradlew dependencyInsight --dependency <module> --configuration runtimeClasspath
./gradlew buildEnvironment
```

Run Gradle dependencyInsight for each suspect module and configuration; the selected version may differ between runtime, test, annotation processor, AOT and custom source sets.

## 5. Offline-agent behavior

- Use only vendor compatibility documents that are actually present in the local reference set or project files.
- If a vendor document is absent and internet access is unavailable, record UNKNOWN/NOT-YET-VERIFIED with the exact dependency and missing source.
- Do not declare an arbitrary third-party library compatible because the Boot BOM resolves it or because compilation succeeds.
- If a dependency is unused and absent from the resolved graph, record NOT-APPLICABLE with the dependency-scope evidence.
- Keep vendor support distinct from Spring Boot's own dependency management.

## 6. Applicability in the generic migration skill audit

A static vendor matrix cannot be complete for every possible application: the set of third-party libraries, versions and external platforms is determined by the application. This repository-only audit has no concrete application POM/Gradle graph, so a vendor-specific matrix is **NOT-APPLICABLE to the generic reference corpus** and is excluded from the static coverage denominator with this reason.

The assessment workflow itself is part of the skill. When a user supplies an application or build files, vendor compatibility becomes an applicable project-specific review unit. Unknown compatibility remains a blocker; it is not automatically marked complete.
