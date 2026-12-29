# Spring Boot 4.0 → 4.1 build-plugin migration reference

**Sources:** Spring Boot 4.1 release notes and versioned Maven/Gradle plugin references, retrieved 2026-12-29.

## 1. Maven plugin

### Classpath-based custom layers configuration

Boot 4.1 adds support for loading a custom layers configuration from the classpath:
- Place the XML under META-INF/spring/layers/<name>.xml in a dependency.
- Add that dependency to the Spring Boot Maven Plugin's own plugin dependencies.
- Verify that the repackage goal discovers the intended layers file and that the resulting archive has the expected layer layout.

This is additive; existing inline/file-based layer configuration does not need to change unless the project wants to use the new classpath mechanism.

### Maven AOT test skipping

The Boot 4.1 release notes clarify that the Maven plugin responds to maven.test.skip for skipping test AOT processing. Do not rely on -DskipTests for this purpose. Align CI profiles and test/AOT lifecycle expectations.

## 2. Gradle plugin

### bootBuildImage command-line environment

The bootBuildImage task now accepts one or more --environment command-line options. Each option supplies an environment variable; command-line values take precedence over values configured in the build script.

Example:

```bash
./gradlew bootBuildImage --environment BP_JVM_VERSION=21 --environment BPL_JVM_THREAD_COUNT=50
```

Review CI invocations that previously needed a separate Gradle init script or build-file change to vary buildpack environment variables.

### BuildInfo output path

The BuildInfo Gradle task now writes META-INF/build-info.properties by default. Previously it wrote build-info.properties at the destination root.

- Review code or packaging tasks that read the generated file directly.
- Use the task's filename property to restore the old filename if a consumer requires it.
- Review custom task dependencies and the destination directory because the DSL's task dependency configuration was also refined.

## 3. Gradle gRPC integration change in 4.1.1

The Boot Gradle plugin no longer automatically configures gRPC merely because the Protobuf plugin is applied. This avoids applying gRPC configuration to projects that use Protobuf without gRPC.

If gRPC code generation is needed, explicitly configure the Protobuf extension with the gRPC plugin (an empty grpc configuration block opts in). Verify protoc-gen-grpc-java selection and generated sources.

## 4. Build-tool baseline

Boot 4.1 system requirements continue to list:
- Maven 3.6.3 or later.
- Gradle 8.x (8.14 or later) and 9.x.
- Java 17 or later.
- GraalVM 25 or later for native images.
- Native Build Tools 1.1.18 in the versioned 4.1.3 requirements page.

jOOQ 3.20 is supported and requires Java 21 or later when used.

## 5. Validation checklist

- [ ] Maven custom layers from plugin dependencies are loaded as expected.
- [ ] Maven test AOT skip behavior uses maven.test.skip, not -DskipTests.
- [ ] Gradle bootBuildImage command-line environment values override build-script values as intended.
- [ ] BuildInfo consumers use META-INF/build-info.properties or a deliberate filename override.
- [ ] Protobuf-only Gradle projects do not accidentally enable gRPC; gRPC projects opt in explicitly.
- [ ] Gradle wrapper and Native Build Tools meet the Boot 4.1 requirements.
- [ ] OCI image and executable archive outputs are inspected after the plugin upgrade.

## 6. Official sources

- Boot 4.1 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.1-Release-Notes
- Boot 4.1.1 Release: https://github.com/spring-projects/spring-boot/releases/tag/v4.1.1
- Boot 4.1 Maven Plugin: https://docs.spring.io/spring-boot/4.1/maven-plugin/index.html
- Boot 4.1 Gradle Plugin: https://docs.spring.io/spring-boot/4.1/gradle-plugin/index.html
- Boot 4.1 System Requirements: https://docs.spring.io/spring-boot/4.1/system-requirements.html

**Evidence status:** SOURCE-VERIFIED for the release-note and system-requirement changes above. No application-specific build has been executed.
