# Spring Boot 3.5 → 4.0 build-plugin migration reference

**Sources reviewed:** versioned Spring Boot Maven and Gradle plugin references for 3.5.16 and 4.0.10, retrieved 2026-12-29.  
**Purpose:** identify build-plugin changes that can break Maven and Gradle configuration. Maven is the primary path; Gradle is also covered.

## 1. Build-tool minimum versions

| Tool | Boot 3.5 | Boot 4.0 | Required action |
|---|---|---|---|
| Maven | 3.6.3+ | 3.6.3+ | Minimum remains the same in the versioned plugin documentation. Verify the wrapper and CI image. |
| Gradle | 7.6.4+ (7.x) or 8.4+ (8.x) | 8.14+ (8.x) or 9.x | Upgrade the wrapper; Gradle 7.x and earlier 8.x releases do not meet the Boot 4.0 minimum. |

## 2. Maven executable archive packaging

The versioned Maven `repackage` goal reference shows these Boot 3.5 parameters removed from the Boot 4.0 reference:

| Boot 3.5 parameter | Boot 4.0 status | Migration action |
|---|---|---|
| `embeddedLaunchScript` | Removed | Remove the parameter and any custom script file configuration. Replace OS service startup behavior with an external service manager/container entrypoint. |
| `embeddedLaunchScriptProperties` | Removed | Remove launch-script property expansion configuration. Move operational settings to the service manager/container configuration. |
| `executable` | Removed | Remove the boolean option that prepended a Unix launch script. A regular executable Boot JAR is still run with `java -jar`; it no longer gets the embedded script feature. |
| `loaderImplementation` | Removed | Remove configuration selecting `LoaderImplementation.CLASSIC`; the classic loader implementation is removed. |

### Optional dependency packaging default

The Maven `includeOptional` parameter remains, but its default changes:

| Version | Default |
|---|---:|
| Boot 3.5.16 | `true` |
| Boot 4.0.10 | `false` |

If an optional dependency is genuinely required at runtime inside the repackaged executable archive, set:

```xml
<plugin>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-maven-plugin</artifactId>
    <configuration>
        <includeOptional>true</includeOptional>
    </configuration>
</plugin>
```

Do not enable this indiscriminately. Confirm why each optional dependency is required and inspect the final archive. This default change is especially important for applications that relied on transitive optional dependencies being bundled.

### Parameters observed as retained in both references

The following `repackage` options appear in both versioned docs: `attach`, `classifier`, `excludeDevtools`, `excludeDockerCompose`, `excludeGroupIds`, `excludes`, `includeOptional`, `includeSystemScope`, `includeTools`, `includes`, `layers`, `layout`, `layoutFactory`, `mainClass`, `outputDirectory`, `outputTimestamp`, `requiresUnpack`, `skip`.

This is a comparison of the documented parameter lists for the selected docs versions, not a claim that every parameter's implementation or default is identical. Check exact plugin API docs for any parameter used by a custom build.

## 3. Gradle executable archive packaging

The Boot 3.5 Gradle packaging guide includes a section for making archives fully executable by prepending a launch script. The Boot 4.0 guide no longer contains that feature.

Remove Gradle configuration such as:

```kotlin
tasks.named<BootJar>("bootJar") {
    launchScript {
        properties(mapOf("logFilename" to "example-app.log"))
    }
}
```

Also remove custom `launchScript` or script-path settings associated with that feature. Replace host-level service startup with systemd, a container entrypoint, Kubernetes configuration or another external process supervisor.

Do not confuse this removal with `PropertiesLauncher`. The Boot 4.0 Gradle packaging guide still documents configuring the archive manifest to use `org.springframework.boot.loader.launch.PropertiesLauncher`; that is a different launcher feature.

The Boot 4.0 Gradle plugin continues to provide `bootJar` and `bootWar`, and the regular executable archive workflow remains available. Review archive classifiers, WAR deployment, provided dependencies and custom layer configuration separately.

## 3.1. Additional Maven plugin reference comparisons

The following versioned Maven plugin reference pages were compared for 3.5.16 and 4.0.10:

- `run.html`: no documented goal-parameter heading differences found.
- `build-info.html`: no documented goal-parameter heading differences found.
- `goals.html`: the listed goal set and descriptions are the same in the compared pages.
- `integration-tests.html`: `spring-boot:start` / `spring-boot:stop` parameter headings remain the same, including `useTestClasspath`.
- `aot.html`: `process-aot` and `process-test-aot` parameter headings/default output directories remain the same in the compared pages.
- `build-image.html`: `loaderImplementation` is removed from the Boot 4.0 reference.
- `packaging.html`: launch-script/executable/classic-loader parameters are removed; `includeOptional` default changes true → false.
- `using.html`: Boot 4.0 adds documentation for customizing repackage execution and specifying the main class; these are additional guidance sections, not a removal of the existing plugin workflow.

## 3.2. Gradle public task API comparison

The versioned Gradle API references were compared for `BootJar`, `BootWar` and `BootBuildImage`:

| API | Boot 3.5 | Boot 4.0 | Migration action |
|---|---|---|---|
| `BootJar.launchScript(...)` | Present | Removed | Remove custom launch-script DSL. |
| `BootJar.getLaunchScript()` | Present | Removed | Remove code that reads the launch-script configuration from a task. |
| `BootWar.launchScript(...)` | Present | Removed | Remove custom launch-script DSL from WAR packaging. |
| `BootWar.getLaunchScript()` | Present | Removed | Remove code that reads the launch-script configuration from a task. |
| `BootBuildImage` public methods in the compared API summary | No additions/removals detected | Same | No change detected in the compared public method list; still check exact task properties used by the build. |

Additional versioned Gradle guide comparisons found the same documented task/configuration sections for `packaging-oci-image`, `running`, `integrating-with-actuator`, `publishing`, `aot`, `managing-dependencies` and `reacting`, apart from the Gradle minimum-version and Native Build Tools version changes already documented above. The Gradle `packaging.html` page no longer includes the “Making an Archive Fully Executable” feature section.

## 4. Maven AOT and native tests

The Boot 3.5.16 and 4.0.10 Maven AOT references document the same main goals and the same core parameter names/default output directories for `process-aot` and `process-test-aot`.

The `nativeTest` profile requires both relevant plugins in each application module:
- Spring Boot Maven Plugin, for `process-test-aot`.
- GraalVM Native Build Tools Maven Plugin, for native `test) execution.

The documented Native Build Tools version moves from 0.10.6 in the Boot 3.5 reference to 0.11.5 in the Boot 4.0 reference. Align plugin versions with the Boot 4.0 guidance.

Tests are not AOT-processed when regular tests are skipped with `maven.test.skip`. Do not assume `-DskipTests` and `-Dmaven.test.skip` have identical behavior for AOT; check the exact Maven lifecycle/profile configuration.

For multi-module projects, apply both plugins only to modules that represent applications and should run native tests. Verify the generated test sources/classes and native test execution in CI.

## 5. Gradle AOT and native image

The Boot Gradle AOT guide in both versions states that `org.springframework.boot.aot` provides AOT tasks and is applied automatically when the GraalVM Native Image plugin is applied. The documented Native Build Tools version changes from 0.10.6 (Boot 3.5.16) to 0.11.5 (Boot 4.0.10).

If running an AOT-processed application on the JVM rather than as a native image, apply the Boot AOT plugin directly. Verify task wiring, runtime classpath, native-image reachability metadata and custom build conventions after upgrading.

## 6. Gradle dependency management and plugin reactions

The reviewed 3.5 and 4.0 reference sections retain the same two dependency-management approaches:

1. Apply `io.spring.dependency-management`; the Boot Gradle plugin imports the matching `spring-boot-dependencies` BOM and supports property-based managed-version customization.
2. Use Gradle's native BOM/platform support; this can improve build performance but customizes versions through Gradle constraints rather than Maven-style BOM properties.

Review any build that relies on `ext` properties from the dependency-management plugin before switching to native BOM support. This is not a required Boot 4 migration; retain the current approach unless there is a reason to change it.

The versioned `reacting to other plugins` guides retain the core Java, Kotlin, War, Dependency Management, Application, GraalVM Native Image and CycloneDX integration sections. However, Boot 4.0 raises the Gradle minimum and the migration guide requires CycloneDX Gradle plugin 3.0.0 or later. Verify the actual plugin version and task configuration.

## 7. Maven integration-test goals

The versioned Maven integration-test docs for 3.5.16 and 4.0.10 retain `spring-boot:start`, `spring-boot:stop`, and the documented `useTestClasspath` parameter. This parameter is not a Boot 4.0 removal in the reviewed docs. Boot 4.2 later deprecates the Maven plugin's `useTestClasspath` option; do not apply that later transition prematurely when performing only the 3.5 → 4.0 stage.

Still review:
- `spring-boot:start` and `spring-boot:stop` executions bound around Failsafe.
- Test and runtime classpaths for multi-module projects.
- Port/JMX settings and readiness wait behavior.
- Native/AOT tests and skip flags.
- Any plugin configuration inherited from `spring-boot-starter-parent`.

## 8. Maven-first migration commands

Run before and after the plugin upgrade:

```bash
./mvnw -version
./mvnw help:effective-pom -Doutput=effective-pom.xml
./mvnw dependency:tree -Dverbose
./mvnw -DskipTests package
./mvnw verify
```

Inspect:
- `spring-boot-maven-plugin` version, goals, executions and inherited parent configuration.
- Removed `executable`, embedded launch-script and classic loader parameters.
- `includeOptional` default and any explicit override.
- Native Build Tools plugin version and `nativeTest` profile activation.
- `spring-boot:start/stop` and Failsafe integration.
- Repackaged JAR/WAR contents, manifest, layers and runtime dependencies.

## 9. Gradle-first migration commands

```bash
./gradlew --version
./gradlew dependencies
./gradlew buildEnvironment
./gradlew tasks --all
./gradlew bootJar
./gradlew test
./gradlew build
```

For a dependency of interest, run:

```bash
./gradlew dependencyInsight --dependency <artifact> --configuration runtimeClasspath
```

Inspect:
- Gradle wrapper minimum and plugin DSL versions.
- `launchScript` configuration; remove it for Boot 4.
- `bootJar` / `bootWar` archive tasks and custom layers.
- Native Build Tools plugin and AOT task wiring.
- Dependency-management plugin vs native BOM support.
- CycloneDX Gradle plugin version (3.0.0+).
- Runtime/test/development-only dependency configurations.

## 10. Acceptance checks

- [ ] Maven wrapper is 3.6.3+ or Gradle wrapper is 8.14+ / 9.x.
- [ ] Boot plugin and Boot BOM versions are aligned.
- [ ] Removed Maven launch-script/executable/classic-loader parameters are gone.
- [ ] Maven `includeOptional` behavior is explicitly reviewed; runtime-required optional dependencies are included intentionally.
- [ ] Gradle `launchScript` DSL is removed; external process management is configured.
- [ ] PropertiesLauncher use is reviewed separately and retained only where needed.
- [ ] Maven nativeTest plugins and GraalVM Native Build Tools version are aligned.
- [ ] Gradle AOT/native plugin version and tasks are aligned.
- [ ] CycloneDX Gradle plugin is 3.0.0+ when used.
- [ ] Integration-test start/stop/Failsafe behavior is tested.
- [ ] Repackaged JAR/WAR contents and runtime startup are verified.

## 11. Official versioned sources

### Maven
- Boot 3.5 Maven plugin packaging: https://docs.spring.io/spring-boot/3.5/maven-plugin/packaging.html
- Boot 4.0 Maven plugin packaging: https://docs.spring.io/spring-boot/4.0/maven-plugin/packaging.html
- Boot 3.5 Maven AOT: https://docs.spring.io/spring-boot/3.5/maven-plugin/aot.html
- Boot 4.0 Maven AOT: https://docs.spring.io/spring-boot/4.0/maven-plugin/aot.html
- Boot 3.5 Maven integration tests: https://docs.spring.io/spring-boot/3.5/maven-plugin/integration-tests.html
- Boot 4.0 Maven integration tests: https://docs.spring.io/spring-boot/4.0/maven-plugin/integration-tests.html
- Boot 3.5 Maven goals: https://docs.spring.io/spring-boot/3.5/maven-plugin/goals.html
- Boot 4.0 Maven goals: https://docs.spring.io/spring-boot/4.0/maven-plugin/goals.html

### Gradle
- Boot 3.5 Gradle packaging: https://docs.spring.io/spring-boot/3.5/gradle-plugin/packaging.html
- Boot 4.0 Gradle packaging: https://docs.spring.io/spring-boot/4.0/gradle-plugin/packaging.html
- Boot 3.5 Gradle AOT: https://docs.spring.io/spring-boot/3.5/gradle-plugin/aot.html
- Boot 4.0 Gradle AOT: https://docs.spring.io/spring-boot/4.0/gradle-plugin/aot.html
- Boot 3.5 Gradle dependency management: https://docs.spring.io/spring-boot/3.5/gradle-plugin/managing-dependencies.html
- Boot 4.0 Gradle dependency management: https://docs.spring.io/spring-boot/4.0/gradle-plugin/managing-dependencies.html
- Boot 3.5 Gradle plugin reactions: https://docs.spring.io/spring-boot/3.5/gradle-plugin/reacting.html
- Boot 4.0 Gradle plugin reactions: https://docs.spring.io/spring-boot/4.0/gradle-plugin/reacting.html
- Boot 4.0 build systems: https://docs.spring.io/spring-boot/4.0/reference/using/build-systems.html

## 12. Evidence limitations

- **SOURCE-VERIFIED:** versioned Maven and Gradle plugin documentation was compared for the listed sections on 2026-12-29.
- **NOT-YET-VERIFIED:** every goal/task option, all API-level changes in the plugin libraries, every custom plugin integration and all third-party Gradle/Maven plugin compatibility.
- **IMPLEMENTATION-VALIDATED:** no representative project build has been executed by this document.
