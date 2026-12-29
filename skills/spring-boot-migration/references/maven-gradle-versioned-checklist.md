# Maven and Gradle Versioned Migration Checklist

Complements maven-parent-first.md and gradle-workflow.md. Focuses on version-specific build changes that can be missed when only application dependencies are upgraded.

## Maven checklist

### Parent and dependency management
- Confirm whether root POM is parent, aggregator, both or neither.
- Confirm exact Boot parent or imported BOM strategy.
- Inspect BOM import ordering and property overrides.
- Compare effective POM before and after.
- Check dependencies removed from Boot management.
- Check pluginManagement separately from dependencyManagement.
- Check Maven profiles and profile activation in CI.

### Maven runtime and plugins
- Verify Maven Wrapper and runtime Maven meet exact target minimum.
- Verify JDK running Maven separately from compiler target.
- Verify Spring Boot Maven Plugin goal/parameter changes.
- Verify AOT processing and test classpath behavior.
- Verify Compiler Plugin release/source/target configuration.
- Verify Surefire/Failsafe provider and JUnit platform.
- Verify Enforcer, JaCoCo, Checkstyle, SpotBugs, formatter, Jib/buildpacks and code generation plugins.
- Verify plugin executions inherited by child modules.
- Verify packaging, repackage, layers, classifier and layout settings.

### Maven validation
Use repository-supported commands:
```bash
./mvnw -version
./mvnw help:effective-pom
./mvnw dependency:tree
./mvnw -DskipTests=false verify
```
Do not use skip flags as a substitute for validation. Understand skipTests versus maven.test.skip for the exact plugin/release.

## Gradle checklist

### Wrapper and plugin management
- Verify Gradle Wrapper distribution and Java runtime.
- Verify Spring Boot Gradle plugin and dependency-management plugin compatibility.
- Inspect settings pluginManagement and plugin repositories.
- Inspect root/subproject build scripts.
- Inspect included builds and convention plugins.
- Inspect version catalogs, aliases, constraints and platforms.
- Inspect dependency locking and verification metadata.

### Gradle DSL and task behavior
- Check removed/deprecated DSL properties and task properties.
- Check task registration/configuration behavior and lazy configuration.
- Check bootJar/bootWar, plain jar, layered archive and launch scripts.
- Check bootBuildImage builder, run image, environment, cache and publish settings.
- Check AOT/native tasks and generated sources.
- Check test task configuration, JUnit platform, test fixtures and integration test source sets.
- Check Java toolchains, compiler release, Kotlin/Groovy plugins and annotation processors.

### Gradle validation
Use repository-supported commands:
```bash
./gradlew --version
./gradlew projects
./gradlew dependencies
./gradlew buildEnvironment
./gradlew clean check bootJar
```
Do not assume every task exists; inspect tasks and project conventions first.

## Build migration acceptance
- Wrapper/runtime meet target requirements.
- Root build configuration stabilized before child implementation changes.
- No conflicting Boot plugin/BOM declarations remain.
- Explicit overrides have documented reasons.
- Build plugins and code generators are compatible.
- Dependency graph has no unexplained duplicates/conflicts.
- Full build/tests pass or failures are categorized against baseline.