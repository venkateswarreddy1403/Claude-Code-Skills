# Gradle Migration Workflow

Maven is the primary workflow for this skill, but Gradle single-project and multi-project builds are supported.

## Root build gate

Inspect:
- settings.gradle / settings.gradle.kts and included projects.
- Root build.gradle / build.gradle.kts.
- Gradle Wrapper distribution.
- Spring Boot and dependency-management plugin declarations.
- Version catalogs (gradle/libs.versions.toml).
- Convention plugins in buildSrc or included build logic.
- Java/Kotlin toolchains and compiler options.
- Dependency constraints, platforms/BOMs, resolution strategies and repositories.
- Test tasks, code quality plugins, packaging, bootJar/bootWar and native-image configuration.

Migrate and stabilize root plugin management, version catalogs and shared conventions before individual subprojects, analogous to the Maven parent-POM gate.

## Subproject sequence

1. Build a dependency graph from project dependencies and included builds.
2. Migrate one subproject at a time in dependency-aware order.
3. Apply Analyze → Change → Review → Validate → Stabilize.
4. Run focused tasks with the wrapper, for example ./gradlew :module:test and :module:build.
5. Run the full multi-project build after all subprojects are stable.

## Version compatibility

For Spring Boot 4.2.0, the official system requirements list Gradle 8.14+ in the 8.x line or Gradle 9.x. Confirm the exact Boot Gradle plugin and all other plugins support the selected Gradle version before changing the wrapper.

## Dependency management

- Prefer the Boot dependency platform/BOM for managed dependencies.
- Avoid independent Spring module version pins.
- Review constraints, forced versions, resolutionStrategy and dependency substitution.
- Check third-party plugin compatibility separately.
- Inspect ./gradlew dependencies and ./gradlew dependencyInsight --dependency <name> where appropriate.

## Gate requirements

Do not move to another subproject until the current subproject's diff review, compilation, tests and dependency checks are complete. Record failed tests as baseline only when the same failure is reproduced against the pre-migration baseline.
