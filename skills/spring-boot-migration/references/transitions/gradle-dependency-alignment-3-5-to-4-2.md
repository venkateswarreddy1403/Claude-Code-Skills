# Gradle dependency alignment: Spring Boot 3.5.16 → 4.2.1

**Checked:** 2026-12-29  
**Route:** 3.5.16 → 4.0.11 → 4.1.4 → 4.2.1  
**Scope:** six Gradle dependency-alignment review units.  
**Evidence:** SOURCE-VERIFIED against Spring Boot 4.2 Gradle Plugin documentation and official Gradle documentation. No application-specific Gradle build has been executed.

## 1. Version alignment by Boot stage

| Boot stage | Spring Boot Gradle plugin | Minimum Gradle wrapper from Boot requirements |
|---|---:|---|
| 3.5.16 | 3.5.16 | 7.6.4+ in Gradle 7.x or 8.4+ in Gradle 8.x |
| 4.0.11 | 4.0.11 | 8.14+ in Gradle 8.x or 9.x |
| 4.1.4 | 4.1.4 | 8.14+ in Gradle 8.x or 9.x |
| 4.2.1 | 4.2.1 | 8.14+ in Gradle 8.x or 9.x |

The selected Boot Gradle plugin version should match the selected Boot line/patch. Do not upgrade the wrapper in isolation: verify JDK used by Gradle, plugin compatibility, CI image and build logic together.

## 2. Six Gradle dependency-alignment checks

### Check 1 — Version catalogs

**Purpose:** centralize dependency coordinates and plugin aliases without accidentally overriding Boot's managed versions.

Gradle version catalogs declare requested versions; they do not enforce resolution. Platforms, constraints and other resolution rules determine the selected version.

Recommended approach:
- Put the Spring Boot Gradle plugin version in the plugin catalog or settings plugin management, and align it with the Boot patch.
- For Boot-managed libraries, declare coordinates without a separate version in the catalog and let the Boot BOM/platform provide the version.
- Keep versions for libraries not managed by Boot explicit and documented.
- Search libs.versions.toml for duplicated Spring Framework, Security, Data, Jackson, Micrometer, Reactor, Hibernate and messaging versions that conflict with the selected Boot BOM.
- Review buildSrc and included builds separately; they do not automatically inherit every catalog from the main build.

Example catalog:

```toml
[versions]
springBoot = "4.2.1"

[plugins]
spring-boot = { id = "org.springframework.boot", version.ref = "springBoot" }

[libraries]
spring-boot-bom = { module = "org.springframework.boot:spring-boot-dependencies", version.ref = "springBoot" }
spring-security-core = { module = "org.springframework.security:spring-security-core" }
```

Example usage with a native platform is shown in Check 2.

**Evidence:** https://docs.gradle.org/current/userguide/version_catalogs.html

### Check 2 — Platform and BOM import

**Purpose:** ensure the exact Boot BOM governs direct and transitive managed dependencies.

Spring Boot's Gradle plugin supports two approaches:

1. Apply io.spring.dependency-management. The Boot plugin automatically imports the spring-boot-dependencies BOM corresponding to the Boot plugin version. This provides Maven-like dependency management and supports Boot BOM properties.
2. Use Gradle native platform support. Import the Boot BOM as a platform dependency; this is generally faster, but Boot BOM properties are not available for customization through the dependency-management plugin.

Kotlin DSL with native platform:

```kotlin
plugins {
    java
    id("org.springframework.boot") version "4.2.1"
}

dependencies {
    implementation(platform(libs.spring.boot.bom))
    implementation("org.springframework.boot:spring-boot-starter-webmvc")
    implementation("org.springframework.security:spring-security-core")
}
```

Groovy DSL:

```groovy
plugins {
    id 'java'
    id 'org.springframework.boot' version '4.2.1'
}

dependencies {
    implementation platform('org.springframework.boot:spring-boot-dependencies:4.2.1')
    implementation 'org.springframework.boot:spring-boot-starter-webmvc'
    implementation 'org.springframework.security:spring-security-core'
}
```

Do not use enforcedPlatform by default. It overrides other versions in the graph; use it only when the project has intentionally chosen that enforcement behavior and has tested the result.

Spring Cloud is a separate release train. For Boot 4.2.1, the route's documented compatible train is Spring Cloud 2026.0.1; import its BOM separately and validate the modules actually used.

**Evidence:**
- https://docs.spring.io/spring-boot/4.2/gradle-plugin/managing-dependencies.html
- https://docs.gradle.org/current/userguide/platforms.html

### Check 3 — Convention plugins and included build logic

**Purpose:** prevent root/subproject conventions from silently reintroducing old plugin or dependency versions.

Inspect:
- buildSrc and included build plugin projects.
- Precompiled script plugins and convention plugins.
- Root plugins block and subproject plugin application.
- Shared dependency helper functions and custom platforms.
- Plugin version declarations in settings and catalog aliases.
- Test fixtures and custom source sets.

Recommended structure:
- Centralize the Boot plugin version once for the build.
- Apply the same Boot plugin version to all relevant Boot application modules.
- Avoid a convention plugin that pins an older Spring Framework or Spring Security version after the Boot BOM is imported.
- Keep independent library modules on an explicit platform policy; do not assume a library module inherits an application subproject's dependency constraints.
- Check buildSrc/included builds for their own dependency catalogs, repositories and plugin versions.

**Validation:** run ./gradlew projects and ./gradlew buildEnvironment; inspect plugin and build-logic dependency graphs separately from application runtime dependencies.

**Evidence:** https://docs.gradle.org/current/userguide/plugins_intermediate.html

### Check 4 — Dependency locking and verification

**Purpose:** ensure the resolved dependency graph is reproducible after the BOM and starter changes.

Inspect:
- dependencyLocking configuration in every relevant project.
- Existing gradle.lockfile files and lock state for all resolved configurations.
- Dynamic versions, changing modules and snapshots.
- Gradle dependency verification metadata (checksums/signatures) if enabled.
- OS/architecture-specific configurations used by native builds.

Recommended sequence:
1. Update the Boot plugin/BOM and starter coordinates.
2. Resolve the intended production, test, annotation-processor, AOT and native configurations.
3. Regenerate lock state using the project's normal validation task with --write-locks.
4. Review the lockfile diff for unexpected Spring module versions, duplicate Jackson generations, stale Boot 3 artifacts or unapproved third-party changes.
5. Commit lockfile updates with the build-file changes.

Example:

```kotlin
dependencyLocking {
    lockAllConfigurations()
}
```

Do not use dependency locking with changing/SNAPSHOT versions as a substitute for pinning immutable artifacts. Locking is not proof that a dependency is supported by the vendor.

**Evidence:** https://docs.gradle.org/current/userguide/dependency_locking.html

### Check 5 — Plugin management and wrapper alignment

**Purpose:** control plugin resolution independently of application library dependency resolution.

Inspect settings.gradle(.kts):
- pluginManagement.repositories
- pluginManagement.plugins
- pluginManagement.resolutionStrategy
- Included plugin builds and plugin marker coordinates
- Root plugins block, apply false declarations and aliases
- Gradle wrapper distribution URL and wrapper checksum

Example:

```kotlin
pluginManagement {
    repositories {
        gradlePluginPortal()
        mavenCentral()
    }
    plugins {
        id("org.springframework.boot") version "4.2.1"
    }
}
```

The pluginManagement block belongs in settings and centralizes plugin versions. Do not assume a version catalog plugin alias can be used in settings plugin management in the same way as in project build scripts. Also check plugin marker and implementation module resolution when multiple plugins bring the same implementation transitively.

**Evidence:**
- https://docs.gradle.org/current/userguide/plugins_intermediate.html
- https://docs.gradle.org/current/userguide/gradle_wrapper.html

### Check 6 — Resolution strategy, constraints and dependency insight

**Purpose:** detect overrides that defeat the Boot BOM or select a conflicting transitive version.

Search all build logic for:
- resolutionStrategy.force(...)
- resolutionStrategy.eachDependency { useVersion(...) }
- strict constraints and rich version declarations
- dependencySubstitution rules
- component metadata rules
- enforced platforms
- explicit versions on Spring modules managed by Boot
- constraints added by convention plugins or included builds

Prefer a documented platform or dependency constraint over a broad force rule. Use resolution rules only when a specific compatibility issue requires them; they can override normal graph conflict resolution and hide an upstream dependency change.

For every suspicious module, run dependencyInsight for the relevant configuration, for example:

```bash
./gradlew dependencyInsight --dependency spring-core --configuration runtimeClasspath
./gradlew dependencyInsight --dependency spring-security-core --configuration runtimeClasspath
./gradlew dependencyInsight --dependency jackson-databind --configuration runtimeClasspath
./gradlew dependencies --configuration testRuntimeClasspath
```

Compare the selected version with the exact Boot BOM diff for the relevant route stage. Repeat for compileClasspath, runtimeClasspath, testRuntimeClasspath, annotationProcessor and any custom source sets used by the project.

**Evidence:**
- https://docs.gradle.org/current/userguide/resolution_rules.html
- https://docs.gradle.org/current/userguide/dependency_constraints.html
- https://docs.gradle.org/current/userguide/dependency_insight.html

## 3. Route-specific Gradle checks

| Transition | Plugin version | Wrapper minimum | Required dependency alignment |
|---|---:|---|---|
| 3.5.16 → 4.0.11 | 3.5.16 → 4.0.11 | Move to Gradle 8.14+ or 9.x | Reconcile Boot 4 modular starters, test starters, BOM and lock state. |
| 4.0.11 → 4.1.4 | 4.0.11 → 4.1.4 | 8.14+ or 9.x | Align Security 7.1, Data 2026.0, Kafka 4.1, AMQP 4.1 and Integration 7.1 with the 4.1.4 BOM. |
| 4.1.4 → 4.2.1 | 4.1.4 → 4.2.1 | 8.14+ or 9.x | Align Security 7.2, Data 2026.1, Batch 6.1, AMQP 4.2, Kafka 4.2 and Integration 7.2 with the 4.2.1 BOM. |

## 4. Validation boundary

This document completes the six documentation review units for Gradle alignment: version catalogs, platform/BOM import, convention plugins, dependency locks, plugin management and resolution strategy.

It does not claim that a user's actual Gradle build has been inspected, resolved, compiled or tested. That remains part of the reproducible fixture and application validation category. Do not label an application IMPLEMENTATION-VALIDATED until its Gradle wrapper, build logic, dependency graph and tests have been executed.

## 5. Official sources

- Spring Boot 4.2 Gradle Plugin: https://docs.spring.io/spring-boot/4.2/gradle-plugin/index.html
- Spring Boot 4.2 dependency management: https://docs.spring.io/spring-boot/4.2/gradle-plugin/managing-dependencies.html
- Gradle Version Catalogs: https://docs.gradle.org/current/userguide/version_catalogs.html
- Gradle Platforms and BOMs: https://docs.gradle.org/current/userguide/platforms.html
- Gradle Dependency Constraints: https://docs.gradle.org/current/userguide/dependency_constraints.html
- Gradle Dependency Locking: https://docs.gradle.org/current/userguide/dependency_locking.html
- Gradle Plugin Management: https://docs.gradle.org/current/userguide/plugins_intermediate.html
- Gradle Resolution Rules: https://docs.gradle.org/current/userguide/resolution_rules.html
- Gradle Dependency Insight: https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html
