# Spring Boot 4.1 → 4.2 build-plugin migration reference

**Sources:** Boot 4.2 release notes, 4.1/4.2 Maven and Gradle plugin references, and the 4.2.1 patch release.

## 1. Maven integration-test classpath

The Maven plugin adds testClasspath to the run and start goals. It replaces deprecated useTestClasspath.

| Parameter | Status | Meaning |
|---|---|---|
| testClasspath | New preferred parameter | off (default), dependencies, or all. |
| useTestClasspath | Deprecated compatibility parameter | Boolean legacy switch; do not use in new configuration. |

Values:
- off: do not include the test classpath.
- dependencies: include test-scope dependencies but not test classes.
- all: include test classes and test-scope dependencies, allowing a main class under src/test/java to be run.

Migrate:
- Replace spring-boot.run.useTestClasspath with spring-boot.run.testClasspath.
- Replace XML useTestClasspath with testClasspath.
- Choose the narrowest required value. Use all only when test classes must be on the runtime classpath.
- Review both spring-boot:run and spring-boot:start configuration.

Maven example:

```xml
<configuration>
    <testClasspath>dependencies</testClasspath>
</configuration>
```


## 2. Buildpack builder and run-image defaults

Boot 4.2 changes the default Cloud Native Buildpacks builder:
- Old: paketobuildpacks/builder-noble-java-tiny.
- New: paketobuildpacks/ubuntu-resolute-builder (Ubuntu 26.04).

The default run image changes to paketobuildpacks/ubuntu-resolute-run-tiny:latest when no builder is configured. It does not include a shell. When a builder is explicitly configured, its metadata run image is used; the default Resolute run image includes a shell.

The builder no longer pins a specific run-image version. For reproducible builds, explicitly pin both builder and runImage.

Important compatibility issue:
- The Paketo Spring Boot buildpack's automatic Spring Cloud Bindings integration is not compatible with Boot 4.2 and can cause startup failure because an old EnvironmentPostProcessor class is missing.
- Until the upstream buildpack/bindings issue is fixed, set BP_SPRING_CLOUD_BINDINGS_DISABLED=true when building the image.

Review:
- Kubernetes/container base image assumptions.
- Shell availability in the run image.
- CA certificates, native libraries, OS packages and user permissions.
- Run-image pinning and image reproducibility.
- Spring Cloud Bindings usage and environment variable injection.

## 3. Image-based build cache

Maven and Gradle build-image tasks now support image-based build caches. Cache layers can be published to and restored from a container image registry, in addition to local Docker volumes and bind mounts.

- Build cache supports image-based storage.
- Build workspace and launch cache remain local-cache-only.
- Configure the image cache through the versioned Maven/Gradle plugin build-image reference.
- Ensure CI registry credentials, retention policies and cache image naming are configured.

Maven example:

```xml
<image>
    <buildCache>
        <image>
            <name>registry.example.com/team/app:build-cache</name>
        </image>
    </buildCache>
</image>
```

Gradle Kotlin DSL example:

```kotlin
tasks.named<BootBuildImage>("bootBuildImage") {
    buildCache {
        image {
            name.set("registry.example.com/team/app:build-cache")
        }
    }
}
```

Use registry authentication in CI and avoid embedding credentials in the build file.

Do not assume the image-based cache applies to buildWorkspace or launchCache.

## 4. Run-image compatibility checks

Maven and Gradle plugins no longer compare deprecated buildpack stack IDs between builder and run image. They compare OS distribution labels:
- io.buildpacks.base.distro.*
- fallback: io.buildpacks.stack.distro.*

A warning is logged when the OS distribution name or version differs. Review custom builders/run images that relied on stack IDs or used a different OS release.

## 5. Plugin API and other changes

- The Maven plugin's useTestClasspath is deprecated in favor of testClasspath.
- Build-image configuration adds image-based build-cache support.
- The Gradle plugin's OCI image packaging reference documents the same buildCache/workspace/launchCache concepts; the new cache behavior is an additional capability.
- The Boot 4.2 release notes also include a default buildpack builder change and a compatibility warning for Spring Cloud Bindings.

## 6. Validation checklist

- [ ] Replace useTestClasspath with testClasspath in Maven run/start goals.
- [ ] Choose off/dependencies/all intentionally and test classpath behavior.
- [ ] Pin builder and runImage if reproducible images are required.
- [ ] Review shell availability and OS distribution in the new Ubuntu Resolute run image.
- [ ] Set BP_SPRING_CLOUD_BINDINGS_DISABLED=true where the Paketo integration is affected.
- [ ] Verify build-cache registry credentials and cache image retention.
- [ ] Confirm buildWorkspace and launchCache remain local caches.
- [ ] Review custom builder/run-image OS distribution labels.
- [ ] Rebuild and inspect OCI images from both Maven and Gradle.

## 7. Official sources

- Boot 4.2 Release Notes: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.2-Release-Notes
- Maven 4.1 integration tests: https://docs.spring.io/spring-boot/4.1/maven-plugin/integration-tests.html
- Maven 4.2 integration tests: https://docs.spring.io/spring-boot/4.2/maven-plugin/integration-tests.html
- Maven 4.2 build-image: https://docs.spring.io/spring-boot/4.2/maven-plugin/build-image.html
- Gradle 4.2 OCI image packaging: https://docs.spring.io/spring-boot/4.2/gradle-plugin/packaging-oci-image.html
- Boot 4.2 system requirements: https://docs.spring.io/spring-boot/4.2/system-requirements.html

**Evidence status:** SOURCE-VERIFIED from versioned plugin references and Boot 4.2 release notes. No actual image build was executed.


## 5.1 Native-image toolchain baseline

The versioned Boot 4.1.3 and 4.2 system-requirements pages specify the same native toolchain minimums:

| Tool | Boot 4.1.3 | Boot 4.2 line |
|---|---:|---:|
| GraalVM Community / Native Image | 25+ | 25+ |
| Native Build Tools | 1.1.18 | 1.1.18 |

No Native Build Tools or GraalVM minimum change is documented between these two lines. Keep the Maven/Gradle Native Build Tools plugin aligned at 1.1.18 or later as appropriate to the selected supported toolchain, and verify the actual native-image executable in CI.

Official sources:
- https://docs.spring.io/spring-boot/4.1/system-requirements.html
- https://docs.spring.io/spring-boot/4.2/system-requirements.html
